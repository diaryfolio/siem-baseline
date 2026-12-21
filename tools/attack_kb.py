"""Read the complete, pinned ATT&CK STIX bundles without modifying their contents."""

from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import tempfile
from urllib.request import urlopen

COLLECTIONS = ("enterprise-attack", "mobile-attack", "ics-attack")
REPOSITORY = "https://github.com/mitre-attack/attack-stix-data"
RAW_URL = "https://raw.githubusercontent.com/mitre-attack/attack-stix-data"
SELECTION_TYPES = {
    "technique": "attack-pattern",
    "strategy": "x-mitre-detection-strategy",
    "analytic": "x-mitre-analytic",
}


class InputError(ValueError):
    """Invalid input, integrity failure or an unresolved configured identifier."""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def active(obj):
    return not obj.get("revoked", False) and not obj.get("x_mitre_deprecated", False)


def external_id(obj):
    for ref in obj.get("external_references", []):
        if ref.get("source_name") in ("mitre-attack", "mitre-mobile-attack", "mitre-ics-attack"):
            if ref.get("external_id"):
                return ref["external_id"]
    return None


def validate_lock(lock):
    if not isinstance(lock, dict):
        raise InputError("Lock must be a mapping")
    if (lock.get("repository") != REPOSITORY or lock.get("stix_version") != "2.1"
            or not re.fullmatch(r"[0-9]+\.[0-9]+", str(lock.get("release", "")))
            or not re.fullmatch(r"[a-f0-9]{40}", str(lock.get("commit", "")))):
        raise InputError("Lock must pin an official STIX 2.1 release and full commit")
    if not isinstance(lock.get("review"), dict) or not lock["review"].get("reference"):
        raise InputError("Lock requires its review reference")
    collections = lock.get("collections")
    if not isinstance(collections, list) or len(collections) != len(COLLECTIONS):
        raise InputError("Lock must contain all three ATT&CK collections")
    if any(not isinstance(item, dict) for item in collections):
        raise InputError("Invalid locked collection")
    if {item.get("id") for item in collections} != set(COLLECTIONS):
        raise InputError("Lock must contain Enterprise, Mobile and ICS exactly once")
    for item in collections:
        expected = f'{item["id"]}/{item["id"]}-{lock["release"]}.json'
        if item.get("path") != expected:
            raise InputError(f"Unexpected locked path for {item['id']}")
    license_entry = lock.get("license")
    if not isinstance(license_entry, dict) or license_entry.get("path") != "LICENSE.txt":
        raise InputError("Lock must include the official licence")
    for item in [*collections, license_entry]:
        if (type(item.get("bytes")) is not int or item["bytes"] <= 0
                or not re.fullmatch(r"[a-f0-9]{64}", str(item.get("sha256", "")))):
            raise InputError(f"Invalid locked size or digest for {item['path']}")


def cache_location(cache_dir, lock, root):
    directory = Path(cache_dir).expanduser().resolve()
    if directory == root or root in directory.parents:
        raise InputError("The ATT&CK cache must be outside the checkout")
    return directory / lock["release"] / lock["commit"]


def checked_bytes(path, entry):
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise InputError(f"Missing or unreadable cache file {entry['path']}; run fetch") from exc
    if len(data) != entry["bytes"] or digest(data) != entry["sha256"]:
        raise InputError(f"Integrity check failed for {entry['path']}; run fetch")
    return data


def parse_bundle(data, name):
    try:
        bundle = json.loads(data)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise InputError(f"Invalid STIX JSON in {name}") from exc
    if (not isinstance(bundle, dict) or bundle.get("type") != "bundle"
            or not isinstance(bundle.get("objects"), list)):
        raise InputError(f"Invalid STIX bundle in {name}")
    if any(not isinstance(obj, dict) or not isinstance(obj.get("id"), str)
           or not isinstance(obj.get("type"), str) for obj in bundle["objects"]):
        raise InputError(f"Invalid STIX object in {name}")
    return bundle["objects"]


