"""Summarize the synthetic merchandise request workbook without editing it."""

import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from zipfile import BadZipFile

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException


REQUIRED = ("Request ID", "Item", "Requested", "Allocated", "Stock available")
DEFAULT_WORKBOOK = Path(__file__).resolve().parents[1] / "outputs/hermes-test/merch-routine.xlsx"


def is_quantity(value):
    return type(value) is int and value >= 0


def summarize(path, as_of=None):
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        if "Requests" not in workbook.sheetnames:
            raise ValueError("The workbook has no Requests sheet.")
        rows = workbook["Requests"].iter_rows(values_only=True)
        headers = next(rows, ())
        columns = {name.strip(): index for index, name in enumerate(headers)
                   if isinstance(name, str) and name.strip()}
        required = REQUIRED + ("Request date", "Needed by", "Work status") if as_of else REQUIRED
        missing = [name for name in required if name not in columns]
        if missing:
            raise ValueError(f"Missing columns: {', '.join(missing)}")
        results = []
        for row_number, row in enumerate(rows, start=2):
            if all(value is None for value in row):
                continue

            def value(name):
                index = columns.get(name)
                return row[index] if index is not None and index < len(row) else None

            result = {
                "id": value("Request ID"),
                "source": f"Requests row {row_number}",
                "item": value("Item"),
            }
            if as_of:
                start = as_of - timedelta(days=as_of.weekday())
                end = start + timedelta(days=6)
                submitted, due = (as_date(value(name)) for name in ("Request date", "Needed by"))
                complete = str(value("Work status")).strip().casefold() in {"complete", "completed", "fulfilled"}
                new = submitted is not None and start <= submitted <= end
                overdue = not complete and due is not None and due < as_of
                if (complete and not new) or (submitted is not None and submitted > end):
                    continue
                result.update(organization=value("Organization"), color=value("Color"), size=value("Size"),
                              needed_by=due.isoformat() if due else None, new=new,
                              complete=complete, overdue=overdue)
                if due is None and not complete:
                    result["date_issue"] = "Verify the needed-by date."
            requested, allocated = value("Requested"), value("Allocated")
            stock, on_order = value("Stock available"), value("Already on order")
            if as_of:
                result.update(requested=requested, allocated=allocated, stock_available=stock,
                              already_on_order=on_order, approval=value("Approval"))
            if is_quantity(requested) and is_quantity(allocated) and allocated <= requested:
                result["left_to_allocate"] = requested - allocated
            else:
                result["quantity_issue"] = "Verify requested and allocated quantities."
            if not is_quantity(stock):
                result["stock_issue"] = "Verify available stock before recommending a purchase."
            if result["id"] is None:
                result["id_issue"] = "Verify the request ID."
            remaining = result.get("left_to_allocate", 0)
            if remaining and str(value("Work status")).strip().casefold() not in {"complete", "completed", "fulfilled"}:
                if str(value("Approval")).strip().casefold() != "approved":
                    result["approval_issue"] = "Verify approval before recommending a purchase."
                if not is_quantity(on_order):
                    result["order_issue"] = "Verify the quantity already on order."
                if (not any(key.endswith("_issue") for key in result)
                        and value("Item") and remaining > stock + on_order):
                    result["quantity_to_order"] = remaining - stock - on_order
            results.append(result)
        return results
    finally:
        workbook.close()


def as_date(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip())
        except ValueError:
            pass
    return None


