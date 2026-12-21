"""Validate the small local policy and assess native telemetry against evidence."""

from collections import Counter, defaultdict
from datetime import date
import json
import math
import re

import yaml

from attack_kb import COLLECTIONS, SELECTION_TYPES, InputError, external_id

STATUSES = ("onboarded", "partial", "missing", "unknown", "not_applicable")
REFERENCE_FIELDS = ("collection", "analytic", "data_component", "name", "channel")


class PolicyLoader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        if self.check_event(yaml.AliasEvent):
            raise InputError("YAML aliases are not allowed")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise InputError("YAML mapping keys must be strings")
            if key in mapping:
                raise InputError(f"Duplicate YAML key: {key}")
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def read_yaml(path):
    try:
        with path.open(encoding="utf-8") as file:
            result = yaml.load(file, Loader=PolicyLoader)
    except (OSError, yaml.YAMLError) as exc:
        raise InputError(f"Cannot load {path}: {exc}") from exc
    if not isinstance(result, dict):
        raise InputError(f"{path} must contain a YAML mapping")
    return result


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def require(condition, message):
    if not condition:
        raise InputError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    return isinstance(value, list) and all(text(item) for item in value) and len(set(value)) == len(value)


def records(value, location):
    require(isinstance(value, list) and all(isinstance(item, dict) for item in value),
            f"{location} must be a list of mappings")
    return value


def parse_date(value, location):
    require(isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value),
            f"{location} must be a quoted ISO date")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise InputError(f"Invalid date in {location}") from exc


def review(value, location, as_of):
    require(isinstance(value, dict) and text(value.get("by")), f"{location} requires a reviewer")
    require(parse_date(value.get("date"), location) <= as_of, f"{location} review is after the as-of date")


def selector(value, location):
    require(isinstance(value, dict) and value and all(text(k) and text(v) for k, v in value.items()),
            f"{location} requires a nonempty mapping of native fields to strings")


def scope(value, location):
    require(isinstance(value, dict) and set(value) <= {"product", "collection", "platform", "role", "version"},
            f"Invalid applicability scope in {location}")
    require(all(text(v) for v in value.values()), f"Invalid scope value in {location}")
    if "collection" in value:
        require(value["collection"] in COLLECTIONS, f"Invalid collection in {location}")


def validate_selection(item, knowledge, as_of):
    location = f"selection {item.get('id')}"
    require(item.get("collection") in knowledge and item.get("kind") in SELECTION_TYPES
            and text(item.get("id")), f"Invalid {location}")
    require(type(item.get("tier")) is int and 1 <= item["tier"] <= 3 and text(item.get("driver")),
            f"{location} requires tier 1–3 and a driver")
    scope(item.get("scope", {}), location)
    review(item.get("review"), location, as_of)
    knowledge[item["collection"]].resolve(item["id"], SELECTION_TYPES[item["kind"]])


