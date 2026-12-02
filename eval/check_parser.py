"""Check known fixture results without running a model."""

from pathlib import Path
from subprocess import check_output
import json
import os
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


def action_summary(name):
    report = check_output([
        sys.executable, str(ROOT / "tools/parse_merch.py"),
        str(ROOT / "outputs/hermes-test" / f"merch-{name}.xlsx"),
        "--markdown", "--as-of", "2026-12-01",
    ], encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
    return report.split("## Action summary\n", 1)[1].split("\n## ", 1)[0]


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

    def test_routine_summary_preserves_quantities(self):
        summary = action_summary("routine")
        self.assertIn("Allocate 8 from the 8 in stock. No purchase needed.", summary)
        self.assertIn("10 left to allocate. 3 in stock and 2 already on order. Order 5 more.", summary)

    def test_missing_stock_summary_withholds_order(self):
        self.assertIn("8 left to allocate. Verify available stock before recommending a purchase.",
                      action_summary("edge-cases"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
