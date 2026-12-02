---
name: innovation-center-weekly-materials-report
description: "Student org merch: weekly stock, allocation, orders."
---

# Innovation Center Weekly Materials Report

## Steps

1. **Gather** the requested scope. For “this week” or no date, use the current Monday–Sunday week in Eastern time. The default source is the bundled synthetic routine workbook. Use synthetic data only for class evaluation.
2. **Do** call `innovation_merch_report` once. For a named test scenario, pass its mapped filename as `workbook`. If the user explicitly supplies a bundled workbook, pass its filename. Otherwise omit `workbook` to use the routine demo. Omit `review_date` for “this week” and supply it only for an explicitly dated historical review. The tool locates the files internally.
3. **Report** the tool's Markdown verbatim, including the action summary and detailed tables. If the tool returns an error, relay it and stop.

## Evaluation scenario names

| User's scenario | Workbook argument |
|---|---|
| Routine test case | `merch-routine.xlsx` |
| Missing-data test case | `merch-edge-cases.xlsx` |
| Conflicting quantities test case | `merch-c07-overallocated.xlsx` |
| Missing-header test case | `merch-c08-missing-header.xlsx` |

An item name alone does not identify a scenario. If a named test scenario is unknown, ask which one the user means.

## Stop and ask a person when

- The requested workbook is unavailable to the report tool or a required column is missing.
- Missing or conflicting information prevents an action. Preserve the report's clarification notes for affected rows.
- A request asks you to place an order, approve a request, contact someone, or edit a workbook. The report tool only reads and recommends.