def validate_policy(policy, knowledge, release, as_of):
    taxonomy = policy.get("taxonomy")
    require(isinstance(taxonomy, dict), "Policy requires taxonomy")
    domains, layers, cross = (taxonomy.get(key) for key in ("domains", "layers", "cross_cutting"))
    require(all(isinstance(item, dict) for item in (domains, layers, cross)), "Invalid taxonomy mappings")
    require(set(domains) >= {f"D{i}" for i in range(1, 8)} and all(text(v) for v in domains.values()),
            "Taxonomy must retain domains D1–D7")
    require(set(layers) >= {f"L{i:02}" for i in range(1, 15)}, "Taxonomy must retain layers L01–L14")
    require(set(cross) >= {"X1", "X2", "X3"} and "X4" not in cross and all(text(v) for v in cross.values()),
            "Taxonomy must retain X1–X3 and reserve X4")
    for identifier, layer in layers.items():
        require(re.fullmatch(r"L(0[1-9]|[1-9][0-9])", identifier) and isinstance(layer, dict)
                and layer.get("domain") in domains and text(layer.get("name")), f"Invalid layer {identifier}")
    quality = policy.get("quality", {})
    require(isinstance(quality, dict), "Invalid quality policy")
    for key in ("evidence_max_age_days", "max_ingestion_lag_seconds", "max_clock_skew_seconds"):
        require(type(quality.get(key)) is int and quality[key] >= 0, f"Invalid quality threshold {key}")
    for item in records(policy.get("selections"), "selections"):
        validate_selection(item, knowledge, as_of)
    for group in ("source_rules", "supplements"):
        identifiers = set()
        for item in records(policy.get(group), group):
            location = f"{group} {item.get('id')}"
            identifier = item.get("id")
            require(text(identifier) and identifier not in identifiers, f"Missing or duplicate ID in {location}")
            identifiers.add(identifier)
            scope(item.get("scope"), location)
            require(text(item.get("scope", {}).get("product")) and text(item.get("stream"))
                    and text(item.get("owner")), f"{location} requires product, native stream and owner")
            require(item.get("classification") in set(layers) | set(cross), f"Invalid classification in {location}")
            require(strings(item.get("required_fields", [])) and strings(item.get("checks", [])),
                    f"Invalid required fields or checks in {location}")
            review(item.get("review"), location, as_of)
            require(text(item["review"].get("reference")), f"{location} requires a review reference")
            if group == "supplements":
                require(isinstance(item.get("selectors"), list) and item["selectors"],
                        f"{location} requires native selectors")
                for native in item["selectors"]:
                    selector(native, location)
                require(type(item.get("tier")) is int and 1 <= item["tier"] <= 3
                        and text(item.get("driver")), f"Invalid local policy driver in {location}")
                continue
            require(item["review"].get("release") == release, f"{location} must be reviewed for release {release}")
            require(item["scope"].get("collection") in knowledge and text(item.get("upstream_name")),
                    f"{location} requires upstream collection and name")
            require(any(ref["name"] == item["upstream_name"]
                        for ref in knowledge[item["scope"]["collection"]].permutations.values())
                    or any(ref["name"] == item["upstream_name"]
                           for refs in knowledge[item["scope"]["collection"]].inputs_by_analytic.values() for ref in refs),
                    f"{location} upstream source name is absent from the pinned collection")
            extraction = item.get("extraction")
            require(isinstance(extraction, dict), f"{location} requires extraction")
            grammar = extraction.get("grammar")
            if grammar == "exact":
                require(text(item.get("channel")), f"{location} exact rule requires an exact channel")
                require(isinstance(extraction.get("selectors"), list) and extraction["selectors"],
                        f"{location} exact rule requires selectors")
                for native in extraction["selectors"]:
                    selector(native, location)
            else:
                require(grammar in ("event-code-list", "bare-list", "field-list")
                        and text(extraction.get("native_field")), f"Unsupported extraction in {location}")
                if grammar == "field-list":
                    require(text(extraction.get("hint_field")), f"{location} requires hint_field")
                if "verified_values" in extraction:
                    require(strings(extraction["verified_values"]) and extraction["verified_values"],
                            f"{location} has an invalid verified_values list")
                if "fixed_fields" in extraction:
                    selector(extraction["fixed_fields"], location)
                    require(extraction["native_field"] not in extraction["fixed_fields"],
                            f"{location} fixed fields overlap the extracted field")
            if "channel" in item or "data_component" in item or "analytic" in item:
                refs = [ref for rows in knowledge[item["scope"]["collection"]].inputs_by_analytic.values()
                        for ref in rows]
                refs.extend(knowledge[item["scope"]["collection"]].permutations.values())
                require(any(rule_matches_ref(item, ref) for ref in refs),
                        f"{location} exact upstream reference is absent")
    return policy


