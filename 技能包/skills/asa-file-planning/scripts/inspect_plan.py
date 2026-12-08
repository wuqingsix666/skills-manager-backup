"""Read a local task checkpoint and report dependency-ready work; never execute it."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


class PlanError(ValueError):
    pass


def inspect_plan(plan: dict) -> dict:
    if not isinstance(plan, dict) or type(plan.get("schema_version")) is not int or plan["schema_version"] != 1:
        raise PlanError("schema_version must be integer 1")
    if not isinstance(plan.get("goal"), str) or not plan["goal"].strip():
        raise PlanError("goal must be nonempty")
    rows = plan.get("tasks")
    if not isinstance(rows, list) or not rows or len(rows) > 1000:
        raise PlanError("tasks must contain 1..1000 records")
    tasks = {}
    for row in rows:
        if not isinstance(row, dict):
            raise PlanError("task must be an object")
        task_id = row.get("id")
        if not isinstance(task_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", task_id):
            raise PlanError("invalid task id")
        if task_id in tasks:
            raise PlanError(f"duplicate task id: {task_id}")
        if not isinstance(row.get("title"), str) or not row["title"].strip():
            raise PlanError(f"missing title: {task_id}")
        if not isinstance(row.get("status"), str) or row["status"] not in {"pending", "in_progress", "done", "blocked"}:
            raise PlanError(f"invalid status: {task_id}")
        dependencies = row.get("depends_on", [])
        if not isinstance(dependencies, list) or any(not isinstance(item, str) for item in dependencies):
            raise PlanError(f"invalid dependencies: {task_id}")
        if len(set(dependencies)) != len(dependencies):
            raise PlanError(f"duplicate dependency: {task_id}")
        if row["status"] == "blocked" and (not isinstance(row.get("reason"), str) or not row["reason"].strip()):
            raise PlanError(f"blocked task needs reason: {task_id}")
        if row["status"] == "done" and (not isinstance(row.get("receipt"), str) or not row["receipt"].strip()):
            raise PlanError(f"done task needs receipt reference: {task_id}")
        tasks[task_id] = row
    for task_id, row in tasks.items():
        for dependency in row.get("depends_on", []):
            if dependency not in tasks:
                raise PlanError(f"missing dependency: {task_id} -> {dependency}")
            if dependency == task_id:
                raise PlanError(f"self dependency: {task_id}")
    # Kahn's algorithm avoids recursion limits for long, otherwise valid plans.
    unresolved = {key: set(row.get("depends_on", [])) for key, row in tasks.items()}
    ordered = []
    while unresolved:
        ready = [key for key, needs in unresolved.items() if not needs]
        if not ready:
            raise PlanError("dependency cycle")
        ordered.extend(ready)
        for key in ready:
            del unresolved[key]
        for needs in unresolved.values():
            needs.difference_update(ready)
    actionable, waiting, completed = [], [], []
    for task_id in ordered:
        row = tasks[task_id]
        unmet = [key for key in row.get("depends_on", []) if tasks[key]["status"] != "done"]
        if row["status"] in {"done", "in_progress"} and unmet:
            raise PlanError(f"{row['status']} task has unfinished dependencies: {task_id}")
        if row["status"] == "done":
            completed.append({"id": task_id, "receipt": row["receipt"]})
        elif row["status"] == "blocked":
            waiting.append({"id": task_id, "reason": row["reason"], "depends_on": unmet})
        elif unmet:
            waiting.append({"id": task_id, "reason": "unfinished dependencies", "depends_on": unmet})
        else:
            actionable.append({"id": task_id, "title": row["title"], "action": "continue" if row["status"] == "in_progress" else "start"})
    return {
        "goal": plan["goal"], "actionable": actionable, "waiting": waiting,
        "recorded_done": completed, "all_recorded_done": len(completed) == len(tasks),
        "receipt_content_verified": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        with args.plan.open("rb") as handle:
            raw = handle.read(1024 * 1024 + 1)
        if len(raw) > 1024 * 1024:
            raise PlanError("plan exceeds 1 MiB")
        result = inspect_plan(json.loads(raw.decode("utf-8-sig")))
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"valid": True, **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
