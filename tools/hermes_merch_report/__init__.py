"""Hermes tool for the bundled synthetic evaluation fixtures."""

import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

WORKBOOKS = (
    "merch-routine.xlsx", "merch-edge-cases.xlsx",
    "merch-c07-overallocated.xlsx", "merch-c08-missing-header.xlsx",
)
PLUGIN_DIR = Path(__file__).resolve().parent


def report(params, **kwargs):
    name = params.get("workbook", WORKBOOKS[0])
    if name not in WORKBOOKS:
        return json.dumps({"error": "Select an approved synthetic workbook filename."})
    try:
        dependencies = str(PLUGIN_DIR / "dependencies")
        if dependencies not in sys.path:
            sys.path.append(dependencies)
        review_date = params.get("review_date")
        as_of = (date.fromisoformat(review_date) if review_date
                 else datetime.now(ZoneInfo("America/New_York")).date())
        from .parse_merch import render_report, summarize

        rows = summarize(PLUGIN_DIR / "fixtures" / name, as_of)
        rows.sort(key=lambda row: (not row["overdue"], row["needed_by"] or "9999-12-31"))
        start = as_of - timedelta(days=as_of.weekday())
        output = {
            "synthetic_demo": True,
            "as_of": as_of.isoformat(),
            "week_start": start.isoformat(),
            "week_end": (start + timedelta(days=6)).isoformat(),
            "counts": {key: sum(row[key] for row in rows) for key in ("new", "overdue")},
            "open_count": sum(not row["complete"] for row in rows),
            "requests": rows,
        }
        return json.dumps({"report": render_report(output)})
    except (ImportError, OSError, ValueError, TypeError, ZoneInfoNotFoundError) as error:
        return json.dumps({"error": f"Could not build report: {error}"})


def register(ctx):
    ctx.register_tool(
        name="innovation_merch_report",
        toolset="innovation_merch",
        schema={
            "name": "innovation_merch_report",
            "description": "Return the verified weekly Markdown report from an approved synthetic workbook.",
            "parameters": {
                "type": "object",
                "properties": {
                    "workbook": {"type": "string", "enum": list(WORKBOOKS)},
                    "review_date": {"type": ["string", "null"], "description": "Optional YYYY-MM-DD for a historical review. Omit or use null for this week in Eastern time."},
                },
                "additionalProperties": False,
            },
        },
        handler=report,
    )
