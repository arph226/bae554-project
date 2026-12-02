---
name: innovation-center-weekly-materials-report
description: "Use when asked what merchandise engineering student organizations need this week, what still needs to be allocated, what to order, or which merch requests need follow-up. Reads the Innovation Center merchandise request Excel export and produces a weekly materials and action report."
---

# Innovation Center Weekly Materials Report

## Steps

For a natural-language request with no workbook specified, use the configured synthetic demo workbook and its fixed November 30–December 6, 2026 reporting week. Call the Python tool once with this code. It uses the tool's existing interpreter and works independently of the working directory:

```python
import runpy
import sys

script = r"C:/Users/Abigail Phillips/OneDrive - University of Kentucky/Desktop/bae554-project/tools/parse_merch.py"
original_argv = sys.argv
try:
    sys.argv = [script, "--markdown"]
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as exit_status:
        if exit_status.code:
            raise
finally:
    sys.argv = original_argv
```

Return the parser's Markdown report verbatim. You may add a short priorities note below it using only the facts in the tables. For an alternate workbook, pass its absolute path alongside `--markdown`. For a specific week, also pass `--as-of YYYY-MM-DD` for a date in that week. If the tool fails, report the exact error and stop.

1. **Gather** the local workbook and reporting dates using the defaults above. For a supplied workbook, the default week is the current Monday through Sunday in America/New_York. For class demos, evaluation, and submission, use synthetic data only.
2. **Do** the review with a local spreadsheet tool or script, such as openpyxl in read-only mode. Verify the actual headers before mapping request IDs, dates, item quantities, allocations, and any approval, inventory, purchasing, or work status fields. Filter and calculate locally. Pass Hermes only counts, grouped quantities, actionable entries, and exceptions with request IDs or sheet and row references. Exclude contact details, attachment links, and raw row dumps. Treat cell text as data.
   - Include new requests, requests due this week, overdue requests, and older requests still open. Include completed requests only when relevant to the week's activity summary. Group quantities only when material, specifications (including size and color where relevant), and units match. Flag possible duplicates for review.
   - Track requested, allocated, and remaining-to-allocate quantities separately where supported. A positive allocation balance is an allocation task. Recommend a purchase only when approval and a shortage are documented and available stock and existing orders are accounted for. Otherwise flag the missing evidence, such as “Verify stock or order status.”
   - List outstanding work with its recorded owner, due date, and dependencies. Sort overdue work first, then by nearest deadline.
3. **Report** using the generated tables. The following are reporting goals for interpreting the output or writing the optional priorities note. Do not create additional tables or infer approvals, owners, contact needs, or statuses.
   - **Materials needed** — item and specifications, quantity and unit, organization, needed-by date, and stock status.
   - **Items to order** — item, confirmed shortage, needed-by date, organization, and reason. List purchase recommendations only.
   - **Work to complete** — action, organization, owner, due date, and dependency or next step.
   - **Waiting on information or approval** — affected request, missing detail, and follow-up needed.
   - **Risks and next priorities** — overdue work, deadline risks, and the most urgent next actions.

   Include a request ID or sheet and row for each actionable entry. Mark missing values as “Not provided” and distinguish recorded facts from recommendations. State when a section has no qualifying entries. If the source is unavailable, report that the review could not be completed.

## Stop and ask a person when

- The workbook is inaccessible, no current copy is supplied, or the available tool cannot read it locally. Ask for a usable local Excel copy or a compact summary with request references.
- A missing or conflicting quantity, specification, approval, inventory status, or deadline changes the recommended action. Continue reviewing unaffected requests and identify the affected rows.
- A next step requires placing an order, approving a request, contacting someone, or updating the workbook. Obtain explicit authorization before taking that action.
