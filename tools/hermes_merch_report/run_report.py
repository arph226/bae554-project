"""Run the bundled read-only parser for Hermes Code Execution."""

from pathlib import Path
import runpy
import sys


BUNDLE = Path(__file__).resolve().parent
WORKBOOKS = {
    "merch-routine.xlsx",
    "merch-edge-cases.xlsx",
    "merch-c07-overallocated.xlsx",
    "merch-c08-missing-header.xlsx",
}


def run(workbook="merch-routine.xlsx", review_date=None):
    if not isinstance(workbook, str) or workbook not in WORKBOOKS:
        raise ValueError("Select an approved synthetic workbook filename.")
    script = BUNDLE / "parse_merch.py"
    source = BUNDLE / "fixtures" / workbook
    original_argv, original_path = sys.argv, sys.path[:]
    try:
        sys.path.append(str(BUNDLE / "dependencies"))
        sys.argv = [str(script), str(source), "--markdown"]
        if review_date:
            sys.argv.extend(["--as-of", review_date])
        try:
            runpy.run_path(str(script), run_name="__main__")
        except SystemExit as error:
            if error.code:
                raise RuntimeError("The report parser failed. See its error output.") from error
    finally:
        sys.argv = original_argv
        sys.path[:] = original_path