def validate_app(app, policy, knowledge, as_of):
    require(text(app.get("id")) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", app["id"])
            and text(app.get("name")) and text(app.get("owner")), "App requires a safe ID, name and owner")
    target = app.get("target")
    require(isinstance(target, dict) and text(target.get("platform")) and text(target.get("id")),
            "App requires one collection target")
    require(type(app.get("inventory_complete", False)) is bool, "inventory_complete must be boolean")
    if app.get("inventory_complete"):
        review(app.get("inventory_review"), "inventory completeness", as_of)
    require(app.get("evidence_mode", "unspecified") in ("synthetic", "sanitised", "unspecified"),
            "Invalid evidence mode")
    components = records(app.get("components"), "components")
    component_ids = set()
    for component in components:
        identifier = component.get("id")
        require(text(identifier) and identifier not in component_ids and text(component.get("owner")),
                "Component requires a unique ID and owner")
        component_ids.add(identifier)
        require(component.get("product") is None or text(component["product"]), f"Invalid product in {identifier}")
        require(strings(component.get("roles", [])), f"Invalid roles in {identifier}")
        if component.get("version") is not None:
            require(text(component["version"]), f"Invalid version in {identifier}")
        for context in records(component.get("attack_context", []), f"{identifier} context"):
            require(context.get("collection") in knowledge and text(context.get("platform")),
                    f"Invalid ATT&CK context in {identifier}")
            require(context["platform"] in knowledge[context["collection"]].platforms,
                    f"Unknown ATT&CK platform in {identifier}: {context['platform']}")
        if component.get("attack_context"):
            review(component.get("review"), identifier, as_of)
        if "supplier" in component:
            require(text(component["supplier"]), f"Invalid supplier in {identifier}")
        if "control_plane_required" in component:
            require(type(component["control_plane_required"]) is bool, f"Invalid control-plane flag in {identifier}")
        if "discovery_note" in component:
            require(text(component["discovery_note"]), f"Invalid discovery note in {identifier}")
        streams = set()
        for evidence in records(component.get("evidence", []), f"{identifier} evidence"):
            stream = evidence.get("stream")
            require(text(stream) and stream not in streams and text(evidence.get("reference")),
                    f"Invalid or duplicate evidence stream in {identifier}")
            streams.add(stream)
            require(evidence.get("presence") in ("present", "absent", "unknown"), f"Invalid presence in {identifier}")
            parse_date(evidence.get("date"), f"{identifier}/{stream} evidence")
            require(isinstance(evidence.get("quality", {}), dict), f"Invalid evidence quality in {identifier}")
            for key, value in evidence.get("quality", {}).items():
                if key.endswith("_seconds"):
                    require(type(value) in (int, float) and math.isfinite(value),
                            f"Invalid quality measurement in {identifier}/{stream}")
                else:
                    require(value in ("pass", "fail", "unknown"), f"Invalid quality status in {identifier}/{stream}")
            observed = set()
            for event in records(evidence.get("events", []), f"{identifier}/{stream} events"):
                selector(event.get("selector"), identifier)
                key = canonical(event["selector"])
                require(key not in observed, f"Duplicate event evidence in {identifier}/{stream}")
                observed.add(key)
                require(event.get("observation") in ("present", "absent", "unknown")
                        and strings(event.get("fields", [])) and isinstance(event.get("checks", {}), dict),
                        f"Invalid event evidence in {identifier}")
                require(all(v in ("pass", "fail", "unknown") for v in event.get("checks", {}).values()),
                        f"Invalid event check status in {identifier}")
    for component in components:
        for field in ("control_plane", "audit_component"):
            if field in component:
                require(component[field] in component_ids - {component["id"]},
                        f"Invalid {field} link for {component['id']}")
    for item in records(app.get("additional_selections", []), "additional_selections"):
        validate_selection(item, knowledge, as_of)
    decisions = records(app.get("scope_decisions", []), "scope_decisions")
    keys = set()
    supplements = {item["id"] for item in policy["supplements"]}
    for item in decisions:
        row = item.get("input")
        require(item.get("component") in component_ids and isinstance(row, dict)
                and set(row) == set(REFERENCE_FIELDS) and text(item.get("reason")),
                "Scope decision requires component, exact input tuple and reason")
        require(row["collection"] in knowledge and text(row["analytic"]), "Invalid scope decision input")
        kb = knowledge[row["collection"]]
        analytic = kb.resolve(row["analytic"], SELECTION_TYPES["analytic"])
        require(any(all(ref.get(k) == row[k] for k in REFERENCE_FIELDS)
                    for ref in kb.inputs_by_analytic[analytic]), "Scope decision does not match a pinned input")
        review(item.get("review"), "scope decision", as_of)
        require(text(item["review"].get("reference")), "Scope decision requires a review reference")
        if "expires" in item:
            parse_date(item["expires"], "scope decision expiry")
        if "selector" in item:
            selector(item["selector"], "scope decision selector")
        key = canonical([item["component"], row, item.get("selector")])
        require(key not in keys, "Duplicate scope decision")
        keys.add(key)
        require(item.get("status") in ("not_applicable", "alternative"), "Invalid scope decision status")
        if item["status"] == "alternative":
            require(item.get("supplement") in supplements, "Alternative must identify a local supplement")


