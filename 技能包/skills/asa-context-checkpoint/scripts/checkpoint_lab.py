"""Original human-reviewable checkpoint lab; no model/API or real memory access."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import tempfile


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def evidence_file(workspace, relative):
    root = Path(workspace).resolve(strict=True)
    if not isinstance(relative, str) or "\\" in relative or ":" in relative:
        raise ValueError("evidence requires a portable relative path")
    parts = PurePosixPath(relative).parts
    if not parts or PurePosixPath(relative).is_absolute() or any(p in {".", ".."} for p in parts):
        raise ValueError("evidence path traversal")
    candidate = root.joinpath(*parts)
    cursor = root
    for part in parts:
        cursor /= part
        if cursor.is_symlink() or (hasattr(cursor, "is_junction") and cursor.is_junction()):
            raise ValueError("evidence symlink/junction is not supported")
    resolved = candidate.resolve(strict=True)
    if not resolved.is_relative_to(root) or not resolved.is_file():
        raise ValueError("evidence must be an ordinary file inside workspace")
    if resolved.stat().st_size > 1024 * 1024:
        raise ValueError("lab evidence exceeds 1 MiB limit")
    return resolved


def require_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} requires nonempty text")
    return value


def build_checkpoint(workspace, state, char_budget=4000):
    if isinstance(char_budget, bool) or not isinstance(char_budget, int) or char_budget < 1:
        raise ValueError("char_budget requires a positive integer")
    body = {"schemaVersion": 1}
    for field in ("objective", "authorizationScope"):
        body[field] = require_text(state.get(field), field)
    for field in ("constraints", "completed", "unresolved", "nextSteps"):
        values = state.get(field)
        if not isinstance(values, list):
            raise ValueError(f"{field} requires a list")
        body[field] = [require_text(v, field) for v in values]
    body["evidence"] = []
    relatives = state.get("evidence")
    if not isinstance(relatives, list):
        raise ValueError("evidence requires a list of relative paths")
    for relative in dict.fromkeys(relatives):
        file = evidence_file(workspace, relative)
        body["evidence"].append({"path": relative, "sha256": hashlib.sha256(file.read_bytes()).hexdigest()})
    chars = len(json.dumps(body, ensure_ascii=False, sort_keys=True))
    body["budget"] = {"unit": "characters-not-tokens", "requested": char_budget,
                      "actual": chars, "overBudget": chars > char_budget}
    return {"payload": body, "payloadSha256": digest(body)}


def resume(workspace, checkpoint):
    body = checkpoint["payload"]
    if digest(body) != checkpoint.get("payloadSha256"):
        raise ValueError("checkpoint content digest mismatch")
    if body.get("schemaVersion") != 1:
        raise ValueError("unsupported checkpoint version")
    for evidence in body["evidence"]:
        file = evidence_file(workspace, evidence["path"])
        if hashlib.sha256(file.read_bytes()).hexdigest() != evidence["sha256"]:
            raise ValueError(f"stale evidence: {evidence['path']}")
    return json.loads(json.dumps(body, ensure_ascii=False))


def render(checkpoint):
    body = checkpoint["payload"]
    lines = ["# Human-reviewable task checkpoint", "", body["objective"], ""]
    for field in ("authorizationScope", "constraints", "completed", "unresolved", "nextSteps", "evidence", "budget"):
        lines.extend([f"## {field}", "", json.dumps(body[field], ensure_ascii=False, indent=2), ""])
    lines.append("Payload SHA256: " + checkpoint["payloadSha256"])
    return "\n".join(lines) + "\n"


def demo():
    project = Path(__file__).resolve().parents[3]
    parent = project / "research/general-20261013/checkpoint-lab"
    parent.mkdir(parents=True, exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix="demo-", dir=parent))
    (out / "fixture-evidence.txt").write_text("Synthetic worker check: 3 expected results observed.\n", encoding="utf-8")
    state = {"objective": "Continue the synthetic worker review", "constraints": ["Use synthetic data", "Keep uncertainty visible"],
             "completed": ["Verified fixture worker output"], "unresolved": ["Full deployment was not tested"],
             "nextSteps": ["Review the remaining local case"], "authorizationScope": "Local synthetic review only",
             "evidence": ["fixture-evidence.txt"]}
    checkpoint = build_checkpoint(out, state)
    (out / "checkpoint.json").write_text(json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "checkpoint.md").write_text(render(checkpoint), encoding="utf-8")
    restored = resume(out, checkpoint)
    return {"result": "PASS", "outputDir": str(out), "constraintsPreserved": restored["constraints"] == state["constraints"],
            "nativeCompactionInvoked": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["demo"])
    parser.parse_args()
    print(json.dumps(demo(), ensure_ascii=False))
