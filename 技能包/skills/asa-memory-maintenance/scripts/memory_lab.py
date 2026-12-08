"""Original synthetic candidate-memory exercise; no live memory backend."""
from __future__ import annotations
import argparse
import copy
from datetime import datetime
import json
from pathlib import Path
import tempfile


def instant(value):
    if not isinstance(value, str): raise ValueError("timestamp requires ISO text")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None: raise ValueError("timestamp requires timezone")
    return parsed


def checked(records):
    result = copy.deepcopy(records)
    if not isinstance(result, list): raise ValueError("records requires a list")
    seen = set()
    for record in result:
        for field in ("id", "topic", "value"):
            if not isinstance(record.get(field), str) or not record[field].strip(): raise ValueError(f"invalid {field}")
        if record["id"] in seen: raise ValueError("duplicate id")
        seen.add(record["id"])
        if record.get("status") not in {"pending", "accepted", "superseded"}: raise ValueError("invalid status")
        source = record.get("source", {})
        if source.get("kind") not in {"observation", "inference", "user_confirmation"}: raise ValueError("invalid source kind")
        if not isinstance(source.get("ref"), str) or not source["ref"].strip(): raise ValueError("source requires reference")
        instant(source.get("observedAt"))
        start = instant(record.get("validFrom"))
        end = instant(record["validUntil"]) if record.get("validUntil") else None
        if end is not None and end <= start: raise ValueError("invalid validity interval")
        if record["status"] == "accepted":
            confirmation = record.get("confirmation", {})
            if not isinstance(confirmation.get("ref"), str) or not confirmation["ref"].strip():
                raise ValueError("accepted candidate requires explicit confirmation reference")
            instant(confirmation.get("at"))
    return result


def retrieve(records, now, topic=None):
    current = instant(now)
    items = checked(records)
    result = {"active": [], "pending": [], "inactive": [], "conflicts": []}
    groups = {}
    for record in items:
        if topic is not None and record["topic"] != topic: continue
        if record["status"] == "pending": result["pending"].append(record); continue
        start = instant(record["validFrom"])
        end = instant(record["validUntil"]) if record.get("validUntil") else None
        if record["status"] == "superseded" or current < start or (end and current >= end) or current < instant(record["confirmation"]["at"]):
            result["inactive"].append(record); continue
        groups.setdefault(record["topic"], []).append(record)
    for key, members in sorted(groups.items()):
        if len({member["value"] for member in members}) > 1:
            result["conflicts"].append({"topic": key, "candidateIds": [member["id"] for member in members]})
        else: result["active"].extend(members)
    return result


def confirm(records, candidate_id, confirmation_ref, now):
    current = instant(now)
    result = checked(records)
    if not isinstance(confirmation_ref, str) or not confirmation_ref.strip(): raise ValueError("confirmation requires reference")
    target = next((record for record in result if record["id"] == candidate_id), None)
    if target is None: raise ValueError("unknown candidate")
    proposed = {"ref": confirmation_ref, "at": now}
    if target["status"] == "accepted" and target["confirmation"] == proposed: return result
    if target["status"] != "pending": raise ValueError("only pending candidates accept a new confirmation")
    if current < instant(target["source"]["observedAt"]): raise ValueError("confirmation predates observation")
    if current < instant(target["validFrom"]) or (target.get("validUntil") and current >= instant(target["validUntil"])):
        raise ValueError("candidate not currently valid")
    old_entries = [record for record in result if record["topic"] == target["topic"] and record["status"] == "accepted"]
    if any(current < instant(record["confirmation"]["at"]) for record in old_entries):
        raise ValueError("confirmation predates prior confirmation")
    for old in old_entries:
        old["status"] = "superseded"
        old["supersededBy"] = candidate_id
        old.setdefault("history", []).append({"event": "superseded", "by": candidate_id, **proposed})
    target["status"] = "accepted"
    target["confirmation"] = proposed
    target.setdefault("history", []).append({"event": "confirmed", **proposed})
    return checked(result)


def fixture():
    common = {"validFrom": "2026-10-01T00:00:00Z", "validUntil": None,
              "source": {"kind": "observation", "ref": "synthetic-check-1", "observedAt": "2026-10-01T00:00:00Z"}}
    old = {**copy.deepcopy(common), "id": "old-1", "topic": "worker-mode", "value": "batch-a", "status": "accepted",
           "confirmation": {"ref": "synthetic-user-confirm-1", "at": "2026-10-02T00:00:00Z"}}
    candidate = {**copy.deepcopy(common), "id": "new-1", "topic": "worker-mode", "value": "batch-b", "status": "pending"}
    candidate["source"]["ref"] = "synthetic-check-2"
    return [old, candidate]


def demo():
    records = fixture()
    now = "2026-10-13T00:00:00Z"
    before = retrieve(records, now)
    updated = confirm(records, "new-1", "synthetic-user-confirm-2", now)
    after = retrieve(updated, now)
    project = Path(__file__).resolve().parents[3]
    parent = project / "research/general-20261013/memory-lab"
    parent.mkdir(parents=True, exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix="demo-", dir=parent))
    result = {"result": "PASS", "beforeActive": [r["value"] for r in before["active"]],
              "afterActive": [r["value"] for r in after["active"]], "pendingBefore": len(before["pending"]),
              "supersededAfter": len(after["inactive"]), "outputDir": str(out), "liveMemoryTouched": False}
    for filename, content in (("fixture-records.json", records), ("fixture-after-confirmation.json", updated), ("exercise-result.json", result)):
        (out / filename).write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["demo"])
    parser.parse_args()
    print(json.dumps(demo(), ensure_ascii=False))
