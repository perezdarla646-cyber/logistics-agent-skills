import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from validate_delivery_notes import validate


def row(**overrides):
    base = {
        "waybill_no": "WB-1",
        "date": "2026-12-20",
        "quantity": "10",
        "unit_price": "12.50",
        "total": "125.00",
    }
    base.update(overrides)
    return base


class ValidateTests(unittest.TestCase):
    def test_clean_rows_pass(self):
        self.assertEqual(validate([row(), row(waybill_no="WB-2")]), [])

    def test_duplicate_waybill_flagged(self):
        problems = validate([row(), row()])
        self.assertTrue(any("duplicate" in p for p in problems))

    def test_amount_mismatch_flagged_not_fixed(self):
        problems = validate([row(total="999.00")])
        self.assertTrue(any("amount mismatch" in p for p in problems))

    def test_missing_field_flagged(self):
        problems = validate([row(date="")])
        self.assertTrue(any("missing required field 'date'" in p for p in problems))

    def test_non_numeric_flagged(self):
        problems = validate([row(quantity="ten")])
        self.assertTrue(any("non-numeric" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
