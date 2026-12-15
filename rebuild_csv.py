#!/usr/bin/env python3
"""Rebuild every record CSV from its JSON, so all CSVs share one format.

Usage: python3 rebuild_csv.py

The JSON is the record. This script only writes the CSV for spreadsheet review.
Run it after you change a record, then check the picture against the row.
"""
import csv
import glob
import json
import os

COLUMNS = [
    "location", "source_image", "record_number", "date", "weekday",
    "item", "item_as_written", "quantity", "unit_price_stated", "amount",
    "written", "currency", "prokip_invoice", "prokip_date",
    "prokip_location", "prokip_item", "prokip_sku", "prokip_invoice_status",
    "prokip_match_status", "note", "question",
]


def invoice_label(value):
    if not value:
        return ""
    value = str(value)
    if value.upper().startswith("INV-"):
        return value.upper()
    return "INV-" + value


def invoice_details(top, invoice):
    """Date, location and status of an invoice from prokip_comparison."""
    invoices = (top.get("prokip_comparison") or {}).get("invoices") or {}
    if not invoice:
        return {}
    for key, value in invoices.items():
        if str(key).upper().lstrip("INV-") == str(invoice).upper().lstrip("INV-"):
            return value or {}
    return {}


def row_from(record, top):
    match = record.get("prokip_match") or {}
    pending = record.get("prokip_pending") or {}
    details = invoice_details(top, match.get("invoice"))
    status = match.get("status") or pending.get("status") or "unknown"
    note = record.get("note") or ""
    reason = pending.get("reason") or ""
    if reason and reason not in note:
        note = (note + " " + reason).strip()
    return {
        "location": top.get("location", ""),
        "source_image": top.get("source_image", ""),
        "record_number": record.get("record_number", ""),
        "date": record.get("date", ""),
        "weekday": record.get("weekday", ""),
        "item": record.get("item", ""),
        "item_as_written": record.get("item_as_written", ""),
        "quantity": record.get("quantity", ""),
        "unit_price_stated": record.get("unit_price_stated", ""),
        "amount": record.get("amount", ""),
        "written": record.get("written", ""),
        "currency": top.get("currency", "NGN"),
        "prokip_invoice": invoice_label(match.get("invoice")),
        "prokip_date": match.get("date") or details.get("date", ""),
        "prokip_location": (match.get("location")
                            or details.get("location", "")),
        "prokip_item": match.get("item", ""),
        "prokip_sku": match.get("sku", ""),
        "prokip_invoice_status": details.get("status", ""),
        "prokip_match_status": status if match or pending else "not_checked",
        "note": note,
        "question": record.get("question") or "",
        "source_store": top.get("source_store", ""),
    }


def main():
    count = 0
    for path in sorted(glob.glob("*/*-sales.json")):
        with open(path, encoding="utf-8") as handle:
            top = json.load(handle)
        columns = list(COLUMNS)
        if "source_store" in top:
            columns.append("source_store")
        records = sorted(top.get("records", []),
                         key=lambda r: r.get("record_number") or 0)
        out = path[:-5] + ".csv"
        with open(out, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns,
                                    extrasaction="ignore")
            writer.writeheader()
            for record in records:
                writer.writerow(row_from(record, top))
        count += 1
        print("wrote", out, len(records), "rows")
    print(count, "CSV files rebuilt")


if __name__ == "__main__":
    main()