def context_match(component, collection, platforms=None):
    contexts = component.get("attack_context", [])
    if not contexts:
        return "unknown"
    if any(context["collection"] == collection and (not platforms or context["platform"] in platforms)
           for context in contexts):
        return "match"
    return "outside"


def scope_match(component, conditions):
    results = []
    for key, expected in conditions.items():
        if key in ("collection", "platform"):
            continue
        if key == "role":
            roles = component.get("roles", [])
            results.append("match" if expected in roles else "outside" if roles else "unknown")
        else:
            value = component.get(key)
            results.append("match" if value == expected else "outside" if value is not None else "unknown")
    if "collection" in conditions:
        results.append(context_match(component, conditions["collection"],
                                     [conditions["platform"]] if "platform" in conditions else None))
    elif "platform" in conditions:
        contexts = component.get("attack_context", [])
        results.append("match" if any(c["platform"] == conditions["platform"] for c in contexts)
                       else "outside" if contexts else "unknown")
    return "outside" if "outside" in results else "unknown" if "unknown" in results else "match"


def rule_matches_ref(rule, ref):
    return (rule["scope"]["collection"] == ref["collection"] and rule["upstream_name"] == ref["name"]
            and all(rule[key] == ref.get(key) for key in ("channel", "data_component", "analytic") if key in rule))


def matching_rules(policy, component, ref):
    rules = [rule for rule in policy["source_rules"]
             if rule_matches_ref(rule, ref) and scope_match(component, rule["scope"]) == "match"]
    if not rules:
        return []
    # A reviewed tuple override supersedes a general source-name rule.
    specificity = max(sum(key in rule for key in ("channel", "data_component", "analytic")) for rule in rules)
    return [rule for rule in rules
            if sum(key in rule for key in ("channel", "data_component", "analytic")) == specificity]


def extract(rule, ref):
    """Return (native selector, reviewed applicability) pairs, or an empty list."""
    extraction = rule["extraction"]
    grammar = extraction["grammar"]
    channel = ref.get("channel")
    if not isinstance(channel, str):
        return []
    if grammar == "exact":
        return [(native, True) for native in extraction["selectors"]]
    hint = "EventCode" if grammar == "event-code-list" else extraction.get("hint_field")
    if grammar != "bare-list":
        match = re.fullmatch(re.escape(hint) + r"\s*=\s*(.+)", channel.strip())
        if not match:
            return []
        channel = match[1]
    values = [value.strip() for value in channel.split(",")]
    pattern = r"[0-9]+" if grammar == "event-code-list" else r"[A-Za-z0-9_][A-Za-z0-9_.:-]*"
    if not all(re.fullmatch(pattern, value) for value in values):
        return []
    approved = extraction.get("verified_values", values)
    return [({**extraction.get("fixed_fields", {}), extraction["native_field"]: value}, value in approved)
            for value in dict.fromkeys(values)]


def input_key(ref):
    return canonical({key: ref.get(key) for key in ("collection", "data_component_stix_id", "name", "channel")})


