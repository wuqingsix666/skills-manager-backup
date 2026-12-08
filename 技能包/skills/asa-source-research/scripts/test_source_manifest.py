import copy
import hashlib
from pathlib import Path
import tempfile
import unittest

from check_source_manifest import inspect_manifest


class SourceEvidenceTests(unittest.TestCase):
    def setUp(self):
        # Only self-created temporary fixtures; never public code or real project data.
        base = Path(__file__).resolve().parents[3] / "research/general-skills-20261013/lab"
        base.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="source-", dir=base)
        self.root = Path(self.temp.name)
        (self.root / "upstream").mkdir()
        self.data = b"Original synthetic source\n"
        (self.root / "upstream/example.md").write_bytes(self.data)
        self.record = {"repo": "example/research", "commit": "a" * 40, "fileCount": 1,
                       "totalBytes": len(self.data), "files": [self.row("example.md", self.data)]}

    def tearDown(self):
        self.temp.cleanup()

    def row(self, name, data):
        return {"path": name, "localPath": "upstream/" + name,
                "url": "https://raw.githubusercontent.com/example/research/" + "a" * 40 + "/" + name,
                "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                "gitBlobSha": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

    def test_valid_bytes_do_not_imply_runtime_acceptance(self):
        result = inspect_manifest(self.record, self.root)
        self.assertTrue(result["passed"])
        self.assertEqual(result["runtimeAcceptance"], "not-tested-by-this-checker")

    def test_no_license_does_not_assume_permission(self):
        self.assertEqual(inspect_manifest(self.record, self.root)["licenseDecision"], "NOASSERTION")

    def test_license_evidence_does_not_clear_whole_repository(self):
        data = b"Synthetic license record"
        (self.root / "upstream/LICENSE").write_bytes(data)
        self.record["files"].append(self.row("LICENSE", data))
        self.record["fileCount"] += 1
        self.record["totalBytes"] += len(data)
        result = inspect_manifest(self.record, self.root)
        self.assertEqual(result["licenseDecision"], "review-per-path")
        self.assertEqual(result["licenseEvidencePaths"], ["upstream/LICENSE"])

    def test_changed_file_is_rejected(self):
        (self.root / "upstream/example.md").write_bytes(b"Modified synthetic source\n")
        self.assertFalse(inspect_manifest(self.record, self.root)["passed"])

    def test_rehashed_tamper_still_disagrees_with_git_blob(self):
        data = b"Altered content"
        (self.root / "upstream/example.md").write_bytes(data)
        self.record["files"][0].update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        self.record["totalBytes"] = len(data)
        self.assertFalse(inspect_manifest(self.record, self.root)["passed"])

    def test_branch_reference_is_rejected(self):
        self.record["commit"] = "main"
        with self.assertRaises(ValueError):
            inspect_manifest(self.record, self.root)

    def test_commit_url_mismatch_is_rejected(self):
        self.record["files"][0]["url"] = self.record["files"][0]["url"].replace("a" * 40, "b" * 40)
        with self.assertRaises(ValueError):
            inspect_manifest(self.record, self.root)

    def test_traversal_is_rejected_before_read(self):
        self.record["files"][0]["localPath"] = "../private-file"
        with self.assertRaises(ValueError):
            inspect_manifest(self.record, self.root)

    def test_absolute_path_is_rejected(self):
        self.record["files"][0]["localPath"] = "C:/private-file"
        with self.assertRaises(ValueError):
            inspect_manifest(self.record, self.root)

    def test_duplicate_members_are_rejected(self):
        self.record["files"].append(copy.deepcopy(self.record["files"][0]))
        self.record["fileCount"] = 2
        self.record["totalBytes"] *= 2
        with self.assertRaises(ValueError):
            inspect_manifest(self.record, self.root)

    def test_size_budget_is_checked_before_source_read(self):
        self.record["files"][0]["bytes"] = 1_000_001
        with self.assertRaises(ValueError):
            inspect_manifest(self.record, self.root)

    def test_count_or_total_mismatch_is_rejected(self):
        for key in ("fileCount", "totalBytes"):
            record = copy.deepcopy(self.record)
            record[key] += 1
            with self.assertRaises(ValueError):
                inspect_manifest(record, self.root)


if __name__ == "__main__":
    unittest.main(verbosity=2)