def fetch(lock, directory):
    """Install each immutable file atomically; never use an unverified download."""
    for entry in [*lock["collections"], lock["license"]]:
        path = directory / entry["path"]
        try:
            data = checked_bytes(path, entry)
        except InputError:
            url = f'{RAW_URL}/{lock["commit"]}/{entry["path"]}'
            with urlopen(url, timeout=90) as response:
                data = response.read(entry["bytes"] + 1)
            if len(data) != entry["bytes"] or digest(data) != entry["sha256"]:
                raise InputError(f"Download integrity check failed for {entry['path']}")
            if entry.get("id"):
                parse_bundle(data, entry["path"])
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
                staged = Path(temporary.name)
                try:
                    temporary.write(data)
                    temporary.close()
                    staged.replace(path)
                finally:
                    staged.unlink(missing_ok=True)
        if entry.get("id"):
            parse_bundle(data, entry["path"])


def reference_ids(obj):
    """Find STIX references throughout an object, including nested extensions."""
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key.endswith("_ref") and isinstance(value, str) and "--" in value:
                yield value
            elif key.endswith("_refs") and isinstance(value, list):
                yield from (ref for ref in value if isinstance(ref, str) and "--" in ref)
            yield from reference_ids(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from reference_ids(item)


class Collection:
    def __init__(self, name, objects):
        self.name = name
        self.objects = objects
        self.versions = defaultdict(list)
        self.by_external = defaultdict(set)
        self.neighbors = defaultdict(set)
        for obj in objects:
            self.versions[obj["id"]].append(obj)
            identifier = external_id(obj)
            if identifier:
                self.by_external[identifier].add(obj["id"])
            for ref in set(reference_ids(obj)):
                self.neighbors[obj["id"]].add(ref)
                self.neighbors[ref].add(obj["id"])
            if obj["type"] == "relationship":
                source, target = obj.get("source_ref"), obj.get("target_ref")
                if source and target:
                    self.neighbors[source].add(target)
                    self.neighbors[target].add(source)
        self.latest = {
            identifier: max(versions, key=lambda obj: obj.get("modified", obj.get("created", "")))
            for identifier, versions in self.versions.items()
        }
        self.active = {identifier: obj for identifier, obj in self.latest.items() if active(obj)}
        self.platforms = {platform for obj in self.active.values() for platform in obj.get("x_mitre_platforms", [])}
        self.issues = []
        self.techniques_by_strategy = defaultdict(set)
        self.strategies_by_technique = defaultdict(set)
        self.children = defaultdict(set)
        self.strategies_by_analytic = defaultdict(set)
        self.analytics_by_strategy = defaultdict(set)
        self.analytics = {
            identifier: obj for identifier, obj in self.active.items()
            if obj["type"] == "x-mitre-analytic"
        }
        self.components = {
            identifier: obj for identifier, obj in self.active.items()
            if obj["type"] == "x-mitre-data-component"
        }
        for obj in self.active.values():
            kind = obj.get("relationship_type")
            source, target = obj.get("source_ref"), obj.get("target_ref")
            if kind == "detects" and source in self.active and target in self.active:
                if (self.active[source]["type"] == "x-mitre-detection-strategy"
                        and self.active[target]["type"] == "attack-pattern"):
                    self.techniques_by_strategy[source].add(target)
                    self.strategies_by_technique[target].add(source)
            if kind == "subtechnique-of" and source in self.active and target in self.active:
                self.children[target].add(source)
            if obj["type"] == "x-mitre-detection-strategy":
                for ref in obj.get("x_mitre_analytic_refs", []):
                    if ref in self.analytics:
                        self.strategies_by_analytic[ref].add(obj["id"])
                        self.analytics_by_strategy[obj["id"]].add(ref)
                    else:
                        self.issues.append({"kind": "unresolved_analytic", "strategy": external_id(obj),
                                            "analytic_stix_id": ref})

        self.inputs_by_analytic = defaultdict(list)
        self.permutations = {}
        for identifier, component in self.components.items():
            for item in component.get("x_mitre_log_sources", []):
                key = (identifier, item.get("name"), item.get("channel"))
                self.permutations[key] = self.make_input(key)
        self.linked_inputs = set()
        for identifier, analytic in self.analytics.items():
            if not self.strategies_by_analytic[identifier]:
                self.issues.append({"kind": "analytic_without_strategy", "analytic": external_id(analytic)})
            refs = analytic.get("x_mitre_log_source_references", [])
            if not refs:
                self.issues.append({"kind": "analytic_without_log_sources", "analytic": external_id(analytic)})
            for item in refs:
                key = (item.get("x_mitre_data_component_ref"), item.get("name"), item.get("channel"))
                row = self.make_input(key)
                row["analytic"] = external_id(analytic)
                row["analytic_stix_id"] = identifier
                row["platforms"] = analytic.get("x_mitre_platforms", [])
                strategies = self.strategies_by_analytic[identifier]
                techniques = {
                    technique for strategy in self.strategies_by_analytic[identifier]
                    for technique in self.techniques_by_strategy[strategy]
                }
                row["strategies"] = self.ids(strategies)
                row["strategy_stix_ids"] = sorted(strategies)
                row["techniques"] = self.ids(techniques)
                row["technique_stix_ids"] = sorted(techniques)
                issue = None
                if key[0] not in self.components:
                    issue = "unresolved_data_component"
                elif key not in self.permutations:
                    issue = "unmatched_component_tuple"
                if issue:
                    row["issue"] = issue
                    self.issues.append({"kind": issue, **row})
                self.inputs_by_analytic[identifier].append(row)
                self.linked_inputs.add(key)

    def ids(self, identifiers):
        return sorted({external_id(self.latest[identifier]) or identifier for identifier in identifiers})

    def make_input(self, key):
        component, name, channel = key
        return {
            "collection": self.name,
            "data_component": external_id(self.latest.get(component, {})),
            "data_component_stix_id": component,
            "name": name,
            "channel": channel,
        }

    def resolve(self, identifier, expected_type):
        ids = {identifier} if identifier in self.latest else self.by_external.get(identifier, set())
        matches = [self.active[ref] for ref in ids
                   if ref in self.active and self.active[ref]["type"] == expected_type]
        if len(matches) != 1:
            raise InputError(f"{self.name}: {identifier} does not resolve to one active {expected_type}")
        return matches[0]["id"]

    def expand(self, selection):
        kind = selection["kind"]
        identifier = self.resolve(selection["id"], SELECTION_TYPES[kind])
        if kind == "analytic":
            return [identifier]
        if kind == "strategy":
            return sorted(self.analytics_by_strategy[identifier])
        techniques = {identifier}
        pending = [identifier]
        while pending:
            for child in self.children[pending.pop()] - techniques:
                techniques.add(child)
                pending.append(child)
        strategies = {strategy for technique in techniques for strategy in self.strategies_by_technique[technique]}
        return sorted({analytic for strategy in strategies for analytic in self.analytics_by_strategy[strategy]})

    def query(self, identifier=None, obj_type=None, active_only=False, related=False):
        ids = None
        if identifier:
            ids = ({identifier} if identifier in self.latest else set(self.by_external.get(identifier, set())))
            if related:
                ids |= {neighbor for ref in ids for neighbor in self.neighbors[ref]}
        objects = self.active.values() if active_only else self.objects
        return [obj for obj in objects if (ids is None or obj["id"] in ids)
                and (obj_type is None or obj["type"] == obj_type)]

    def stats(self):
        return {
            "records": len(self.objects),
            "object_types": dict(sorted(Counter(obj["type"] for obj in self.objects).items())),
            "active_strategies": sum(obj["type"] == "x-mitre-detection-strategy" for obj in self.active.values()),
            "active_analytics": len(self.analytics),
            "active_data_components": len(self.components),
            "log_reference_occurrences": sum(map(len, self.inputs_by_analytic.values())),
            "component_permutations": len(self.permutations),
            "standalone_permutations": len(self.permutations.keys() - self.linked_inputs),
            "issues": dict(sorted(Counter(issue["kind"] for issue in self.issues).items())),
        }


def load(lock, directory):
    checked_bytes(directory / lock["license"]["path"], lock["license"])
    return {
        item["id"]: Collection(item["id"], parse_bundle(checked_bytes(directory / item["path"], item), item["path"]))
        for item in lock["collections"]
    }
