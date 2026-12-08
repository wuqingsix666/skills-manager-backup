"""Original, offline, fixed-schema CSV teaching exercise; no office-format engine."""
from __future__ import annotations

import argparse
import csv
from decimal import Decimal, localcontext
import hashlib
import html
import io
import json
from pathlib import Path
import re
import uuid

MAX_BYTES = 1024 * 1024
MAX_ROWS = 10000
FIELDS = ("record_id", "label", "amount", "unit")
MONEY = re.compile(r"(?:0|[1-9][0-9]*)(?:\.[0-9]{1,2})?\Z")


def analyze_csv(text: str, *, input_sha256: str | None = None) -> dict:
    """Return issues and a clearly scoped subtotal; never repair or execute input."""
    raw = text.encode("utf-8")
    if len(raw) > MAX_BYTES:
        raise ValueError("CSV exceeds the 1 MiB teaching limit")
    digest = input_sha256 or hashlib.sha256(raw).hexdigest()
    report = {
        "schema": "asa-csv-quality-lab-v1",
        "input_sha256": digest,
        "expected_fields": list(FIELDS),
        "amount_contract": "nonnegative decimal, at most 2 places, unit 元",
        "rows": [],
        "issues": [],
        "valid_subtotal": None,
        "subtotal_scope": "error-free records only; not the full-table total when incomplete",
        "complete": False,
        "artifact_formats": ["json", "html"],
    }

    def issue(code: str, record: int | None, field: str | None, severity: str = "error"):
        report["issues"].append({"code": code, "record": record, "field": field, "severity": severity})

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    try:
        header = next(reader)
    except StopIteration:
        issue("empty_document", None, None)
        return finish(report)
    except csv.Error:
        issue("malformed_csv", None, None)
        return finish(report)
    if len(set(header)) != len(header):
        issue("duplicate_header", None, None)
    if set(header) != set(FIELDS) or len(header) != len(FIELDS):
        issue("unexpected_schema", None, None)
    if report["issues"]:
        return finish(report)

    parsed_amounts: dict[int, Decimal] = {}
    ids: dict[str, list[int]] = {}
    try:
        for number, values in enumerate(reader, 1):
            if number > MAX_ROWS:
                raise ValueError("CSV exceeds the 10000-record teaching limit")
            if len(values) != len(header):
                issue("non_rectangular_row", number, None)
                report["rows"].append({"record": number, "csv_end_line": reader.line_num, "values": None})
                continue
            data = dict(zip(header, values))
            report["rows"].append({"record": number, "csv_end_line": reader.line_num, "values": data})
            for field in FIELDS:
                if not data[field].strip():
                    issue("missing_value", number, field)
            record_id = data["record_id"].strip()
            if record_id:
                ids.setdefault(record_id, []).append(number)
            amount = data["amount"].strip()
            if amount:
                if not MONEY.fullmatch(amount):
                    issue("invalid_amount", number, "amount")
                else:
                    parsed_amounts[number] = Decimal(amount)
            unit = data["unit"].strip()
            if unit and unit != "元":
                issue("unexpected_unit", number, "unit")
            label = data["label"].lstrip()
            if label.startswith(("=", "+", "-", "@")):
                issue("formula_like_text", number, "label", "warning")
    except csv.Error:
        issue("malformed_csv", None, None)
    for members in ids.values():
        if len(members) > 1:
            for number in members:
                issue("duplicate_id", number, "record_id")

    rejected = {item["record"] for item in report["issues"] if item["severity"] == "error" and item["record"] is not None}
    if not report["rows"] and not report["issues"]:
        issue("empty_dataset", None, None)
    accepted_amounts = [amount for number, amount in parsed_amounts.items() if number not in rejected]
    # Decimal's default precision is insufficient for very large amounts.
    # Reserve the largest coefficient plus carry digits for the number of rows.
    with localcontext() as context:
        context.prec = max((len(value.as_tuple().digits) for value in accepted_amounts), default=1) + len(str(len(accepted_amounts) or 1)) + 4
        report["valid_subtotal"] = format(sum(accepted_amounts, Decimal(0)), ".2f")
    report["accepted_records"] = [row["record"] for row in report["rows"] if row["record"] not in rejected]
    report["rejected_records"] = sorted(rejected)
    return finish(report)


