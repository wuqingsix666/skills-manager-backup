import copy
import unittest
from memory_lab import checked, confirm, fixture, retrieve


class MemoryBehavior(unittest.TestCase):
    def setUp(self):
        self.records = fixture()
        self.now = "2026-10-13T00:00:00Z"
    def test_pending_observation_does_not_replace_confirmed_value(self):
        result = retrieve(self.records, self.now)
        self.assertEqual([r["value"] for r in result["active"]], ["batch-a"])
        self.assertEqual(len(result["pending"]), 1)
    def test_confirmation_supersedes_old_and_retains_provenance(self):
        updated = confirm(self.records, "new-1", "human-fixture-2", self.now)
        self.assertEqual(updated[0]["status"], "superseded")
        self.assertEqual(updated[0]["confirmation"]["ref"], "synthetic-user-confirm-1")
        self.assertEqual(updated[0]["supersededBy"], "new-1")
        self.assertEqual([r["value"] for r in retrieve(updated, self.now)["active"]], ["batch-b"])
    def test_same_confirmation_is_idempotent(self):
        once = confirm(self.records, "new-1", "human-fixture-2", self.now)
        self.assertEqual(confirm(once, "new-1", "human-fixture-2", self.now), once)
    def test_confirmation_does_not_modify_original_input(self):
        before = copy.deepcopy(self.records)
        confirm(self.records, "new-1", "human-fixture-2", self.now)
        self.assertEqual(self.records, before)
    def test_expired_fact_not_retrieved(self):
        self.records[0]["validUntil"] = self.now
        self.assertEqual(retrieve(self.records, self.now)["active"], [])
    def test_future_fact_not_retrieved(self):
        self.records[0]["validFrom"] = "2026-11-01T00:00:00Z"
        self.assertEqual(retrieve(self.records, self.now)["active"], [])
    def test_future_confirmation_not_retrieved_early(self):
        self.records[0]["confirmation"]["at"] = "2026-10-14T00:00:00Z"
        self.assertEqual(retrieve(self.records, self.now)["active"], [])
    def test_conflicting_confirmed_values_require_resolution(self):
        self.records[1]["status"] = "accepted"
        self.records[1]["confirmation"] = {"ref": "other-user-fixture", "at": self.now}
        result = retrieve(self.records, self.now)
        self.assertEqual(result["active"], [])
        self.assertEqual(result["conflicts"][0]["candidateIds"], ["old-1", "new-1"])
    def test_unconfirmed_accepted_claim_is_rejected(self):
        self.records[1]["status"] = "accepted"
        with self.assertRaisesRegex(ValueError, "explicit confirmation"): checked(self.records)
    def test_expired_candidate_cannot_be_confirmed(self):
        self.records[1]["validUntil"] = self.now
        with self.assertRaisesRegex(ValueError, "not currently valid"): confirm(self.records, "new-1", "ref", self.now)
    def test_confirmation_before_observation_rejected(self):
        self.records[1]["source"]["observedAt"] = "2026-10-14T00:00:00Z"
        with self.assertRaisesRegex(ValueError, "predates observation"): confirm(self.records, "new-1", "ref", self.now)
    def test_unknown_candidate_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown candidate"): confirm(self.records, "absent", "ref", self.now)
    def test_timezone_and_validity_enforced(self):
        for value in ("2026-10-13T00:00:00", "not-a-time"):
            with self.subTest(value=value), self.assertRaises(ValueError): retrieve(self.records, value)
        self.records[0]["validUntil"] = self.records[0]["validFrom"]
        with self.assertRaisesRegex(ValueError, "validity interval"): checked(self.records)
    def test_duplicate_ids_cannot_silently_overwrite(self):
        self.records[1]["id"] = "old-1"
        with self.assertRaisesRegex(ValueError, "duplicate id"): checked(self.records)
    def test_topic_filter_does_not_import_unrelated_facts(self):
        self.assertEqual(retrieve(self.records, self.now, topic="unrelated")["active"], [])


if __name__ == "__main__": unittest.main()
