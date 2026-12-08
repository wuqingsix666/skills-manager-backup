"""Bounded offline reader for the manifest-pinned AIMY public source snapshot."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys

LIBRARY = Path(__file__).resolve().parents[3]
RESEARCH = LIBRARY / "research/aimy-20261015"
MANIFEST = RESEARCH / "source-manifest.json"
UPSTREAM = RESEARCH / "upstream"
TEXT_SUFFIXES = {".md", ".txt", ".rst", ".json", ".yaml", ".yml", ".toml", ".py", ".html", ".css", ".js", ".sh", ".cfg", ".ini"}


def load() -> tuple[dict, dict[str, dict]]:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("repo") != "Prohao42/aimy-skill" or manifest.get("commit") != "e2e2806d5fb5fb20c091dafedc25d47efc2d4c11":
        raise ValueError("unexpected source identity")
    entries = {}
    seen_paths = set()
    blocked = manifest.get("blockedFiles", [])
    if not isinstance(blocked, list):
        raise ValueError("blockedFiles must be a list")
    for is_blocked, records in ((False, manifest["files"]), (True, blocked)):
        for entry in records:
            path = entry["path"]
            parsed = PurePosixPath(path)
            if parsed.is_absolute() or ".." in parsed.parts or "\\" in path or ":" in path or parsed.as_posix() != path:
                raise ValueError("invalid manifest path")
            if path in seen_paths:
                raise ValueError("duplicate manifest path")
            seen_paths.add(path)
            if is_blocked:
                if not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
                    raise ValueError("blocked source needs an explicit reason")
            else:
                entries[path] = entry
    return manifest, entries


def coverage(manifest: dict) -> dict:
    blocked = manifest.get("blockedFiles", [])
    available_skills = sum(entry["role"] == "skill" for entry in manifest["files"])
    blocked_skills = sum(entry["role"] == "skill" for entry in blocked)
    return {
        "completeSource": not blocked,
        "availableFileCount": len(manifest["files"]),
        "blockedFileCount": len(blocked),
        "sourceFileCount": len(manifest["files"]) + len(blocked),
        "availableSkillFileCount": available_skills,
        "blockedSkillFileCount": blocked_skills,
        "sourceSkillFileCount": available_skills + blocked_skills,
        "blockedFiles": [{"path": entry["path"], "reason": entry["reason"]} for entry in blocked],
    }


def read_verified(path: str, entries: dict[str, dict]) -> bytes:
    if path not in entries:
        raise ValueError("path is not in the pinned manifest")
    target = UPSTREAM.joinpath(*PurePosixPath(path).parts)
    resolved = target.resolve(strict=True)
    if not resolved.is_relative_to(UPSTREAM.resolve()) or any(parent.is_symlink() for parent in (target, *target.parents) if parent != UPSTREAM.parent and parent.is_relative_to(UPSTREAM)):
        raise ValueError("source path escapes the upstream directory")
    data = resolved.read_bytes()
    entry = entries[path]
    blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if len(data) != entry["bytes"] or hashlib.sha256(data).hexdigest() != entry["sha256"] or blob != entry["gitBlobSha"]:
        raise ValueError(f"source digest mismatch: {path}")
    return data


def is_text(path: str) -> bool:
    parsed = PurePosixPath(path)
    return parsed.suffix.lower() in TEXT_SUFFIXES or parsed.name.upper() in {"LICENSE", "NOTICE", "COPYING"}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list")
    listing.add_argument("--kind", choices=("all", "skill", "knowledge-document", "license"), default="all")
    reading = commands.add_parser("read")
    reading.add_argument("path")
    reading.add_argument("--start", type=int, default=1)
    reading.add_argument("--lines", type=int, default=80)
    searching = commands.add_parser("search")
    searching.add_argument("text")
    searching.add_argument("--limit", type=int, default=20)
    commands.add_parser("verify")
    args = parser.parse_args(argv)
    manifest, entries = load()
    source_coverage = coverage(manifest)
    if args.command == "read" and args.path in {entry["path"] for entry in manifest.get("blockedFiles", [])}:
        raise ValueError("source file is blocked by operating-system protection and is unavailable; no read attempted: " + args.path)
    if args.command == "list":
        selected = [entry for entry in entries.values() if args.kind == "all" or entry["role"] == args.kind]
        print(json.dumps({"commit": manifest["commit"], "count": len(selected), "files": [{"path": e["path"], "bytes": e["bytes"], "role": e["role"]} for e in selected], **source_coverage}, ensure_ascii=False))
    elif args.command == "read":
        if args.start < 1 or not 1 <= args.lines <= 200:
            raise ValueError("start must be positive and lines must be 1..200")
        if not is_text(args.path):
            raise ValueError("file is not a supported text source")
        lines = read_verified(args.path, entries).decode("utf-8-sig").splitlines()
        stop = min(len(lines), args.start - 1 + args.lines)
        print(json.dumps({"path": args.path, "start": args.start, "end": stop, "totalLines": len(lines), "content": "\n".join(lines[args.start - 1:stop])}, ensure_ascii=False))
    elif args.command == "search":
        if not args.text or len(args.text) > 200 or not 1 <= args.limit <= 100:
            raise ValueError("query must be 1..200 characters and limit 1..100")
        matches = []
        for path in sorted(entries):
            if not is_text(path):
                continue
            for line_number, line in enumerate(read_verified(path, entries).decode("utf-8-sig").splitlines(), 1):
                if args.text.casefold() in line.casefold():
                    matches.append({"path": path, "line": line_number, "text": line[:500]})
                    if len(matches) == args.limit:
                        break
            if len(matches) == args.limit:
                break
        print(json.dumps({"query": args.text, "limitReached": len(matches) == args.limit, "matches": matches, **source_coverage}, ensure_ascii=False))
    else:
        for path in entries:
            read_verified(path, entries)
        actual = {path.relative_to(UPSTREAM).as_posix() for path in UPSTREAM.rglob("*") if path.is_file()}
        if actual != set(entries):
            raise ValueError("upstream tree has missing or unexpected files")
        if manifest["fileCount"] != len(entries) or manifest["totalBytes"] != sum(entry["bytes"] for entry in entries.values()):
            raise ValueError("manifest aggregate mismatch")
        print(json.dumps({"passed": True, "verificationScope": "available-manifest-files-only", "availableFilesVerified": True, "repo": manifest["repo"], "commit": manifest["commit"], "fileCount": len(entries), "totalBytes": manifest["totalBytes"], "skillFileCount": sum(entry["role"] == "skill" for entry in entries.values()), "upstreamCodeExecuted": False, **source_coverage}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        raise SystemExit(main())
    except (OSError, ValueError, UnicodeError, KeyError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)
