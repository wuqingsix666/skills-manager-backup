"""Compare local CSV records by a unique key, with optional exact numeric fields."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

MAX_BYTES = 8 * 1024 * 1024
MAX_ROWS = 50000


class CsvError(ValueError):
    pass


def _records(raw: bytes, key: str, numeric_fields: list[str]) -> tuple[list[str], dict]:
    if len(raw) > MAX_BYTES:
        raise CsvError("CSV exceeds 8 MiB")
    try:
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
        fields = reader.fieldnames
        if not fields or any(not value or not value.strip() for value in fields) or len(set(fields)) != len(fields):
            raise CsvError("header must contain unique nonempty columns")
        if key not in fields:
            raise CsvError(f"missing key column: {key}")
        if any(value not in fields for value in numeric_fields):
            raise CsvError("missing numeric column")
        records = {}
        for row_number, row in enumerate(reader, start=2):
            if row_number - 1 > MAX_ROWS:
                raise CsvError("CSV exceeds 50000 rows")
            if None in row or any(value is None for value in row.values()):
                raise CsvError(f"ragged record on line {row_number}")
            record_id = row[key]
            if not record_id.strip():
                raise CsvError(f"empty key on line {row_number}")
            if record_id in records:
                raise CsvError(f"duplicate key: {record_id}")
            normalized = dict(row)
            for field in numeric_fields:
                value = row[field]
                if not value.strip():
                    raise CsvError(f"empty number: {record_id}/{field}")
                try:
                    parsed = Decimal(value)
                except InvalidOperation as exc:
                    raise CsvError(f"invalid number: {record_id}/{field}") from exc
                if not parsed.is_finite():
                    raise CsvError(f"nonfinite number: {record_id}/{field}")
                normalized[field] = parsed
            records[record_id] = normalized
    except (UnicodeError, csv.Error) as exc:
        raise CsvError(f"invalid UTF-8 CSV: {exc}") from exc
    return fields, records


def compare_records(expected: bytes, actual: bytes, key: str, numeric_fields: list[str] | None = None) -> dict:
    numeric_fields = [] if numeric_fields is None else numeric_fields
    if not isinstance(key, str) or not key.strip():
        raise CsvError("key must be nonempty")
    if not isinstance(numeric_fields, list) or any(not isinstance(value, str) or not value for value in numeric_fields):
        raise CsvError("numeric_fields must be a list of column names")
    if len(set(numeric_fields)) != len(numeric_fields) or key in numeric_fields:
        raise CsvError("numeric columns must be unique and exclude the identity key")
    expected_fields, expected_rows = _records(expected, key, numeric_fields)
    actual_fields, actual_rows = _records(actual, key, numeric_fields)
    missing = sorted(set(expected_rows) - set(actual_rows))
    unexpected = sorted(set(actual_rows) - set(expected_rows))
    schema_equal = set(expected_fields) == set(actual_fields)
    differences = []
    if schema_equal:
        for record_id in sorted(set(expected_rows) & set(actual_rows)):
            changed = [field for field in expected_fields if expected_rows[record_id][field] != actual_rows[record_id][field]]
            if changed:
                # Report IDs and field names, avoiding gratuitous output of the row values.
                differences.append({"key": record_id, "fields": changed})
    return {
        "matches": schema_equal and not missing and not unexpected and not differences,
        "schema_equal": schema_equal,
        "missing_columns": sorted(set(expected_fields) - set(actual_fields)),
        "unexpected_columns": sorted(set(actual_fields) - set(expected_fields)),
        "expected_rows": len(expected_rows), "actual_rows": len(actual_rows),
        "missing_keys": missing, "unexpected_keys": unexpected, "differences": differences,
        "expected_sha256": hashlib.sha256(expected).hexdigest(),
        "actual_sha256": hashlib.sha256(actual).hexdigest(),
        "numeric_fields": numeric_fields, "key_column": key,
    }


def _read_limited(path: Path) -> bytes:
    with path.open("rb") as handle:
        raw = handle.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise CsvError("CSV exceeds 8 MiB")
    return raw


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expected", type=Path)
    parser.add_argument("actual", type=Path)
    parser.add_argument("--key", required=True)
    parser.add_argument("--numeric-field", action="append", default=[])
    args = parser.parse_args()
    try:
        result = compare_records(_read_limited(args.expected), _read_limited(args.actual), args.key, args.numeric_field)
    except (OSError, ValueError) as exc:
        print(json.dumps({"valid_input": False, "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"valid_input": True, **result}, ensure_ascii=False, indent=2))
    return 0 if result["matches"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