def evidence_status(requirement, evidence, quality, as_of):
    """Assess a single native selector using dated, safe evidence summaries."""
    result = {"status": "unknown", "observed": False, "findings": []}
    if not evidence:
        result["findings"].append("No source evidence")
        return result
    result["evidence"] = {"date": evidence["date"], "reference": evidence["reference"],
                          "presence": evidence["presence"], "quality": evidence.get("quality", {})}
    age = (as_of - parse_date(evidence["date"], "evidence")).days
    if age < 0 or age > quality["evidence_max_age_days"]:
        result["findings"].append("Evidence is future-dated or stale")
        return result
    events = evidence.get("events", [])
    if evidence["presence"] == "absent" and any(event["observation"] == "present" for event in events):
        result["findings"].append("Contradictory source and event evidence")
        return result
    event = next((event for event in events if event["selector"] == requirement["selector"]), None)
    if event:
        result["evidence"]["event"] = event
    if evidence["presence"] == "unknown" and event and event["observation"] == "present":
        result["findings"].append("Source presence has not been established")
        return result
    if evidence["presence"] == "absent" or event and event["observation"] == "absent":
        return {**result, "status": "missing", "findings": ["Confirmed absent"]}
    if not event or event["observation"] != "present":
        result["findings"].append("Native event unverified")
        return result
    result["observed"] = True
    missing = sorted(set(requirement["required_fields"]) - set(event.get("fields", [])))
    result["observed_fields"] = sorted(event.get("fields", []))
    if missing:
        result["findings"].append("Missing required fields: " + ", ".join(missing))
    for check in requirement["checks"]:
        if event.get("checks", {}).get(check) != "pass":
            result["findings"].append(f"Check {check} failed or unverified")
    measured = evidence.get("quality", {})
    for key, threshold in (("ingestion_lag", "max_ingestion_lag_seconds"), ("clock_skew", "max_clock_skew_seconds")):
        value = measured.get(key + "_seconds")
        if value is not None:
            passed = type(value) in (int, float) and (abs(value) if key == "clock_skew" else value) >= 0
            passed = passed and abs(value) <= quality[threshold]
        else:
            passed = measured.get(key) == "pass"
        if not passed:
            result["findings"].append(f"{key} failed or unverified")
    result["status"] = "partial" if result["findings"] else "onboarded"
    return result


def rollup_status(events):
    statuses = {event["status"] for event in events}
    if statuses == {"onboarded"}:
        return "onboarded"
    if statuses == {"missing"}:
        return "missing"
    if statuses & {"onboarded", "partial"}:
        return "partial"
    return "unknown"


