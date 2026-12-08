"""Behavioral checks for local knowledge integrity and bounded reading."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import read_knowledge as reader


class KnowledgeReaderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="rea-reader-", dir=reader.ROOT / "qa")
        self.root = Path(self.temp.name)
        self.research = self.root / reader.RESEARCH_RELATIVE
        self.research.mkdir(parents=True)
        data = "第一行\nsecond line\nthird line\n".encode("utf-8")
        self.target = self.research / "upstream/docs/fixture.md"
        self.target.parent.mkdir(parents=True)
        self.target.write_bytes(data)
        self.row = {"path": "docs/fixture.md", "localPath": self.target.relative_to(self.root).as_posix(),
                    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                    "gitBlobSha": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}
        (self.research / "source-manifest.json").write_text(json.dumps({"files": [self.row]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_unicode_and_line_window(self):
        result = reader.read_member("docs/fixture.md", start_line=2, max_lines=1, root=self.root)
        self.assertEqual(result["lines"], [{"line": 2, "text": "second line"}])
        self.assertTrue(result["truncated"])

    def test_same_size_tamper_rejected(self):
        data = self.target.read_bytes()
        self.target.write_bytes(data.replace(b"second", b"SECOND"))
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            reader.read_member("docs/fixture.md", root=self.root)

    def test_unknown_or_traversal_member_rejected(self):
        for path in ("../../secrets.txt", "docs/absent.md"):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "not in the pinned"):
                reader.read_member(path, root=self.root)

    def test_manifest_cannot_escape_research(self):
        row = dict(self.row, localPath="outside.txt")
        (self.root / "outside.txt").write_bytes(self.target.read_bytes())
        with self.assertRaisesRegex(ValueError, "escapes"):
            reader.verified_bytes(row, self.root)

    def test_line_bounds_rejected(self):
        for start, limit in ((0, 1), (1, 0), (1, 501)):
            with self.subTest(start=start, limit=limit), self.assertRaises(ValueError):
                reader.read_member("docs/fixture.md", start_line=start, max_lines=limit, root=self.root)

    def test_relocated_root_keeps_source_identity(self):
        result = reader.read_member("docs/fixture.md", root=self.root)
        self.assertEqual(result["totalLines"], 3)
        self.assertEqual(result["lines"][0]["text"], "第一行")


if __name__ == "__main__":
    unittest.main()
