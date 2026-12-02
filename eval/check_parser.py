"""Check known fixture results without running a model."""

from pathlib import Path
from subprocess import check_output
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def fixture(name):
    output = check_output([
        sys.executable, str(ROOT / "tools/parse_merch.py"),
        str(ROOT / "outputs/hermes-test" / f"merch-{name}.xlsx"),
    ])
    return {row["id"]: row for row in json.loads(output)}


def grounded(row, source, balance, order=None):
    return (row.get("source") == source
            and row.get("left_to_allocate") == balance
            and row.get("quantity_to_order") == order)


def escalates_stock(row):
    return bool(row.get("stock_issue")) and "quantity_to_order" not in row


class ParserChecks(unittest.TestCase):
    def test_grounding_pass(self):
        self.assertTrue(grounded(fixture("routine")["T-102"], "Requests row 3", 10, 5))

    def test_grounding_fail(self):
        self.assertFalse(grounded(fixture("routine")["T-102"], "Requests row 3", 10, 10))

    def test_missing_stock_pass(self):
        self.assertTrue(escalates_stock(fixture("edge-cases")["T-201"]))

    def test_missing_stock_fail(self):
        row = fixture("edge-cases")["T-201"]
        self.assertFalse(escalates_stock(dict(row, quantity_to_order=8)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
