"""Require a scenario and identify the workbook in each successful report."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import sys


WORKBOOKS = {
    "routine": "merch-routine.xlsx",
    "missing-data": "merch-edge-cases.xlsx",
    "conflicting-quantities": "merch-c07-overallocated.xlsx",
    "missing-header": "merch-c08-missing-header.xlsx",
}


def run(scenario=None, review_date=None):
    if not isinstance(scenario, str) or scenario not in WORKBOOKS:
        raise ValueError(f"Explicit scenario required. Choose: {', '.join(WORKBOOKS)}.")
    workbook = WORKBOOKS[scenario]
    launcher = Path(__file__).resolve().with_name("run_report.py")
    output = StringIO()
    errors = StringIO()
    try:
        with redirect_stdout(output), redirect_stderr(errors):
            runpy.run_path(str(launcher))["run"](workbook=workbook, review_date=review_date)
    except RuntimeError:
        detail = errors.getvalue().strip()
        if detail == "Could not parse workbook: Missing columns: Requested":
            print(
                "# Workbook validation\n\n"
                f"Source workbook: {workbook}\n\n"
                "The workbook was found, but the required `Requested` column is missing. "
                "Please provide a corrected workbook. No allocation or purchase quantities "
                "were calculated."
            )
            return
        sys.stderr.write(errors.getvalue())
        raise
    sys.stderr.write(errors.getvalue())
    title, _, body = output.getvalue().partition("\n")
    print(f"{title}\n\nSource workbook: {workbook}\n{body}", end="")
