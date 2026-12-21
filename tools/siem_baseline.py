#!/usr/bin/env python3
"""One CLI for the local ATT&CK knowledge and application gap assessment."""

import argparse
from datetime import date
import json
import os
from pathlib import Path
import sys
import tempfile
from urllib.error import URLError

from attack_kb import COLLECTIONS, InputError, cache_location, digest, fetch, load, validate_lock
from assessment import Assessment, canonical, parse_date, read_yaml, validate_app, validate_policy

ROOT = Path(__file__).resolve().parent.parent
VERSION = "0.1.0"


def json_text(value):
    return json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def cell(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|").replace("\n", " ")


def table(headers, rows):
    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
            *["| " + " | ".join(cell(value) for value in row) + " |" for row in rows]]


def markdown_report(report):
    summary = report["summary"]
    coverage = "Undefined" if summary["coverage_percent"] is None else f'{summary["coverage_percent"]:.2f}%'
    counts = summary["source_counts"]
    lines = [
        f'# {cell(report["name"])} — logging gap report', "",
        f'ATT&CK v{report["attack_release"]} · As of {report["as_of"]} · Target {cell(report["target"]["id"])}'
        f' · Evidence: {cell(report["evidence_mode"])}',
        "", f'**Evidence-backed source coverage: {coverage}** '
        f'({counts["onboarded"]} of {summary["applicable_source_count"]} assessable streams).',
        "", f'{summary["required_native_selectors"]} required native selectors, '
        f'{summary["observed_native_selectors"]} observed. '
        f'{summary["unresolved_selected_findings"]} unresolved selected findings, '
        f'{summary["discovery_candidates"]} upstream discovery tuples.', "",
        "Unresolved selected inputs are reported outside the coverage denominator. "
        "The report evaluates collection evidence; detection validation requires test results.", "",
        "## Source assessment", "",
        *table(["Component", "Stream", "Layer", "Tier", "Owner", "Observed / required", "Status"],
               [(row["component"], row["stream"], row["classification"], row["tier"], row["owner"],
                 f'{row["observed_count"]}/{row["required_count"]}', row["status"]) for row in report["assessments"]]),
        "", "## Coverage by domain", "",
        *table(["Domain", "Onboarded", "Partial", "Missing", "Unknown"],
               [(key, counts["onboarded"], counts["partial"], counts["missing"], counts["unknown"])
                for key, counts in sorted(summary["domain"].items())]),
        "", "## Coverage by layer and cross-cutting category", "",
        *table(["Classification", "Onboarded", "Partial", "Missing", "Unknown"],
               [(key, counts["onboarded"], counts["partial"], counts["missing"], counts["unknown"])
                for key, counts in sorted(summary["classification"].items())]),
        "", "## Coverage by tier", "",
        *table(["Tier", "Onboarded", "Partial", "Missing", "Unknown"],
               [(key, counts["onboarded"], counts["partial"], counts["missing"], counts["unknown"])
                for key, counts in sorted(summary["tier"].items())]),
        "", "## Native event gaps and lineage", "",
    ]
    event_rows = []
    for source in report["assessments"]:
        for event in source["events"]:
            refs = []
            for driver in event["drivers"]:
                ref = driver.get("input", {})
                refs.append("/".join(ref.get("techniques", []) + ref.get("strategies", [])
                                     + [value for value in (ref.get("analytic"), ref.get("data_component")) if value])
                            or driver.get("supplement", driver.get("selection", "")))
            event_rows.append((source["component"], source["stream"], canonical(event["selector"]),
                               event["status"], ", ".join(dict.fromkeys(refs)), "; ".join(event["findings"])))
    lines += table(["Component", "Stream", "Native selector", "Status", "Drivers", "Evidence findings"], event_rows)
    lines += ["", "## Unresolved selected inputs", ""]
    lines += table(["Component", "ATT&CK input or selection", "Native hint", "Reason"], [
        (row.get("component") or "Application", " / ".join(
            str(value) for value in (row.get("input", {}).get("analytic") or row.get("analytic")
                                     or row["drivers"][0].get("selection") or row["drivers"][0].get("supplement"),
                                     row.get("input", {}).get("data_component"), row.get("input", {}).get("name"))
            if value), canonical(row["selector"]) if row.get("selector") else row.get("input", {}).get("channel", ""),
         row["reason"]) for row in report["unresolved_selected"]])
    lines += ["", "## Scope exclusions and alternatives", ""]
    lines += table(["Component", "Analytic or selection", "Native hint", "Decision"], [
        (row.get("component") or "Application",
         row.get("input", {}).get("analytic") or row.get("analytic") or row["drivers"][0].get("selection"),
         canonical(row["selector"]) if row.get("selector") else row.get("input", {}).get("channel", ""),
         row["reason"]) for row in report["excluded"]])
    lines += ["", "## Inventory and dependency findings", ""]
    lines += table(["Component", "Reason"], [(row["component"], row["reason"]) for row in report["inventory_findings"]])
    lines += ["", "## Supplier view", ""]
    lines += table(["Component", "Supplier", "Linked sources"], [
        (item["component"], item["supplier"], ", ".join(f'{source["component"]}/{source["stream"]}'
                                                      for source in item["sources"]) or "Unresolved")
        for item in report["supplier_view"]])
    lines += ["", f'Complete discovery, exclusions, field checks, managed-service links and provenance are in '
              f'[assessment.json](assessment.json). ATT&CK lock SHA-256: {report["provenance"]["lock_sha256"]}.', ""]
    return "\n".join(lines)


