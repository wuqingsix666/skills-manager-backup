from pathlib import Path
import tempfile
import unittest
from checkpoint_lab import build_checkpoint, evidence_file, render, resume


class CheckpointBehavior(unittest.TestCase):
    def setUp(self):
        parent = Path(__file__).resolve().parents[3] / "research/general-20261013/checkpoint-lab"
        parent.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="test-", dir=parent)
        self.root = Path(self.temp.name)
        (self.root / "evidence.txt").write_text("checked result", encoding="utf-8")
        self.state = {"objective": "Finish sample", "authorizationScope": "Local only", "constraints": ["Never deploy", "Retain uncertainty"],
                      "completed": ["Read fixture"], "unresolved": ["Integration unknown"], "nextSteps": ["Check next fixture"], "evidence": ["evidence.txt"]}
    def tearDown(self): self.temp.cleanup()
    def test_resume_retains_goal_and_constraints(self):
        restored = resume(self.root, build_checkpoint(self.root, self.state))
        self.assertEqual(restored["objective"], self.state["objective"])
        self.assertEqual(restored["constraints"], self.state["constraints"])
    def test_unknowns_and_next_steps_survive(self):
        restored = resume(self.root, build_checkpoint(self.root, self.state))
        self.assertEqual(restored["unresolved"], ["Integration unknown"])
        self.assertEqual(restored["nextSteps"], ["Check next fixture"])
    def test_stale_evidence_stops_resume(self):
        checkpoint = build_checkpoint(self.root, self.state)
        (self.root / "evidence.txt").write_text("changed result", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "stale evidence"): resume(self.root, checkpoint)
    def test_missing_evidence_stops_resume(self):
        checkpoint = build_checkpoint(self.root, self.state)
        (self.root / "evidence.txt").unlink()
        with self.assertRaises(FileNotFoundError): resume(self.root, checkpoint)
    def test_constraint_tampering_stops_resume(self):
        checkpoint = build_checkpoint(self.root, self.state)
        checkpoint["payload"]["constraints"].clear()
        with self.assertRaisesRegex(ValueError, "digest mismatch"): resume(self.root, checkpoint)
    def test_budget_overflow_does_not_discard_state(self):
        checkpoint = build_checkpoint(self.root, self.state, char_budget=10)
        self.assertTrue(checkpoint["payload"]["budget"]["overBudget"])
        self.assertEqual(resume(self.root, checkpoint)["constraints"], self.state["constraints"])
    def test_traversal_rejected(self):
        for path in ("../evidence.txt", "C:/temp/private.txt", "/etc/passwd", "folder\\private.txt"):
            with self.subTest(path=path), self.assertRaises(ValueError): evidence_file(self.root, path)
    def test_empty_objective_rejected(self):
        self.state["objective"] = " "
        with self.assertRaises(ValueError): build_checkpoint(self.root, self.state)
    def test_duplicate_evidence_keeps_one_digest(self):
        self.state["evidence"] *= 2
        self.assertEqual(len(build_checkpoint(self.root, self.state)["payload"]["evidence"]), 1)
    def test_restored_copy_cannot_mutate_checkpoint(self):
        checkpoint = build_checkpoint(self.root, self.state)
        restored = resume(self.root, checkpoint)
        restored["constraints"].clear()
        self.assertEqual(len(resume(self.root, checkpoint)["constraints"]), 2)
    def test_directory_evidence_rejected(self):
        (self.root / "folder").mkdir()
        self.state["evidence"] = ["folder"]
        with self.assertRaises(ValueError): build_checkpoint(self.root, self.state)
    def test_human_output_includes_evidence_and_authorization(self):
        rendered = render(build_checkpoint(self.root, self.state))
        self.assertIn("Local only", rendered)
        self.assertIn("evidence.txt", rendered)
        self.assertIn("Integration unknown", rendered)


if __name__ == "__main__": unittest.main()
