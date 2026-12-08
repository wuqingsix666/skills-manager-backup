"""Behavioral tests for the original static teaching contract, not REA tests."""
import copy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import offline_evidence_lab as lab


class OfflineEvidenceBehaviorTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(__file__).resolve().parents[3] / "research/rea-20261013/lab"
        self.base.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="tests-", dir=self.base)
        self.root = Path(self.temp.name) / "source"
        lab.create_fixture(self.root)
        self.observed = lab.observe_text(self.root, "main.js", '"/local-ok"')

    def tearDown(self):
        # Verify the computed recursive cleanup target remains in the declared
        # E-drive lab before TemporaryDirectory removes this test's own files.
        Path(self.temp.name).resolve().relative_to(self.base.resolve())
        self.temp.cleanup()

    def reseal(self, record):
        record["lab_id"] = lab._record_id(record)
        return record

    def test_observation_points_to_actual_source_and_not_a_runtime_result(self):
        lab.validate_record(self.root, self.observed)
        self.assertEqual(self.observed["locations"][0]["line"], 2)
        self.assertEqual(self.observed["locations"][0]["quote"], 'const route = "/local-ok";')
        self.assertTrue(lab.assess_requirement(self.root, [self.observed], "static-text", '"/local-ok"')["accepted"])
        self.assertFalse(lab.assess_requirement(self.root, [self.observed], "runtime-response")["accepted"])

    def test_changed_semantic_payload_keeps_no_valid_old_identity(self):
        changed = copy.deepcopy(self.observed)
        changed["finding"]["needle"] = '"/invented"'
        with self.assertRaisesRegex(lab.EvidenceError, "semantic ID"):
            lab.validate_record(self.root, changed)

    def test_rehashed_false_quote_is_still_rejected_against_bytes(self):
        changed = copy.deepcopy(self.observed)
        changed["locations"][0]["quote"] = 'const route = "/invented";'
        with self.assertRaisesRegex(lab.EvidenceError, "Citation"):
            lab.validate_record(self.root, self.reseal(changed))

    def test_old_summary_is_rejected_after_artifact_changes(self):
        path = self.root / "main.js"
        path.write_bytes(path.read_bytes() + b"// unrelated new bytes\n")
        with self.assertRaisesRegex(lab.EvidenceError, "stale"):
            lab.validate_record(self.root, self.observed)

    def test_identical_copy_has_same_identity_across_physical_roots(self):
        other = Path(self.temp.name) / "renamed-root"
        lab.create_fixture(other)
        copied = lab.observe_text(other, "main.js", '"/local-ok"')
        self.assertEqual(copied["lab_id"], self.observed["lab_id"])
        self.assertFalse(lab.compare_observations(self.root, self.observed, other, copied)["bytes_changed"])

    def test_true_static_delta_preserves_runtime_unknown(self):
        other = Path(self.temp.name) / "after"
        lab.create_fixture(other, changed=True)
        changed = lab.observe_text(other, "main.js", '"/local-v2"')
        report = lab.compare_observations(self.root, self.observed, other, changed)
        lab.validate_comparison(report, self.root, self.observed, other, changed)
        self.assertTrue(report["bytes_changed"])
        self.assertTrue(report["selected_literal_changed"])
        self.assertEqual(report["runtime_behavior"], "unknown")

    def test_byte_change_does_not_imply_selected_literal_change(self):
        other = Path(self.temp.name) / "comment-change"
        lab.create_fixture(other, comment_only=True)
        changed = lab.observe_text(other, "main.js", '"/local-ok"')
        report = lab.compare_observations(self.root, self.observed, other, changed)
        self.assertTrue(report["bytes_changed"])
        self.assertFalse(report["selected_literal_changed"])

    def test_invented_delta_is_rejected_even_for_valid_input_records(self):
        report = lab.compare_observations(self.root, self.observed, self.root, self.observed)
        report["bytes_changed"] = True
        with self.assertRaisesRegex(lab.EvidenceError, "summary"):
            lab.validate_comparison(report, self.root, self.observed, self.root, self.observed)

    def test_query_change_on_identical_bytes_is_not_a_source_delta(self):
        other_query = lab.observe_text(self.root, "main.js", "export")
        with self.assertRaisesRegex(lab.EvidenceError, "Different queries"):
            lab.compare_observations(self.root, self.observed, self.root, other_query)

    def test_strict_citation_types_do_not_accept_boolean_as_line_number(self):
        changed = copy.deepcopy(self.observed)
        changed["locations"][0]["line"] = True
        with self.assertRaisesRegex(lab.EvidenceError, "integer line"):
            lab.validate_record(self.root, self.reseal(changed))

    def test_inference_retains_exact_support_and_remains_insufficient_for_runtime(self):
        inferred = lab.infer(self.root, "main.js", "This literal may name a route.", [self.observed])
        result = lab.assess_requirement(self.root, [self.observed, inferred], "runtime-response")
        self.assertEqual(inferred["support_ids"], [self.observed["lab_id"]])
        self.assertEqual(result["verdict"], "unknown")

    def test_missing_support_does_not_become_a_successful_inference(self):
        inferred = lab.infer(self.root, "main.js", "This literal may name a route.", [self.observed])
        with self.assertRaisesRegex(lab.EvidenceError, "not retained"):
            lab.validate_record(self.root, inferred, {})

    def test_mutated_support_cannot_hide_behind_its_old_map_key(self):
        inferred = lab.infer(self.root, "main.js", "This literal may name a route.", [self.observed])
        corrupted = copy.deepcopy(self.observed)
        corrupted["authority"] = "historical-reference"
        with self.assertRaisesRegex(lab.EvidenceError, "semantic ID"):
            lab.validate_record(self.root, inferred, {self.observed["lab_id"]: corrupted})

    def test_unknown_has_an_actionable_resolution_criterion_without_closure(self):
        record = lab.unknown(self.root, "main.js", "Does this return 200?", "No runtime observation.",
                             "Observe a response in a separately authorized local environment.")
        lab.validate_record(self.root, record)
        self.assertEqual(lab.assess_requirement(self.root, [record], "runtime-response")["verdict"], "unknown")
        record["finding"]["resolution_needed"] = ""
        with self.assertRaisesRegex(lab.EvidenceError, "explicit"):
            lab.validate_record(self.root, self.reseal(record))

    def test_reference_prose_is_not_runtime_acceptance_or_fixture_fact(self):
        reference = lab.observe_text(self.root, "reference.md", "HTTP 200", reference=True)
        self.assertFalse(lab.assess_requirement(self.root, [reference], "runtime-response")["accepted"])
        self.assertFalse(lab.assess_requirement(self.root, [reference], "static-text", "HTTP 200")["accepted"])

    def test_missing_literal_is_not_proof_of_runtime_absence(self):
        with self.assertRaisesRegex(lab.EvidenceError, "runtime absence"):
            lab.observe_text(self.root, "main.js", "fetch(")
        self.assertEqual(lab.assess_requirement(self.root, [], "static-text", "fetch(")["verdict"], "unknown")

    def test_fixture_cannot_escape_and_existing_fixture_is_not_overwritten(self):
        with self.assertRaises(lab.EvidenceError):
            lab.observe_text(self.root, "../source/main.js", "/local-ok")
        with self.assertRaises(FileExistsError):
            lab.create_fixture(self.root, changed=True)
        lab.validate_record(self.root, self.observed)

    def test_static_inspection_never_calls_network_or_process_apis(self):
        with patch("socket.socket", side_effect=AssertionError("network attempted")), \
             patch("subprocess.Popen", side_effect=AssertionError("process attempted")), \
             patch("os.system", side_effect=AssertionError("command attempted")):
            record = lab.observe_text(self.root, "main.js", "never execute")
            lab.validate_record(self.root, record)
            self.assertFalse(lab.assess_requirement(self.root, [record], "runtime-response")["accepted"])


if __name__ == "__main__":
    unittest.main()
