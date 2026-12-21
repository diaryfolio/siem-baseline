"""Regression checks against the verified local ATT&CK release (offline)."""

from copy import deepcopy
from datetime import date, timedelta
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from attack_kb import InputError, cache_location, checked_bytes, digest, external_id, load, validate_lock
from assessment import Assessment, canonical, evidence_status, read_yaml, validate_app, validate_policy

ROOT = Path(__file__).resolve().parent.parent
AS_OF = date(2026, 12, 21)


class AssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock = read_yaml(ROOT / "attack.lock.yaml")
        validate_lock(cls.lock)
        default = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "siem-baseline" / "attack"
        directory = cache_location(os.environ.get("SIEM_ATTACK_CACHE", default), cls.lock, ROOT)
        cls.knowledge = load(cls.lock, directory)
        cls.policy = validate_policy(read_yaml(ROOT / "baseline.yaml"), cls.knowledge, cls.lock["release"], AS_OF)

    def run_app(self, app, policy=None, as_of=AS_OF):
        policy = policy or self.policy
        validate_app(app, policy, self.knowledge, as_of)
        return Assessment(app, policy, self.knowledge, as_of).run()

    def test_complete_knowledge_and_source_diagnostics(self):
        expected = {
            "enterprise-attack": (26699, 706, 1773, 4209, 50, 3),
            "mobile-attack": (2706, 125, 213, 624, 12, 0),
            "ics-attack": (2570, 104, 300, 435, 12, 3),
        }
        for name, collection in self.knowledge.items():
            stats = collection.stats()
            self.assertEqual(expected[name], (
                stats["records"], stats["active_strategies"], stats["active_analytics"],
                stats["log_reference_occurrences"], stats["issues"]["analytic_without_log_sources"],
                stats["issues"].get("unmatched_component_tuple", 0),
            ))
            self.assertGreater(stats["standalone_permutations"], 0)
            self.assertTrue(collection.query(obj_type="relationship"))
        enterprise = self.knowledge["enterprise-attack"]
        self.assertTrue(any(external_id(obj) == "AN0590"
                            for obj in enterprise.query("DET0210", related=True)))
        self.assertTrue(any(obj.get("revoked") or obj.get("x_mitre_deprecated")
                            for obj in enterprise.query(obj_type="attack-pattern")))
        self.assertEqual(18, len(self.knowledge["ics-attack"].query(obj_type="x-mitre-asset")))

    def test_mortgage_source_coverage_and_shared_supplier_links(self):
        report = self.run_app(read_yaml(ROOT / "apps/mortgage-app.yaml"))
        totals = report["summary"]
        self.assertEqual((11, 27, 14, 6), (totals["applicable_source_count"],
                         totals["required_native_selectors"], totals["observed_native_selectors"],
                         totals["unresolved_selected_findings"]))
        self.assertEqual({"onboarded": 2, "partial": 5, "missing": 2, "unknown": 2, "not_applicable": 0},
                         totals["source_counts"])
        self.assertEqual(18.18, totals["coverage_percent"])
        cloud = next(row for row in report["assessments"] if row["stream"] == "cloudtrail-management")
        self.assertEqual(8, cloud["required_count"])
        event = next(event for event in cloud["events"] if event["selector"]["eventName"] == "AttachUserPolicy")
        self.assertEqual("iam.amazonaws.com", event["selector"]["eventSource"])
        self.assertEqual("AN0771", event["drivers"][0]["input"]["analytic"])
        links = [row for row in report["supplier_view"] if row["component"] in ("aws-account", "cloudwatch")]
        self.assertEqual(links[0]["sources"], links[1]["sources"])
        self.assertEqual(1, len(report["managed_service_pairs"]))
        kubernetes = next(row for row in report["assessments"] if row["stream"] == "kubernetes-audit")
        self.assertEqual(4, kubernetes["required_count"])

    def test_windows_deduplication_and_approved_exclusions(self):
        app = read_yaml(ROOT / "apps/synthetic-windows-pilot.yaml")
        original = self.run_app(app)
        app["additional_selections"].append({
            **app["additional_selections"][0], "kind": "analytic", "id": "AN0590",
            "driver": "synthetic-overlapping-test",
        })
        report = self.run_app(app)
        self.assertEqual(original["summary"], report["summary"])
        source = report["assessments"][0]
        self.assertEqual("partial", source["status"])
        self.assertEqual({"4624", "4625"}, {event["selector"]["EventID"] for event in source["events"]})
        self.assertEqual(2, len(source["events"][0]["drivers"]))
        self.assertEqual({"4768", "4769"}, {item["selector"]["EventID"] for item in report["excluded"]
                                           if item.get("selector")})
        self.assertEqual({"WinEventLog:Sysmon"}, {item["input"]["name"] for item in report["unresolved_selected"]})
        self.assertEqual(canonical(report), canonical(self.run_app(app)))

    def test_mobile_and_ics_scope_with_unmapped_selected_inputs(self):
        components = []
        selections = []
        for collection in ("mobile-attack", "ics-attack"):
            kb = self.knowledge[collection]
            analytic = next(obj for identifier, obj in kb.analytics.items()
                            if kb.inputs_by_analytic[identifier] and obj.get("x_mitre_platforms"))
            identifier = collection.split("-")[0]
            components.append({"id": identifier, "product": f"example.{identifier}", "owner": "Synthetic owner",
                               "roles": ["demo"], "review": {"by": "synthetic", "date": AS_OF.isoformat()},
                               "attack_context": [{"collection": collection, "platform": analytic["x_mitre_platforms"][0]}]})
            selections.append({"collection": collection, "kind": "analytic", "id": external_id(analytic),
                               "scope": {"product": f"example.{identifier}"}, "tier": 1, "driver": "synthetic",
                               "review": {"by": "synthetic", "date": AS_OF.isoformat()}})
        app = {"id": "other-collections", "name": "Synthetic mobile and ICS scope", "owner": "Synthetic owner",
               "target": {"id": "demo", "platform": "generic"}, "components": components,
               "additional_selections": selections}
        report = self.run_app(app)
        self.assertIsNone(report["summary"]["coverage_percent"])
        self.assertEqual({"mobile-attack", "ics-attack"}, {row["collection"] for row in report["discovery"]})
        self.assertEqual({"mobile-attack", "ics-attack"},
                         {row["input"]["collection"] for row in report["unresolved_selected"]})

    def test_stale_absent_and_contradictory_evidence(self):
        requirement = {"selector": {"EventID": "4624"}, "required_fields": ["actor"], "checks": ["parse"]}
        evidence = {"presence": "present", "date": AS_OF.isoformat(), "reference": "synthetic",
                    "quality": {"ingestion_lag_seconds": 1, "clock_skew_seconds": 1},
                    "events": [{"selector": {"EventID": "4624"}, "observation": "present",
                                "fields": ["actor"], "checks": {"parse": "pass"}}]}
        quality = self.policy["quality"]
        self.assertEqual("onboarded", evidence_status(requirement, evidence, quality, AS_OF)["status"])
        self.assertEqual("unknown", evidence_status(requirement, evidence, quality, AS_OF + timedelta(days=91))["status"])
        evidence["presence"] = "absent"
        self.assertEqual("unknown", evidence_status(requirement, evidence, quality, AS_OF)["status"])
        evidence["events"][0]["observation"] = "absent"
        self.assertEqual("missing", evidence_status(requirement, evidence, quality, AS_OF)["status"])

    def test_expired_exclusion_and_ambiguous_mapping(self):
        app = read_yaml(ROOT / "apps/synthetic-windows-pilot.yaml")
        app["scope_decisions"][0]["expires"] = "2026-12-20"
        report = self.run_app(app)
        self.assertTrue(any(row.get("selector") == {"EventID": "4768"}
                            for row in report["unresolved_selected"]))
        policy = deepcopy(self.policy)
        policy["source_rules"].append({**policy["source_rules"][0], "id": "ambiguous-test"})
        validate_policy(policy, self.knowledge, self.lock["release"], AS_OF)
        report = self.run_app(app, policy)
        self.assertFalse(report["assessments"])
        self.assertTrue(any("Ambiguous" in row["reason"] for row in report["unresolved_selected"]))

    def test_invalid_cache_and_yaml_fail_closed(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "sample"
            original = b"pinned test"
            entry = {"path": "sample", "bytes": len(original), "sha256": digest(original)}
            path.write_bytes(original)
            self.assertEqual(original, checked_bytes(path, entry))
            path.write_bytes(b"altered")
            with self.assertRaises(InputError):
                checked_bytes(path, entry)
            for invalid in ("key: value\nkey: other\n", "key: &a value\nother: *a\n"):
                path.write_text(invalid)
                with self.assertRaises(InputError):
                    read_yaml(path)


if __name__ == "__main__":
    unittest.main()
