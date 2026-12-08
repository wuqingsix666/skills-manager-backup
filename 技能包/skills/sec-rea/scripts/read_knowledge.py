"""Read only pinned REA knowledge members, verifying source bytes before use."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RESEARCH_RELATIVE = Path("research/rea-20261015")


def records(root=ROOT, source="release"):
    research = root / RESEARCH_RELATIVE
    name = "source-manifest.json" if source == "release" else "npm-source-manifest.json"
    if source not in {"release", "npm"}:
        raise ValueError("Unknown knowledge source")
    manifest = json.loads((research / name).read_text(encoding="utf-8"))
    return manifest["files"]


def verified_bytes(record, root=ROOT):
    research = (root / RESEARCH_RELATIVE).resolve()
    target = (root / record["localPath"]).resolve()
    if not target.is_relative_to(research):
        raise ValueError("Knowledge path escapes the pinned research directory")
    data = target.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if len(data) != record["bytes"] or hashlib.sha256(data).hexdigest() != record["sha256"] or blob != record["gitBlobSha"]:
        raise ValueError("Pinned knowledge digest mismatch: " + record["path"])
    return data


def read_member(path, source="release", start_line=1, max_lines=120, root=ROOT):
    if start_line < 1 or not 1 <= max_lines <= 500:
        raise ValueError("Line window must start at 1 or above and contain 1..500 lines")
    by_path = {row["path"]: row for row in records(root, source)}
    if path not in by_path:
        raise ValueError("Requested path is not in the pinned source manifest")
    text = verified_bytes(by_path[path], root).decode("utf-8")
    lines = text.splitlines()
    return {"source": source, "path": path, "totalLines": len(lines), "startLine": start_line,
            "lines": [{"line": i + 1, "text": lines[i]} for i in range(start_line - 1, min(len(lines), start_line - 1 + max_lines))],
            "truncated": start_line - 1 + max_lines < len(lines)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=("release", "npm"), default="release")
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--list", action="store_true")
    operation.add_argument("--read")
    operation.add_argument("--search")
    operation.add_argument("--verify", action="store_true")
    parser.add_argument("--start-line", type=int, default=1)
    parser.add_argument("--max-lines", type=int, default=120)
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be 1..100")
    rows = records(source=args.source)
    try:
        if args.read is not None:
            result = read_member(args.read, args.source, args.start_line, args.max_lines)
        elif args.list:
            result = {"source": args.source, "fileCount": len(rows), "files": [{"path": r["path"], "bytes": r["bytes"]} for r in rows]}
        elif args.verify:
            for row in rows:
                verified_bytes(row)
            result = {"source": args.source, "verified": len(rows), "totalBytes": sum(r["bytes"] for r in rows), "passed": True}
        else:
            if not args.search or len(args.search) > 200:
                raise ValueError("Search requires 1..200 characters")
            hits = []
            complete = True
            for row in rows:
                text = verified_bytes(row).decode("utf-8")
                for line_number, line in enumerate(text.splitlines(), 1):
                    if args.search.casefold() in line.casefold():
                        if len(hits) == args.limit:
                            complete = False
                            break
                        hits.append({"path": row["path"], "line": line_number, "text": line[:800]})
                if not complete:
                    break
            result = {"source": args.source, "query": args.search, "hits": hits, "resultLimitReached": not complete,
                      "scope": "Selected pinned knowledge text; not a runtime or target search"}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError, UnicodeError, KeyError) as exc:
        parser.exit(2, str(exc) + "\n")


if __name__ == "__main__":
    main()
