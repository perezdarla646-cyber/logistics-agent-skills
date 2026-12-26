#!/usr/bin/env python3
"""Validate a delivery-note CSV export without silently fixing anything.

Checks:
- required fields present and non-empty
- duplicate waybill numbers
- amount reconciliation: unit_price * quantity == total (within tolerance)

Usage:
    python tools/validate_delivery_notes.py path/to/notes.csv [--tolerance 0.01]

Exit code 0 when no problems are found, 1 otherwise.
Standard library only, Python 3.10+.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

REQUIRED_FIELDS = ["waybill_no", "date", "quantity", "unit_price", "total"]


def parse_number(value: str) -> float | None:
    try:
        return float(value.replace(",", "").strip())
    except (ValueError, AttributeError):
        return None


def validate(rows: list[dict[str, str]], tolerance: float = 0.01) -> list[str]:
    problems: list[str] = []

    waybills = [row.get("waybill_no", "").strip() for row in rows]
    for waybill, count in Counter(w for w in waybills if w).items():
        if count > 1:
            problems.append(f"duplicate waybill_no {waybill!r} appears {count} times")

    for index, row in enumerate(rows, start=2):  # line 1 is the header
        for field in REQUIRED_FIELDS:
            if not row.get(field, "").strip():
                problems.append(f"line {index}: missing required field {field!r}")

        quantity = parse_number(row.get("quantity", ""))
        unit_price = parse_number(row.get("unit_price", ""))
        total = parse_number(row.get("total", ""))
        if None not in (quantity, unit_price, total):
            expected = quantity * unit_price
            if abs(expected - total) > tolerance:
                problems.append(
                    f"line {index}: amount mismatch for "
                    f"{row.get('waybill_no', '?')!r}: "
                    f"{quantity} x {unit_price} = {expected:.2f}, total says {total:.2f}"
                )
        elif any(row.get(f, "").strip() for f in ("quantity", "unit_price", "total")):
            problems.append(f"line {index}: non-numeric quantity/unit_price/total")

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--tolerance", type=float, default=0.01)
    args = parser.parse_args(argv)

    with args.csv_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing_columns = [f for f in REQUIRED_FIELDS if f not in (reader.fieldnames or [])]
        if missing_columns:
            print(f"missing columns: {', '.join(missing_columns)}")
            return 1
        rows = list(reader)

    problems = validate(rows, tolerance=args.tolerance)
    print(f"checked {len(rows)} rows from {args.csv_path}")
    if problems:
        for problem in problems:
            print(f"  - {problem}")
        print(f"{len(problems)} problem(s) found; nothing was modified.")
        return 1
    print("no problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
