"""Read-only byte/provenance check for explicitly selected local source files."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import urllib.parse

MAX_FILE = 1_000_000
MAX_TOTAL = 3_000_000


def regular_within(root, relative):
    if not isinstance(relative, str) or not relative or "\\" in relative or ":" in relative:
        raise ValueError("Invalid relative source path")
    pure = PurePosixPath(relative)
    if pure.is_absolute() or ".." in pure.parts or pure.as_posix() != relative:
        raise ValueError("Unsafe or ambiguous relative source path")
    base = Path(root).resolve(strict=True)
    candidate = base
    for piece in pure.parts:
        candidate = candidate / piece
        info = candidate.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("Link or reparse source path is not allowed")
    if not candidate.is_file() or not candidate.resolve(strict=True).is_relative_to(base):
        raise ValueError("Source is not a regular contained file")
    return candidate


def inspect_manifest(manifest, root):
    if not isinstance(manifest, dict):
        raise ValueError("Manifest must be an object")
    repo, commit = manifest.get("repo"), manifest.get("commit")
    if not isinstance(repo, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise ValueError("Invalid repository identity")
    if not isinstance(commit, str) or not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("Source must use an immutable commit")
    rows = manifest.get("files")
    if not isinstance(rows, list) or not rows or len(rows) > 1000:
        raise ValueError("No source files")
    if len(rows) != manifest.get("fileCount"):
        raise ValueError("File count differs")
    checks, licenses, names, total = [], [], set(), 0
    for row in rows:
        source_name = row["path"]
        if source_name in names:
            raise ValueError("Duplicate source path")
        names.add(source_name)
        pure = PurePosixPath(source_name)
        if pure.is_absolute() or ".." in pure.parts or "\\" in source_name or ":" in source_name or pure.as_posix() != source_name:
            raise ValueError("Invalid upstream source path")
        expected_url = f"https://raw.githubusercontent.com/{repo}/{commit}/{urllib.parse.quote(source_name, safe='/')}"
        if row.get("url") != expected_url:
            raise ValueError("URL is not bound to repo/commit/path")
        size = row.get("bytes")
        if type(size) is not int or size < 0 or size > MAX_FILE:
            raise ValueError("Invalid size or per-file byte budget")
        total += size
        if total > MAX_TOTAL:
            raise ValueError("Aggregate byte budget exceeded")
        path = regular_within(root, row["localPath"])
        # One open handle; stat/read must refer to the same file contents.
        with path.open("rb") as stream:
            data = stream.read(size + 1)
        sha256 = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        passed = len(data) == size and sha256 == row.get("sha256") and blob == row.get("gitBlobSha")
        checks.append({"path": row["localPath"], "bytes": len(data), "passed": passed})
        if pure.name.upper().startswith(("LICENSE", "COPYING", "NOTICE")):
            licenses.append(row["localPath"])
    if total != manifest.get("totalBytes"):
        raise ValueError("Total bytes differ")
    return {"repo": repo, "commit": commit, "passed": all(row["passed"] for row in checks),
            "fileCount": len(checks), "totalBytes": total, "checks": checks,
            "licenseEvidencePaths": licenses,
            "licenseDecision": "review-per-path" if licenses else "NOASSERTION",
            "runtimeAcceptance": "not-tested-by-this-checker"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    if args.manifest.stat().st_size > 2_000_000:
        parser.error("Manifest exceeds input budget")
    try:
        result = inspect_manifest(json.loads(args.manifest.read_text(encoding="utf-8")), args.root)
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(json.dumps({"passed": False, "error": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
