import copy
import unittest

from inspect_plan import PlanError, inspect_plan


def checkpoint():
    return {"schema_version": 1, "goal": "Export and verify synthetic orders", "tasks": [
        {"id": "input", "title": "Check input", "status": "done", "receipt": "qa/input-check.json"},
        {"id": "export", "title": "Produce CSV", "status": "in_progress", "depends_on": ["input"]},
        {"id": "verify", "title": "Check exact content", "status": "pending", "depends_on": ["export"]},
        {"id": "deliver", "title": "Deliver verified CSV", "status": "pending", "depends_on": ["verify"]},
    ]}


class PlanTests(unittest.TestCase):
    def test_resume_continues_export_and_waits_verification(self):
        result = inspect_plan(checkpoint())
        self.assertEqual([row["id"] for row in result["actionable"]], ["export"])
        self.assertEqual(result["actionable"][0]["action"], "continue")
        self.assertEqual([row["id"] for row in result["waiting"]], ["verify", "deliver"])

    def test_finished_export_unlocks_verification(self):
        plan = checkpoint()
        plan["tasks"][1].update(status="done", receipt="qa/export-receipt.json")
        self.assertEqual([row["id"] for row in inspect_plan(plan)["actionable"]], ["verify"])

    def test_finished_without_dependency_rejected(self):
        plan = checkpoint()
        plan["tasks"][3].update(status="done", receipt="qa/pretend-complete.json")
        with self.assertRaises(PlanError):
            inspect_plan(plan)

    def test_in_progress_before_dependency_rejected(self):
        plan = checkpoint()
        plan["tasks"][2]["status"] = "in_progress"
        with self.assertRaises(PlanError):
            inspect_plan(plan)

    def test_explicit_block_reason_is_preserved(self):
        plan = checkpoint()
        plan["tasks"][1].update(status="blocked", reason="Synthetic input schema awaiting decision")
        result = inspect_plan(plan)
        self.assertEqual(result["actionable"], [])
        self.assertEqual(result["waiting"][0]["reason"], plan["tasks"][1]["reason"])

    def test_cycle_rejected(self):
        plan = checkpoint()
        plan["tasks"][0]["depends_on"] = ["deliver"]
        with self.assertRaisesRegex(PlanError, "cycle"):
            inspect_plan(plan)

    def test_missing_and_self_dependencies_rejected(self):
        for dependency in ("not-a-task", "export"):
            with self.subTest(dependency=dependency):
                plan = checkpoint()
                plan["tasks"][1]["depends_on"] = [dependency]
                with self.assertRaises(PlanError):
                    inspect_plan(plan)

    def test_duplicate_ids_rejected(self):
        plan = checkpoint()
        plan["tasks"][1]["id"] = "input"
        with self.assertRaisesRegex(PlanError, "duplicate task"):
            inspect_plan(plan)

    def test_done_without_receipt_rejected(self):
        plan = checkpoint()
        del plan["tasks"][0]["receipt"]
        with self.assertRaises(PlanError):
            inspect_plan(plan)

    def test_bad_version_status_and_block_reason_rejected(self):
        plans = [checkpoint() for _ in range(3)]
        plans[0]["schema_version"] = True
        plans[1]["tasks"][1]["status"] = "success-ish"
        plans[2]["tasks"][1]["status"] = "blocked"
        for plan in plans:
            with self.subTest(plan=plan), self.assertRaises(PlanError):
                inspect_plan(plan)

    def test_inspection_does_not_mutate_state_or_verify_receipt(self):
        plan = checkpoint()
        before = copy.deepcopy(plan)
        result = inspect_plan(plan)
        self.assertEqual(plan, before)
        self.assertFalse(result["receipt_content_verified"])

    def test_complete_is_only_recorded_completion(self):
        plan = checkpoint()
        for row in plan["tasks"]:
            row.update(status="done", receipt="qa/synthetic-placeholder.json")
        result = inspect_plan(plan)
        self.assertTrue(result["all_recorded_done"])
        self.assertEqual(result["actionable"], [])
        self.assertFalse(result["receipt_content_verified"])


if __name__ == "__main__":
    unittest.main()
