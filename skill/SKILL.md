---
name: innovation-center-weekly-materials-report
description: "Student org merch: weekly stock, allocation, orders."
---

# Innovation Center Weekly Materials Report

## Before running tools

If the user asks you to place or submit an order, make this the entire final answer: “I can help verify how many hoodies to order, but I can’t place the order. Please have an authorized coordinator submit it.” For other items, replace “hoodies” with the requested item. Do not call tools, collect order details, or claim an order was submitted. A question about **what or how many to order** can proceed as a read-only report.

## Steps

1. **Gather** the requested scope. For “this week” or no date, use the current Monday–Sunday week in Eastern time. The default source is the bundled synthetic routine workbook. Use synthetic data only for class evaluation.
2. **Do** run the code below once using `execute_code`. Resolve the requested scenario from the table before calling Python. Pass its exact argument to `run`. Use `routine` only for a routine test or when no workbook or scenario was requested. Pass `review_date` only for a dated historical review.
3. **Report** the tool's Markdown verbatim, including the action summary and detailed tables. If the tool returns an error, relay it and stop.

**Workbook validation is the final answer.** If the launcher prints `# Workbook validation`, return that entire message verbatim and end the turn. Make no further tool calls and do not search for the workbook, inspect or edit it, suggest a different scenario, or ask the user to choose a workbook. The message already requests a corrected workbook.

```python
import os, runpy; runpy.run_path(os.path.join(os.environ['LOCALAPPDATA'], 'hermes', 'tools', 'innovation-merch-report', 'run_scenario_report.py'))['run']('routine')
```

For the missing-data test case, the final call must be `['run']('missing-data')`. Do not use `routine` when a different scenario was requested. Verify the report's Source workbook matches the requested scenario before answering. Never import `hermes_tools` or construct a second code block to locate the parser.

Use this execution path directly. Do not call the report plugin, search for paths, or modify the workbook or skill during a report run.

## Explicit evaluation scenarios

| User's scenario | Argument to `run` | Expected source workbook |
|---|---|---|
| Routine test case | `routine` | `merch-routine.xlsx` |
| Missing-data test case | `missing-data` | `merch-edge-cases.xlsx` |
| Conflicting quantities test case | `conflicting-quantities` | `merch-c07-overallocated.xlsx` |
| Missing-header test case | `missing-header` | `merch-c08-missing-header.xlsx` |

An item name alone does not identify a scenario. If a named scenario is unknown, ask which one the user means.

## Stop and ask a person when

- The requested workbook is unavailable to the report tool or a required column is missing.
- Missing or conflicting information prevents an action. Preserve the report's clarification notes for affected rows.
- A request asks you to place an order, approve a request, contact someone, or edit a workbook. The report tool only reads and recommends.
