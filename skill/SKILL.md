---
name: innovation-center-weekly-materials-report
description: "Student org merch: weekly stock, allocation, orders."
---

# Innovation Center Weekly Materials Report

## Steps

1. **Gather** the requested scope. For “this week” or no date, use the current Monday–Sunday week in Eastern time. The default source is the bundled synthetic routine workbook. Use synthetic data only for class evaluation.
2. **Do** run the code below once using `execute_code`. Change only `workbook` for an explicitly named bundled workbook or scenario, and set `review_date` only for an explicitly dated historical review. Use the code as written for ordinary requests about “this week.”
3. **Report** the tool's Markdown verbatim, including the action summary and detailed tables. If the tool returns an error, relay it and stop.

```python
import os
import runpy
import sys
from pathlib import Path

workbook = "merch-routine.xlsx"
review_date = None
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
