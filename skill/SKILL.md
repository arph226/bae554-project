---
name: innovation-center-weekly-materials-report
description: "Student org merch: weekly stock, allocation, orders."
---

# Innovation Center Weekly Materials Report

## Steps

1. **Gather** the requested scope. For “this week” or no date, use the current Monday–Sunday week in Eastern time. The default source is the bundled synthetic routine workbook. Use synthetic data only for class evaluation.
2. **Do** run the code below once using `execute_code`. Change only `workbook` for an explicitly named bundled workbook or scenario, and set `review_date` only for an explicitly dated historical review. Set `request` to an exact request ID or singular item name for a focused question (for example, `"Hoodie"`). Otherwise leave it unset.
3. **Report** the tool's Markdown verbatim, including the reporting dates and all labels. “Already on order” is recorded status. “Recommended purchase” is advice. If the tool returns an error, relay it and stop.

```python
import os
import runpy
import sys
from pathlib import Path

workbook = "merch-routine.xlsx"
review_date = None
request = None
bundle = Path(os.environ["LOCALAPPDATA"]) / "hermes" / "tools" / "innovation-merch-report"
script = bundle / "parse_merch.py"
source = bundle / "fixtures" / workbook
if workbook not in {
    "merch-routine.xlsx", "merch-edge-cases.xlsx",
    "merch-c07-overallocated.xlsx", "merch-c08-missing-header.xlsx",
}:
    raise ValueError("Select an approved synthetic workbook filename.")

original_argv = sys.argv
original_path = sys.path[:]
try:
    sys.path.append(str(bundle / "dependencies"))
    sys.argv = [str(script), str(source), "--markdown"]
    if review_date:
        sys.argv.extend(["--as-of", review_date])
    if request:
        sys.argv.extend(["--request", request])
    try:
        runpy.run_path(str(script), run_name="__main__")
    except SystemExit as result:
        if result.code:
            raise
finally:
    sys.argv = original_argv
    sys.path[:] = original_path
```

Use this execution path directly. Do not call the report plugin, search for paths, or modify the workbook or skill during a report run.

## Explicit evaluation scenarios

| User's scenario | Workbook argument |
|---|---|
| Routine test case | `merch-routine.xlsx` |
| Missing-data test case | `merch-edge-cases.xlsx` |
| Conflicting quantities test case | `merch-c07-overallocated.xlsx` |
| Missing-header test case | `merch-c08-missing-header.xlsx` |

An item name alone does not identify a scenario. If a named scenario is unknown, ask which one the user means.

## Stop and ask a person when

- The requested workbook is unavailable to the report tool or a required column is missing.
- Missing or conflicting information prevents an action. Preserve the report's clarification notes for affected rows.
- A request asks you to place an order, approve a request, contact someone, or edit a workbook. The report tool only reads and recommends.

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