def write_atomic(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as file:
        staged = Path(file.name)
        try:
            file.write(content)
            file.close()
            staged.replace(path)
        finally:
            staged.unlink(missing_ok=True)


def argument_parser():
    default_cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "siem-baseline" / "attack"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, default=Path(os.environ.get("SIEM_ATTACK_CACHE", default_cache)),
                        help="External verified ATT&CK cache (or SIEM_ATTACK_CACHE)")
    parser.add_argument("--lock", type=Path, default=ROOT / "attack.lock.yaml")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("fetch", help="Fetch and verify every locked bundle and licence")
    commands.add_parser("stats", help="Show object types, active references and upstream issue counts")
    commands.add_parser("issues", help="Show exact upstream reference anomalies")
    query = commands.add_parser("query", help="Query original STIX objects in the complete offline KB")
    query.add_argument("--collection", choices=COLLECTIONS)
    query.add_argument("--id", help="ATT&CK external or STIX ID")
    query.add_argument("--type", dest="obj_type", help="Any STIX object type")
    query.add_argument("--active", action="store_true", help="Current active versions only")
    query.add_argument("--related", action="store_true", help="Include one-hop STIX relationships and references")
    query.add_argument("--limit", type=int, help="Optional maximum result count per collection")
    for command in ("validate", "assess"):
        sub = commands.add_parser(command, help="Validate policy and inventory" if command == "validate"
                                  else "Compile and assess one application")
        sub.add_argument("app", type=Path, nargs="?" if command == "validate" else None,
                         help="Application YAML path; validate defaults to all application files")
        sub.add_argument("--policy", type=Path, default=ROOT / "baseline.yaml")
        sub.add_argument("--as-of", default=date.today().isoformat())
        if command == "assess":
            sub.add_argument("--output-dir", type=Path, default=ROOT / "reports")
    return parser


def main():
    parser = argument_parser()
    args = parser.parse_args()
    try:
        lock = read_yaml(args.lock)
        validate_lock(lock)
        directory = cache_location(args.cache_dir, lock, ROOT)
        if args.command == "fetch":
            fetch(lock, directory)
            print(f"Verified ATT&CK {lock['release']} at {directory}")
            return
        knowledge = load(lock, directory)
        if args.command == "stats":
            print(json_text({"release": lock["release"],
                             "collections": {key: collection.stats() for key, collection in knowledge.items()}}), end="")
            return
        if args.command == "issues":
            print(json_text({key: collection.issues for key, collection in knowledge.items()}), end="")
            return
        if args.command == "query":
            if args.related and not args.id or args.limit is not None and args.limit < 1:
                raise InputError("--related requires --id; --limit must be positive")
            results = {}
            found = False
            for key, collection in knowledge.items():
                if args.collection and key != args.collection:
                    continue
                objects = collection.query(args.id, args.obj_type, args.active, args.related)
                found |= bool(objects)
                results[key] = {"count": len(objects), "objects": objects[:args.limit]}
            if args.id and not found:
                raise InputError(f"No matching ATT&CK objects for {args.id}")
            print(json_text(results), end="")
            return
        as_of = parse_date(args.as_of, "as-of date")
        policy = validate_policy(read_yaml(args.policy), knowledge, lock["release"], as_of)
        apps = [args.app] if args.app else sorted((ROOT / "apps").glob("*.yaml"))
        if not apps:
            raise InputError("No application YAML files")
        for path in apps:
            app = read_yaml(path)
            validate_app(app, policy, knowledge, as_of)
            report = Assessment(app, policy, knowledge, as_of).run()
            if args.command == "validate":
                print(f"Validated {path} ({len(report['assessments'])} assessable sources)")
                continue
            report["attack_release"] = lock["release"]
            report["provenance"] = {
                "lock_sha256": digest(args.lock.read_bytes()), "policy_sha256": digest(args.policy.read_bytes()),
                "application_sha256": digest(path.read_bytes()), "tool_version": VERSION,
                "tool_sha256": {name: digest((ROOT / "tools" / name).read_bytes())
                                for name in ("siem_baseline.py", "attack_kb.py", "assessment.py")},
                "knowledge": {key: collection.stats() for key, collection in knowledge.items()},
            }
            output = args.output_dir / app["id"]
            write_atomic(output / "assessment.json", json_text(report))
            write_atomic(output / "report.md", markdown_report(report))
            print(f"Report: {output / 'report.md'}")
            print(json_text(report["summary"]), end="")
    except (InputError, OSError, URLError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
