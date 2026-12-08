"""Original offline teaching contract, NOT REA's parser or canonical Evidence schema.

Only reads self-authored UTF-8 fixtures; never executes JavaScript or starts a
provider, process, network connection, listener, or MCP server. IDs detect content
changes; they are not signatures and cannot authenticate an analyst's claims.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path, PurePosixPath
import tempfile
from typing import Any

SCHEMA = "dsh-skills-lab/offline-evidence/v1"
KEYS = {"schema", "lab_id", "state", "artifact", "authority", "question",
        "finding", "locations", "support_ids", "limitations"}
STATIC_LIMIT = "Lexical UTF-8 text inspection only; target code was not executed."
FIXTURES = {
    "main.js": 'throw new Error("Synthetic fixture: never execute this file.");\n'
               'const route = "/local-ok";\nexport { route };\n',
    "package.json": '{"name":"dsh-rea-offline-fixture","private":true}\n',
    "reference.md": "A fictional manual says this application returns HTTP 200.\n",
}


class EvidenceError(ValueError):
    """A local teaching record does not match its bytes or declared support."""


def _json_bytes(value: Any) -> bytes:
    try:
        return json.dumps(value, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise EvidenceError("Only finite JSON values are supported") from exc


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _file(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or "\\" in relative or "\x00" in relative:
        raise EvidenceError("Use an artifact-relative POSIX file path")
    parts = PurePosixPath(relative)
    if parts.is_absolute() or not parts.parts or any(p in (".", "..") for p in relative.split("/")):
        raise EvidenceError("Artifact path must stay within its fixture root")
    base = root.resolve(strict=True)
    selected = base
    for part in parts.parts:
        selected /= part
        if selected.is_symlink():
            raise EvidenceError("Symlink fixture paths are not accepted")
    try:
        selected.resolve(strict=True).relative_to(base)
    except (OSError, ValueError) as exc:
        raise EvidenceError("Artifact path is unavailable or outside the fixture") from exc
    if not selected.is_file():
        raise EvidenceError("Expected a regular fixture file")
    return selected


def _artifact(root: Path, relative: str) -> tuple[dict[str, str], list[str]]:
    data = _file(root, relative).read_bytes()
    try:
        lines = data.decode("utf-8").splitlines()
    except UnicodeDecodeError as exc:
        raise EvidenceError("The teaching contract only handles UTF-8 text") from exc
    return {"path": relative, "sha256": _digest(data), "format": "utf8-text"}, lines


def _record_id(record: dict[str, Any]) -> str:
    # A physical root is deliberately absent; IDs bind artifact bytes and semantic
    # fields, while the fixture-relative path remains part of this teaching ID.
    return "lab_ev_" + _digest(_json_bytes({k: v for k, v in record.items() if k != "lab_id"}))


def _seal(state: str, artifact: dict[str, str], authority: str, question: str,
          finding: dict[str, Any], locations: list[dict[str, Any]],
          support_ids: list[str], limitations: list[str]) -> dict[str, Any]:
    record = {"schema": SCHEMA, "state": state, "artifact": artifact,
              "authority": authority, "question": question, "finding": finding,
              "locations": locations, "support_ids": support_ids,
              "limitations": limitations}
    record["lab_id"] = _record_id(record)
    return copy.deepcopy(record)


def observe_text(root: Path, relative: str, needle: str, *, reference: bool = False) -> dict[str, Any]:
    """Observe a literal substring, with complete source lines as exact citations."""
    if not isinstance(needle, str) or not needle or "\n" in needle or "\r" in needle:
        raise EvidenceError("Supply a nonempty, single-line literal")
    artifact, lines = _artifact(root, relative)
    locations = [{"line": i, "quote": line} for i, line in enumerate(lines, 1) if needle in line]
    if not locations:
        raise EvidenceError("Literal was not found; this does not establish runtime absence")
    return _seal("observation", artifact,
                 "historical-reference" if reference else "synthetic-fixture",
                 "Where is this literal present in the selected text?",
                 {"needle": needle, "matching_lines": [p["line"] for p in locations]},
                 locations, [], [STATIC_LIMIT])


def infer(root: Path, relative: str, statement: str, support: list[dict[str, Any]]) -> dict[str, Any]:
    """Record an analyst interpretation without promoting it to an observation."""
    artifact, _ = _artifact(root, relative)
    record = _seal("inference", artifact, "analyst-inference",
                   "What interpretation does the analyst propose?", {"statement": statement},
                   [], [p["lab_id"] for p in support],
                   [STATIC_LIMIT, "Supporting literals do not prove control flow or runtime behavior."])
    validate_record(root, record, {p["lab_id"]: p for p in support})
    return record


def unknown(root: Path, relative: str, question: str, reason: str, resolution_needed: str) -> dict[str, Any]:
    artifact, _ = _artifact(root, relative)
    record = _seal("unknown", artifact, "unresolved", question,
                   {"reason": reason, "resolution_needed": resolution_needed}, [], [], [STATIC_LIMIT])
    validate_record(root, record)
    return record


def validate_record(root: Path, record: dict[str, Any], registry: dict[str, dict[str, Any]] | None = None,
                    _seen: frozenset[str] = frozenset()) -> None:
    """Check identity, current artifact digest, exact citations, and retained support."""
    if not isinstance(record, dict) or set(record) != KEYS or record.get("schema") != SCHEMA:
        raise EvidenceError("Unsupported teaching envelope (not a REA Evidence import)")
    if record["lab_id"] != _record_id(record):
        raise EvidenceError("Record content changed without its semantic ID")
    if not isinstance(record["question"], str) or not record["question"].strip():
        raise EvidenceError("Question must be explicit")
    if not isinstance(record["limitations"], list) or STATIC_LIMIT not in record["limitations"]:
        raise EvidenceError("Static-only limitation must be retained")
    if any(not isinstance(x, str) or not x for x in record["limitations"]):
        raise EvidenceError("Limitations must be nonempty strings")
    artifact = record["artifact"]
    if not isinstance(artifact, dict) or set(artifact) != {"path", "sha256", "format"}:
        raise EvidenceError("Malformed teaching artifact identity")
    current, lines = _artifact(root, artifact["path"])
    if current != artifact:
        raise EvidenceError("Artifact changed: old digest or summary is stale")
    if not isinstance(record["locations"], list) or not isinstance(record["support_ids"], list):
        raise EvidenceError("Locations and support IDs must be arrays")
    for location in record["locations"]:
        if (not isinstance(location, dict) or set(location) != {"line", "quote"}
                or type(location["line"]) is not int or location["line"] < 1
                or not isinstance(location["quote"], str)):
            raise EvidenceError("Citation needs an integer line and a literal source quote")
    if any(not isinstance(x, str) for x in record["support_ids"]):
        raise EvidenceError("Support IDs must be strings")
    finding = record["finding"]
    if not isinstance(finding, dict):
        raise EvidenceError("Finding must be a JSON object")
    state, authority = record["state"], record["authority"]
    if state == "observation":
        if authority not in ("synthetic-fixture", "historical-reference") or record["support_ids"]:
            raise EvidenceError("Observation authority or support is invalid")
        if set(finding) != {"needle", "matching_lines"}:
            raise EvidenceError("Observation must carry a literal and its source lines")
        needle = finding["needle"]
        if not isinstance(needle, str) or not needle or "\n" in needle or "\r" in needle:
            raise EvidenceError("Invalid observation literal")
        if (not isinstance(finding["matching_lines"], list)
                or any(type(n) is not int for n in finding["matching_lines"])):
            raise EvidenceError("Matching source lines must be integers")
        expected = [{"line": i, "quote": line} for i, line in enumerate(lines, 1) if needle in line]
        if not expected or record["locations"] != expected or finding["matching_lines"] != [p["line"] for p in expected]:
            raise EvidenceError("Citation does not identify every matching source line")
    elif state == "inference":
        if authority != "analyst-inference" or set(finding) != {"statement"} or record["locations"]:
            raise EvidenceError("Inference must remain an analyst statement")
        if not isinstance(finding["statement"], str) or not finding["statement"].strip() or not record["support_ids"]:
            raise EvidenceError("Inference requires a statement and retained support")
        if record["lab_id"] in _seen:
            raise EvidenceError("Cyclic support is not evidence")
        for identity in record["support_ids"]:
            supporting = (registry or {}).get(identity)
            if supporting is None or supporting.get("lab_id") != identity:
                raise EvidenceError("Supporting record is not retained under this exact ID")
            if supporting.get("state") == "unknown" or supporting.get("artifact") != artifact:
                raise EvidenceError("Unknown or different artifact cannot support this interpretation")
            validate_record(root, supporting, registry, _seen | {record["lab_id"]})
    elif state == "unknown":
        if authority != "unresolved" or set(finding) != {"reason", "resolution_needed"} or record["locations"] or record["support_ids"]:
            raise EvidenceError("Unknown needs a reason and a resolution criterion")
        if any(not isinstance(x, str) or not x.strip() for x in finding.values()):
            raise EvidenceError("Unknown reason and resolution criterion must be explicit")
    else:
        raise EvidenceError("State must be observation, inference, or unknown")


def assess_requirement(root: Path, records: list[dict[str, Any]], requirement: str,
                       needle: str | None = None) -> dict[str, Any]:
    registry = {p["lab_id"]: p for p in records}
    for record in records:
        validate_record(root, record, registry)
    if requirement == "runtime-response":
        return {"verdict": "unknown", "accepted": False,
                "reason": "Static bytes, analyst interpretations, and reference prose are not execution evidence."}
    if requirement != "static-text" or not isinstance(needle, str) or not needle:
        raise EvidenceError("Choose runtime-response or static-text with a nonempty literal")
    matched = [p["lab_id"] for p in records if p["state"] == "observation"
               and p["authority"] == "synthetic-fixture" and p["finding"]["needle"] == needle]
    return {"verdict": "observed" if matched else "unknown", "accepted": bool(matched),
            "support_ids": matched, "scope": "Literal presence in the self-authored fixture only"}


def compare_observations(before_root: Path, before: dict[str, Any], after_root: Path,
                         after: dict[str, Any]) -> dict[str, Any]:
    for root, record in ((before_root, before), (after_root, after)):
        validate_record(root, record)
        if record["state"] != "observation" or record["authority"] != "synthetic-fixture":
            raise EvidenceError("Compare only directly observed synthetic fixture text")
    same_bytes = before["artifact"]["sha256"] == after["artifact"]["sha256"]
    same_literal = before["finding"]["needle"] == after["finding"]["needle"]
    if before["artifact"]["path"] != after["artifact"]["path"]:
        raise EvidenceError("Selected relative file paths differ; comparison scope is not aligned")
    if same_bytes and not same_literal:
        raise EvidenceError("Different queries on identical bytes do not establish an artifact delta")
    return {"schema": SCHEMA + "/comparison", "before_id": before["lab_id"],
            "after_id": after["lab_id"], "bytes_changed": not same_bytes,
            "selected_literal_changed": not same_literal,
            "selection_limit": "Caller-selected literals; not a parsed field or control-flow delta",
            "runtime_behavior": "unknown", "execution": "not-performed"}


def validate_comparison(report: dict[str, Any], before_root: Path, before: dict[str, Any],
                        after_root: Path, after: dict[str, Any]) -> None:
    if report != compare_observations(before_root, before, after_root, after):
        raise EvidenceError("Comparison summary does not match its current source evidence")


def create_fixture(root: Path, *, changed: bool = False, comment_only: bool = False) -> None:
    """Write exclusively to a fresh leaf; never overwrite an existing fixture."""
    root.mkdir(parents=True, exist_ok=False)
    for name, content in FIXTURES.items():
        if name == "main.js" and changed:
            content = content.replace("/local-ok", "/local-v2")
        if name == "main.js" and comment_only:
            content += "// harmless byte-only change\n"
        (root / name).write_bytes(content.encode("utf-8"))


def _write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def demo() -> dict[str, Any]:
    project = Path(__file__).resolve().parents[3]
    lab = project / "research/rea-20261013/lab"
    lab.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="demo-", dir=lab))
    before_root, after_root, stale_root = (run / p for p in ("before", "after", "stale"))
    create_fixture(before_root)
    create_fixture(after_root, changed=True)
    create_fixture(stale_root)
    observed = observe_text(before_root, "main.js", '"/local-ok"')
    inferred = infer(before_root, "main.js", "The literal might be intended as a local route.", [observed])
    unresolved = unknown(before_root, "main.js", "Does an actual request return HTTP 200?",
                         "No target execution or request was observed.",
                         "A separately authorized, isolated runtime observation bound to these bytes.")
    records = [observed, inferred, unresolved]
    reference = observe_text(before_root, "reference.md", "HTTP 200", reference=True)
    changed = observe_text(after_root, "main.js", '"/local-v2"')
    comparison = compare_observations(before_root, observed, after_root, changed)
    rejected: dict[str, str] = {}
    tampered = copy.deepcopy(observed)
    tampered["finding"]["needle"] = "invented-success"
    fake = compare_observations(before_root, observed, before_root, observed)
    fake["bytes_changed"] = True
    stale = observe_text(stale_root, "main.js", '"/local-ok"')
    (stale_root / "main.js").write_bytes(FIXTURES["main.js"].replace("/local-ok", "/local-v2").encode("utf-8"))
    cases = {"changed_record": lambda: validate_record(before_root, tampered),
             "invented_delta": lambda: validate_comparison(fake, before_root, observed, before_root, observed),
             "stale_artifact": lambda: validate_record(stale_root, stale)}
    for name, check in cases.items():
        try:
            check()
        except EvidenceError as exc:
            rejected[name] = str(exc)
        else:
            raise EvidenceError(f"Teaching rejection case unexpectedly passed: {name}")
    summary = {"schema": SCHEMA + "/demo", "run_directory": str(run),
               "implementation": "Original lexical teaching model; not a REA parser or REA Evidence payload",
               "static_check": assess_requirement(before_root, records, "static-text", '"/local-ok"'),
               "runtime_check": assess_requirement(before_root, records, "runtime-response"),
               "reference_runtime_check": assess_requirement(before_root, [reference], "runtime-response"),
               "comparison": comparison, "rejected": rejected, "target_execution": "not-performed",
               "network": "not-performed", "provider_or_mcp_startup": "not-performed"}
    for path, value in ((run / "before-records.json", records), (run / "after-record.json", changed),
                        (run / "reference-record.json", reference), (run / "summary.json", summary)):
        _write_json(path, value)
    manifest = {"schema": SCHEMA + "/fixture-manifest", "origin": "Self-authored synthetic teaching materials",
                "files": [{"path": path.relative_to(run).as_posix(), "bytes": path.stat().st_size,
                           "sha256": _digest(path.read_bytes())} for path in sorted(run.rglob("*")) if path.is_file()]}
    _write_json(run / "fixture-manifest.json", manifest)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Create fresh synthetic fixtures and demonstrate rejection cases")
    args = parser.parse_args()
    if not args.demo:
        parser.error("Use --demo; this helper does not accept real targets")
    print(json.dumps(demo(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