def finish(report: dict) -> dict:
    report["error_count"] = sum(item["severity"] == "error" for item in report["issues"])
    report["warning_count"] = sum(item["severity"] == "warning" for item in report["issues"])
    report["row_count"] = len(report["rows"])
    report["complete"] = report["error_count"] == 0
    report["status"] = "failed" if report["error_count"] else "warning" if report["warning_count"] else "passed"
    return report


def render_html(report: dict) -> str:
    """Make a plain escaped HTML report; this function is not a browser renderer."""
    def esc(value):
        return html.escape(str(value), quote=True)
    summary = "完整数据" if report["complete"] else "数据存在缺口；小计只含无错误记录"
    issue_rows = "".join(
        "<tr>" + "".join(f"<td>{esc(item.get(key, ''))}</td>" for key in ("record", "field", "code", "severity")) + "</tr>"
        for item in report["issues"]
    )
    data_rows = "".join(
        "<tr>" + "".join(f"<td>{esc((row['values'] or {}).get(key, ''))}</td>" for key in FIELDS) + "</tr>"
        for row in report["rows"]
    )
    return (
        "<!doctype html><html lang=zh-CN><meta charset=utf-8>"
        "<meta name=viewport content='width=device-width,initial-scale=1'>"
        "<title>CSV 数据质量报告</title><style>body{font:16px system-ui;margin:2rem;max-width:70rem}"
        "table{border-collapse:collapse;width:100%;margin:1rem 0}th,td{border:1px solid #bbb;padding:.5rem;text-align:left}"
        "td{overflow-wrap:anywhere}code{overflow-wrap:anywhere}</style>"
        f"<h1>CSV 数据质量报告</h1><p>{esc(summary)}</p>"
        f"<p>有效记录小计：{esc(report['valid_subtotal'])} 元。错误 {report['error_count']}，提醒 {report['warning_count']}。</p>"
        f"<p>输入摘要 <code>{esc(report['input_sha256'])}</code></p>"
        "<h2>问题</h2><table><tr><th>记录</th><th>字段</th><th>问题</th><th>级别</th></tr>"
        + issue_rows + "</table><h2>原始数据</h2><table><tr>"
        + "".join(f"<th>{esc(field)}</th>" for field in FIELDS) + "</tr>" + data_rows
        + "</table><p>这是合成 CSV/JSON/HTML 教学产物。没有生成 XLSX、DOCX、PPTX 或 PDF；HTML 文件未由本脚本执行浏览器目检。</p></html>"
    )


DEMO_CSV = """record_id,label,amount,unit
ok-1,示例甲,19.90,元
ok-2,示例乙,0.10,元
dupe,重复甲,5.00,元
dupe,重复乙,8.00,元
missing,缺失金额,,元
unit,混合单位,199,分
bad,非有限数,NaN,元
markup,<script>alert(1)</script>,2.00,元
formula,=1+1,3.00,元
"""


def demo(output_parent: Path) -> dict:
    output_parent.mkdir(parents=True, exist_ok=True)
    destination = output_parent / ("demo-" + uuid.uuid4().hex)
    destination.mkdir(exist_ok=False)
    report = analyze_csv(DEMO_CSV)
    (destination / "input.csv").write_text(DEMO_CSV, encoding="utf-8", newline="")
    (destination / "quality-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (destination / "quality-report.html").write_text(render_html(report), encoding="utf-8")
    return {"directory": str(destination.resolve()), "artifact_formats_created": ["csv", "json", "html"],
            "status": report["status"], "valid_subtotal": report["valid_subtotal"], "complete": report["complete"],
            "browser_visual_review": False, "office_formats_created": []}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    check = sub.add_parser("check")
    check.add_argument("--csv", type=Path, required=True)
    create = sub.add_parser("demo")
    create.add_argument("--output-parent", type=Path, required=True)
    args = parser.parse_args()
    if args.action == "demo":
        print(json.dumps(demo(args.output_parent), ensure_ascii=False, indent=2))
        return 0
    with args.csv.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("CSV exceeds the 1 MiB teaching limit")
    report = analyze_csv(raw.decode("utf-8-sig"), input_sha256=hashlib.sha256(raw).hexdigest())
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 2 if report["error_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