def render_report(summary):
    def cell(value):
        return "Not provided" if value is None else str(value).replace("|", r"\|").replace("\r", " ").replace("\n", " ")

    lines = [
        "# Innovation Center Weekly Materials and Action Report",
        "",
        f"Week: {summary['week_start']} to {summary['week_end']}",
        f"Review date: {summary['as_of']}",
    ]
    if summary["synthetic_demo"]:
        lines.append("Source: Synthetic demo workbook")
    counts = summary["counts"]
    lines.append(f"New: {counts['new']} · Open: {summary['open_count']} · Overdue: {counts['overdue']}")

    active = [row for row in summary["requests"] if not row["complete"]]

    lines.extend(["", "## Action summary", ""])
    if not active:
        lines.append("No open requests recorded.")
    for row in active:
        remaining = row.get("left_to_allocate")
        order = row.get("quantity_to_order")
        stock = row["stock_available"]
        issues = [issue for key, issue in row.items() if key.endswith("_issue")]
        label = f'{cell(row["id"] or row["source"])} ({cell(row["item"])})'
        if row["overdue"]:
            label += " — Overdue"
        if remaining is None:
            action = "Allocation balance unavailable."
        elif not issues and remaining > 0 and is_quantity(stock) and stock >= remaining:
            action = f"Allocate {remaining} from the {stock} in stock. No purchase needed."
        else:
            action = f"{remaining} left to allocate."
        if order is not None:
            action += (f' {stock} in stock and {row["already_on_order"]} already on order. '
                       f'Order {order} more.')
        if issues:
            action += " " + " ".join(issues)
        lines.append(f"- **{label}:** {action}")

    def table(title, headers, rows):
        lines.extend(["", f"## {title}", ""])
        if not rows:
            lines.append("None recorded.")
            return
        lines.append("| " + " | ".join(headers) + " |")
        lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
        lines.extend("| " + " | ".join(map(cell, row)) + " |" for row in rows)

    table("Materials and allocation",
          ["Request", "Organization", "Item", "Color", "Size", "Due", "Overdue",
           "Requested", "Allocated", "Left to allocate", "Available stock", "On order", "Approval", "Source"],
          [(r["id"], r["organization"], r["item"], r["color"], r["size"], r["needed_by"],
            "Yes" if r["overdue"] else "No", r["requested"], r["allocated"], r.get("left_to_allocate"),
            r["stock_available"], r["already_on_order"], r["approval"], r["source"]) for r in active])
    table("Items to order", ["Request", "Item", "Quantity to order", "Due", "Source"],
          [(r["id"], r["item"], r["quantity_to_order"], r["needed_by"], r["source"])
           for r in active if "quantity_to_order" in r])
    table("Needs clarification", ["Request", "Issue", "Source"],
          [(r["id"], issue, r["source"]) for r in active
           for key, issue in r.items() if key.endswith("_issue")])
    return "\n".join(lines)


def render_request(summary, query):
    key = query.strip().casefold()
    rows = [row for row in summary["requests"]
            if key in {str(row["id"]).casefold(), str(row["item"]).casefold()}]
    lines = ["# Merchandise request", "",
             f"Week: {summary['week_start']} to {summary['week_end']}",
             f"Review date: {summary['as_of']}"]
    if not rows:
        return "\n".join(lines + ["", "No matching request. Confirm the item or request ID."])
    labels = {"approval": "Approval", "needed_by": "Due", "requested": "Requested",
              "allocated": "Already allocated", "left_to_allocate": "Left to allocate",
              "stock_available": "Available stock", "already_on_order": "Already on order"}
    for row in rows:
        lines.extend(["", f"## {row['id']} — {row['item']} ({row['organization']})"])
        for field, label in labels.items():
            value = row.get(field)
            lines.append(f"- {label}: {'Not provided' if value is None else value}")
        if row["overdue"]:
            lines.append("- Status: Overdue.")
        issues = [issue for name, issue in row.items() if name.endswith("_issue")]
        if "quantity_to_order" in row:
            lines.append(f"- Recommended purchase: Order {row['quantity_to_order']} more.")
        elif issues:
            lines.append("- Recommended purchase: Withheld pending clarification.")
        else:
            lines.append("- Recommended purchase: None.")
        if issues:
            lines.append("- Needs clarification: " + " ".join(issues))
        lines.append(f"- Source: {row['source']}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", nargs="?", type=Path, help="Path to a local .xlsx workbook")
    parser.add_argument("--weekly", action="store_true", help="Produce a weekly report summary")
    parser.add_argument("--markdown", action="store_true", help="Render verified weekly Markdown tables")
    parser.add_argument("--as-of", type=date.fromisoformat, help="Review date in YYYY-MM-DD format")
    parser.add_argument("--request", help="Show only an exact request ID or item in the Markdown report")
    args = parser.parse_args()
    if args.request is not None and not args.markdown:
        parser.error("--request requires --markdown")
    try:
        if args.weekly or args.markdown or args.workbook is None or args.as_of:
            demo = args.workbook is None
            as_of = args.as_of
            if as_of is None:
                as_of = date(2026, 12, 1) if demo else datetime.now(ZoneInfo("America/New_York")).date()
            start = as_of - timedelta(days=as_of.weekday())
            rows = summarize(args.workbook or DEFAULT_WORKBOOK, as_of)
            rows.sort(key=lambda row: (not row["overdue"], row["needed_by"] or "9999-12-31"))
            output = {"synthetic_demo": demo, "as_of": as_of.isoformat(),
                      "week_start": start.isoformat(), "week_end": (start + timedelta(days=6)).isoformat(),
                      "counts": {key: sum(row[key] for row in rows) for key in ("new", "overdue")},
                      "open_count": sum(not row["complete"] for row in rows), "requests": rows}
        else:
            output = summarize(args.workbook)
        if args.request is not None:
            print(render_request(output, args.request))
        elif args.markdown:
            print(render_report(output))
        else:
            print(json.dumps(output, separators=(",", ":")))
    except (OSError, ValueError, InvalidFileException, BadZipFile, ZoneInfoNotFoundError) as error:
        print(f"Could not parse workbook: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