class Assessment:
    def __init__(self, app, policy, knowledge, as_of):
        self.app = app
        self.policy = policy
        self.knowledge = knowledge
        self.as_of = as_of
        self.components = {component["id"]: component for component in app["components"]}
        self.supplements = {item["id"]: item for item in policy["supplements"]}
        self.requirements = {}
        self.findings = {"unresolved_selected": {}, "excluded": {}}
        self.inventory_findings = []
        self.selected_occurrences = defaultdict(set)
        self.used_decisions = set()

    def finding(self, section, component, reason, driver, **details):
        item = {"component": component, "reason": reason, **details}
        key = canonical(item)
        row = self.findings[section].setdefault(key, {**item, "drivers": []})
        if driver not in row["drivers"]:
            row["drivers"].append(driver)

    def add_requirement(self, component, rule, native, tier, driver):
        key = (component["id"], rule["stream"], canonical(native))
        row = self.requirements.setdefault(key, {
            "component": component["id"], "stream": rule["stream"], "selector": native,
            "classification": rule["classification"], "owner": component["owner"], "tier": tier,
            "required_fields": [], "checks": [], "drivers": [],
        })
        require(row["classification"] == rule["classification"],
                f"Conflicting classification for {component['id']}/{rule['stream']}")
        row["tier"] = min(row["tier"], tier)
        row["required_fields"] = sorted(set(row["required_fields"]) | set(rule.get("required_fields", [])))
        row["checks"] = sorted(set(row["checks"]) | set(rule.get("checks", [])))
        if driver not in row["drivers"]:
            row["drivers"].append(driver)

    def apply_supplement(self, component, supplement, additional_driver=None, tier=None):
        for native in supplement["selectors"]:
            self.add_requirement(component, supplement, native, supplement["tier"], {
                "kind": "local", "supplement": supplement["id"], "driver": supplement["driver"],
                "review": supplement["review"], "tier": supplement["tier"],
            })
            if additional_driver:
                self.add_requirement(component, supplement, native, tier, additional_driver)

    def decision(self, component, ref, native, driver):
        for index, item in enumerate(self.app.get("scope_decisions", [])):
            if (item["component"] != component["id"] or item.get("selector") != native
                    or any(item["input"][key] != ref.get(key) for key in REFERENCE_FIELDS)):
                continue
            self.used_decisions.add(index)
            if "expires" in item and parse_date(item["expires"], "scope decision expiry") < self.as_of:
                finding = {"component": component["id"], "reason": "Scope decision expired", "decision": item}
                if finding not in self.inventory_findings:
                    self.inventory_findings.append(finding)
                return False
            if item["status"] == "alternative":
                supplement = self.supplements[item["supplement"]]
                if scope_match(component, supplement["scope"]) != "match":
                    self.finding("unresolved_selected", component["id"], "Alternative is outside verified scope",
                                 driver, input=ref, selector=native, decision=item)
                    return True
                self.apply_supplement(component, supplement, {**driver, "input": ref, "alternative": item},
                                      driver["tier"])
            self.finding("excluded", component["id"], item["reason"], driver, input=ref,
                         selector=native, status=item["status"], decision=item)
            return True
        return False

    def apply_reference(self, component, ref, driver):
        self.selected_occurrences[input_key(ref)].add((component["id"], ref["analytic"]))
        if self.decision(component, ref, None, driver):
            return
        if ref.get("issue"):
            self.finding("unresolved_selected", component["id"], ref["issue"], driver, input=ref)
            return
        rules = matching_rules(self.policy, component, ref)
        if not rules:
            self.finding("unresolved_selected", component["id"], "No reviewed native source rule", driver, input=ref)
            return
        if len(rules) > 1:
            combinations = {rule.get("combination") for rule in rules}
            if len(combinations) != 1 or None in combinations or "" in combinations:
                self.finding("unresolved_selected", component["id"], "Ambiguous overlapping source rules",
                             driver, input=ref, rules=[rule["id"] for rule in rules])
                return
        for rule in rules:
            extracted = extract(rule, ref)
            if not extracted:
                self.finding("unresolved_selected", component["id"], "Unsupported channel expression", driver,
                             input=ref, rule=rule["id"])
            for native, approved in extracted:
                if self.decision(component, ref, native, driver):
                    continue
                if approved:
                    self.add_requirement(component, rule, native, driver["tier"],
                                         {**driver, "input": ref, "source_rule": rule["id"],
                                          "source_review": rule["review"]})
                else:
                    self.finding("unresolved_selected", component["id"], "Native selector applicability unverified",
                                 driver, input=ref, selector=native, rule=rule["id"])

    def apply_selection(self, selection):
        kb = self.knowledge[selection["collection"]]
        analytics = kb.expand(selection)
        driver = {"kind": "attack", "selection": selection["id"], "selection_kind": selection["kind"],
                  "collection": selection["collection"], "tier": selection["tier"], "driver": selection["driver"],
                  "scope": selection.get("scope", {}), "review": selection["review"]}
        applicable = [component for component in self.components.values()
                      if scope_match(component, selection.get("scope", {})) == "match"]
        uncertain = [component for component in self.components.values()
                     if scope_match(component, selection.get("scope", {})) == "unknown"]
        for component in uncertain:
            self.finding("unresolved_selected", component["id"], "Selection scope is uncertain", driver)
        if not applicable and not uncertain:
            if self.app.get("inventory_complete", False):
                self.finding("excluded", None, "Outside reviewed application inventory", driver, status="not_applicable")
            else:
                self.finding("unresolved_selected", None, "Selection scope not established in incomplete inventory", driver)
        if not analytics and applicable:
            self.finding("unresolved_selected", None, "Selection has no active analytics", driver,
                         components=[component["id"] for component in applicable])
        for analytic in analytics:
            item = kb.analytics[analytic]
            analytic_id = external_id(item)
            for component in applicable:
                match = context_match(component, kb.name, item.get("x_mitre_platforms"))
                if match == "outside":
                    self.finding("excluded", component["id"], "Analytic outside reviewed platform context", driver,
                                 analytic=analytic_id, status="not_applicable")
                elif match == "unknown":
                    self.finding("unresolved_selected", component["id"], "ATT&CK platform context is unknown", driver,
                                 analytic=analytic_id)
                elif not kb.inputs_by_analytic[analytic]:
                    self.finding("unresolved_selected", component["id"], "Analytic has no log-source references", driver,
                                 analytic=analytic_id)
                else:
                    for ref in kb.inputs_by_analytic[analytic]:
                        self.apply_reference(component, ref, driver)

    def apply_policy(self):
        for component in self.components.values():
            for supplement in self.policy["supplements"]:
                match = scope_match(component, supplement["scope"])
                if match == "match":
                    self.apply_supplement(component, supplement)
                elif match == "unknown" and component.get("product") == supplement["scope"]["product"]:
                    self.finding("unresolved_selected", component["id"], "Local requirement scope is uncertain",
                                 {"kind": "local", "supplement": supplement["id"], "driver": supplement["driver"]})
            if not component.get("product"):
                self.inventory_findings.append({"component": component["id"], "reason": "Product unresolved"})
            if not component.get("attack_context") and not component.get("audit_component"):
                self.inventory_findings.append({"component": component["id"], "reason": "ATT&CK platform context unavailable"})
            if component.get("control_plane_required") and not component.get("control_plane"):
                self.inventory_findings.append({"component": component["id"], "reason": "Expected control-plane link unresolved"})
            if component.get("discovery_note"):
                self.inventory_findings.append({"component": component["id"], "reason": component["discovery_note"]})
        for selection in [*self.policy["selections"], *self.app.get("additional_selections", [])]:
            self.apply_selection(selection)
        for index, decision in enumerate(self.app.get("scope_decisions", [])):
            if index not in self.used_decisions:
                self.inventory_findings.append({"component": decision["component"], "reason": "Unused scope decision",
                                                "decision": decision})

    def discovery(self):
        candidates = {}
        for collection in self.knowledge.values():
            for analytic, refs in collection.inputs_by_analytic.items():
                for ref in refs:
                    self.add_candidate(candidates, ref, collection.analytics[analytic].get("x_mitre_platforms", []))
            for key in collection.permutations.keys() - collection.linked_inputs:
                self.add_candidate(candidates, collection.permutations[key], None)
        return [candidates[key] for key in sorted(candidates)]

    def add_candidate(self, candidates, ref, platforms):
        relevant = [component for component in self.components.values()
                    if context_match(component, ref["collection"], platforms) == "match"]
        if not relevant:
            return
        key = input_key(ref)
        row = candidates.setdefault(key, {
            **{k: ref.get(k) for k in ("collection", "data_component", "data_component_stix_id", "name", "channel")},
            "analytics": [], "candidate_components": [], "source_rule_candidates": [],
            "standalone_permutation": "analytic" not in ref,
            "selected_occurrences": [{"component": component, "analytic": analytic}
                                     for component, analytic in sorted(self.selected_occurrences[key])],
        })
        if "analytic" in ref:
            occurrence = {k: ref[k] for k in ("analytic", "analytic_stix_id", "platforms", "strategies", "techniques",
                                               "strategy_stix_ids", "technique_stix_ids")}
            if ref.get("issue"):
                occurrence["issue"] = ref["issue"]
            if occurrence not in row["analytics"]:
                row["analytics"].append(occurrence)
        row["candidate_components"] = sorted(set(row["candidate_components"]) | {comp["id"] for comp in relevant})
        for component in relevant:
            for rule in matching_rules(self.policy, component, ref):
                match = {"component": component["id"], "rule": rule["id"],
                         "analytic": ref.get("analytic"),
                         "native_hints": [{"selector": native, "reviewed": approved}
                                          for native, approved in extract(rule, ref)]}
                if match not in row["source_rule_candidates"]:
                    row["source_rule_candidates"].append(match)

    def assess_sources(self):
        groups = {}
        for key, requirement in sorted(self.requirements.items()):
            component = self.components[requirement["component"]]
            stream = requirement["stream"]
            evidence = next((item for item in component.get("evidence", []) if item["stream"] == stream), None)
            assessed = {**requirement, **evidence_status(requirement, evidence, self.policy["quality"], self.as_of)}
            group = groups.setdefault(key[:2], {
                "component": component["id"], "product": component["product"], "stream": stream,
                "classification": requirement["classification"], "owner": component["owner"],
                "tier": requirement["tier"], "events": [],
            })
            require(group["classification"] == requirement["classification"],
                    f"Conflicting classification on stream {component['id']}/{stream}")
            group["tier"] = min(group["tier"], requirement["tier"])
            group["events"].append(assessed)
        for group in groups.values():
            group["status"] = rollup_status(group["events"])
            group["required_count"] = len(group["events"])
            group["observed_count"] = sum(event["observed"] for event in group["events"])
        return list(groups.values())

    def summarize(self, sources):
        taxonomy = self.policy["taxonomy"]
        views = {
            "domain": {key: dict.fromkeys(STATUSES, 0) for key in (*taxonomy["domains"], "Cross-cutting")},
            "classification": {key: dict.fromkeys(STATUSES, 0)
                               for key in (*taxonomy["layers"], *taxonomy["cross_cutting"])},
            "tier": {str(tier): dict.fromkeys(STATUSES, 0) for tier in (1, 2, 3)},
        }
        def count(view, key, state):
            counts = views[view].setdefault(key, {status: 0 for status in STATUSES})
            counts[state] += 1
        for source in sources:
            classification = source["classification"]
            domain = taxonomy["layers"].get(classification, {}).get("domain", "Cross-cutting")
            count("domain", domain, source["status"])
            count("classification", classification, source["status"])
            count("tier", str(source["tier"]), source["status"])
        totals = Counter(source["status"] for source in sources)
        applicable = len(sources)
        return {
            "source_counts": {status: totals[status] for status in STATUSES},
            "applicable_source_count": applicable,
            "coverage_percent": round(100 * totals["onboarded"] / applicable, 2) if applicable else None,
            "required_native_selectors": sum(source["required_count"] for source in sources),
            "observed_native_selectors": sum(source["observed_count"] for source in sources),
            "unresolved_selected_findings": len(self.findings["unresolved_selected"]),
            "excluded_findings": len(self.findings["excluded"]),
            **views,
        }

    def linked_views(self, sources):
        def links(*components):
            return [{"component": source["component"], "stream": source["stream"]}
                    for source in sources if source["component"] in components]
        suppliers = []
        pairs = []
        for component in self.components.values():
            identifier = component["id"]
            if component.get("supplier"):
                suppliers.append({"component": identifier, "supplier": component["supplier"],
                                  "owner": component["owner"],
                                  "sources": links(identifier, component.get("audit_component"),
                                                   component.get("control_plane"))})
            if component.get("control_plane"):
                pairs.append({"component": identifier, "control_plane": component["control_plane"],
                              "data_plane_sources": links(identifier),
                              "control_plane_sources": links(component["control_plane"])})
        return suppliers, pairs

    def run(self):
        self.apply_policy()
        sources = self.assess_sources()
        discovery = self.discovery()
        suppliers, pairs = self.linked_views(sources)
        for pair in pairs:
            if not pair["data_plane_sources"] or not pair["control_plane_sources"]:
                self.inventory_findings.append({"component": pair["component"],
                                                "reason": "Managed-service source pair incomplete", "pair": pair})
        return {
            "application": self.app["id"],
            "name": self.app["name"],
            "owner": self.app["owner"],
            "target": self.app["target"],
            "evidence_mode": self.app.get("evidence_mode", "unspecified"),
            "quality_policy": self.policy["quality"],
            "as_of": self.as_of.isoformat(),
            "summary": {**self.summarize(sources), "discovery_candidates": len(discovery),
                        "inventory_findings": len(self.inventory_findings)},
            "assessments": sources,
            **{section: [rows[key] for key in sorted(rows)] for section, rows in self.findings.items()},
            "inventory_findings": self.inventory_findings,
            "supplier_view": suppliers,
            "managed_service_pairs": pairs,
            "discovery": discovery,
        }
