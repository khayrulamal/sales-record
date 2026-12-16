# Prokip sales records

Handwritten daily sales sheets from four Alfawzaan stores, read from photos and
checked against the Prokip app. Each photo has one extraction record. Each
handwritten sale line has one row in that record.

This repo holds the source photos, the extraction records, the pending list, the
recording script, and the rules. A new agent can clone it and continue the work
without asking for extra context.

## Read this first

Read [`AGENTS.md`](AGENTS.md). It holds the binding rules for matching and
recording sales. `Tanke/extraction-reference/` holds the original monthly
documentation for the older sales records (January to November). Those historical
jobs, workbook paths and commands belong to the old documentation project. Do not
re-run them here.

## Folder to Prokip stock location

| Folder | Prokip stock location |
|---|---|
| `Tanke/` | Alfawzaan's Store Tanke |
| `Unilorin/` | Alfawzaan's Store Unilorin |
| `Special goods/` | Special Goods |
| `Extra goods/` | Extra Goods (Both Locations) |

## Layout

```
AGENTS.md                      rules for extracting and recording
pending-prokip-sales.csv       confirmed sales that are not in Prokip yet
prokip_record.py               script that searches Prokip and posts invoices
rebuild_csv.py                 rewrites every record CSV from its JSON
Tanke/
Unilorin/
Special goods/
Extra goods/
  extract-reference/           (Tanke only) original monthly docs
  YYYY-MM-DD-sales.json        extraction record for one photo
  YYYY-MM-DD-sales.csv         same record for spreadsheet review
  IMG-YYYYMMDD-WAmmmm.jpg      the source photo
  Archive/                     every photo that has an extraction record
```

A store folder holds the record files of its photos. An extracted photo moves to
that store's `Archive/` at once, so a loose photo in the store folder means "no
extraction yet". The record files stay in the store folder and name the photo in
`source_image`. A photo in `Archive/` can still have pending rows: check
`pending-prokip-sales.csv` and the record before you call a photo done.

### File naming

The date in a record file name is the **sale date written on the sheet**, not the
photo date. They often differ. For example `Tanke/2026-12-09-sales.json` comes
from `IMG-20261211-WA0000.jpg`.

- One photo for a sale date: `YYYY-MM-DD-sales.json` and `.csv`.
- More than one photo for the same sale date: the extra files add the photo
  number, for example `Tanke/2026-12-12-WA0002-sales.json`.

The photo name is always in the record at `source_image`. Trust that field.

## Extraction record (JSON)

```json
{
  "source_image": "IMG-20261213-WA0002.jpg",
  "date_as_written": "13th Dec, Sunday",
  "location": "Tanke",
  "currency": "NGN",
  "summary": {
    "sale_lines": 4, "units": 5,
    "written_total": 15200,
    "recorded_lines": 4, "recorded_amount": 15200,
    "pending_lines": 0, "pending_amount": 0
  },
  "prokip_comparison": {
    "checked_from": "2026-12-13",
    "checked_through": "2026-12-14",
    "checked_locations": ["Tanke", "Extra Goods (Both Locations)", "..."],
    "invoices": { "INV-1730": { "location": "...", "date": "...", "amount": 4200,
                                "status": "Paid", "url": "...", "note": "..." } },
    "notes": ["..."]
  },
  "source_margin_notes": [{ "rows": [1], "written": "...", "note": "..." }],
  "records": [{ "record_number": 1, "date": "2026-12-13", "weekday": "Sunday",
                "name": null, "item_as_written": "...", "item": "...",
                "quantity": 1, "unit_price_stated": null, "amount": 8000,
                "written": "8,000", "note": "...", "question": null,
                "prokip_match": { "invoice": "INV-1732", "location": "Tanke",
                                  "item": "Victory 100ml", "sku": "6764789",
                                  "status": "recorded" } }]
}
```

Rules for the fields:

- `records` is in source order, one entry per handwritten line.
- `item` is the normalised name. `item_as_written` keeps the handwriting.
- `amount`, `quantity` and `date` are the **handwritten** values. A Prokip match
  goes in `prokip_match` and never replaces what the rep wrote.
- `source_margin_notes` keeps side notes (customer name, payment method) apart
  from the sale rows, with the row numbers they belong to.
- `question` holds an open doubt. `status: "alarm"` in `prokip_match` marks a
  Special Goods row that looks like a rep mistake. Keep the alarm until the user
  confirms the fix.
- `summary` counts the lines, the written total, what is recorded, and what is
  still pending.

## Extraction record (CSV)

The CSV is a full copy of one photo's JSON record. Work from it without opening
the photo: it holds every handwritten line, in the order written, with the
written values, the Prokip match, and the open doubts. One CSV sits next to each
JSON, with the same name.

Every file has the same 21 columns, in this order:

| Column | What it holds |
|---|---|
| `location` | Store folder of the photo: Tanke, Unilorin, Extra goods, Special goods |
| `source_image` | Photo file name. The photo is in that store's `Archive/` |
| `record_number` | Line number on the sheet, in source order, from 1 |
| `date` | Sale date written on the sheet, as `YYYY-MM-DD` |
| `weekday` | Day written on the sheet |
| `item` | Normalised product name |
| `item_as_written` | The handwriting, as read |
| `quantity` | Quantity written |
| `unit_price_stated` | Unit price written. Blank when the rep wrote no unit price |
| `amount` | Line total written, as a number, for sums |
| `written` | The sum as it appears on paper, e.g. `2 x 5,000 = 10,000`, `3,000 [overwritten]` |
| `currency` | `NGN` |
| `prokip_invoice` | Invoice in Prokip, as `INV-nnnn`. Blank when the row is not in Prokip |
| `prokip_date` | Invoice date in Prokip |
| `prokip_location` | Invoice stock location in Prokip. Compares with `location` |
| `prokip_item` | Product label used on the invoice. Often differs from `item` |
| `prokip_sku` | SKU used on the invoice |
| `prokip_invoice_status` | `Paid` or `Unpaid`. Blank means the comparison block has no status |
| `prokip_match_status` | How the row stands in Prokip, see below |
| `note` | How the row was read and why the match was made. Empty when nothing needed a note |
| `question` | An open doubt that waits for the user. Empty when there is none |

`Extra goods/` CSVs add a last column, `source_store`: the store that wrote the
sheet, since those photos come from Tanke or Unilorin.

`prokip_match_status` values:

| Value | Meaning |
|---|---|
| `recorded` | In Prokip on the invoice in `prokip_invoice`, same location |
| `recorded_cross_location` | In Prokip, but on an Extra Goods invoice |
| `recorded_after_alarm` | In Prokip after the user settled a Special Goods alarm |
| `recorded_balance` | In Prokip as part of a balance payment |
| `matched` | Found on an existing invoice, amount agrees |
| `matched_cross_location` | Found on an existing Extra Goods invoice |
| `matched_combined` | Shares one invoice line with another row |
| `matched_amount_difference` | Found, but the invoice amount differs from the sheet |
| `matched_combined_amount_difference` | Both of the two cases above |
| `pending_upload` | Confirmed sale, not in Prokip yet. The `prokip_*` columns are blank |
| `pending_stock` | Confirmed sale, not in Prokip, the item has no stock |

Read the status as one of two groups: a status that starts with `matched` or
`recorded` means the money is in Prokip. A status that starts with `pending`
means it is not. Rows of the second group are also in `pending-prokip-sales.csv`.

Sorting and totals:

- Rows are in source order, `record_number` goes 1, 2, 3 and never repeats.
- When one sale date needs two photos, the second file continues the numbering.
  `Unilorin/2026-12-02-sales.csv` holds rows 1 to 3 and
  `Unilorin/2026-12-02-WA0005-sales.csv` holds rows 4 to 11 of the same sheet.
- The sum of `amount` equals `summary.written_total` in the JSON for the same
  photo. A cross-check script that reads both finds no gap.

`python3 rebuild_csv.py` writes all CSVs again from the JSONs, in this format.
Run it after you change a JSON, then check the picture against the changed row.
The files use CRLF line endings. Keep them.

## Pending list

`pending-prokip-sales.csv` at the repo root lists every confirmed sale that is not
in Prokip yet, including sales of products that must be added to Prokip first.
It points at rows that are `pending_*` in a record CSV, so the archived photo and
the pending work stay linked.

```
sale_date, source_location, source_image, record_number, item, quantity,
amount, currency, status, reason
```

- One row per source photo and row. Do not add a second entry for the same row.
- `status` copies the `prokip_match_status` of the record row.
- When the sale is posted, put the invoice in the extraction and delete the
  pending row.
- `status: alarm` marks a row that waits for the user, not for stock. Keep it.
  A row with a Special Goods alarm stays on its record until the user confirms
  the fix, and is not listed here.

## Recording sales in Prokip

`prokip_record.py` needs Python 3 only, no packages.

```bash
python3 prokip_record.py find "storm 250" --store tanke
python3 prokip_record.py post spec.json          # dry run, shows the lines
python3 prokip_record.py post spec.json --yes    # posts the invoice
python3 prokip_record.py list 2026-12-12 --store tanke
```

A `spec.json` for one invoice run:

```json
{
  "store": "Tanke",
  "date": "12/12/2026 21:05",
  "payment": "other",
  "note": "Tanke 12 Dec sales",
  "lines": [
    { "item": "Noor Iman 100ml", "qty": 1, "price": 10000 },
    { "item": "Desert Supremacy 50ml", "qty": 1, "price": 10000, "store": "extra" }
  ]
}
```

- `store` is `tanke`, `unilorin`, `extra` or `special`. A line-level `store`
  overrides it, for a Tanke row sold from Extra Goods.
- `price` is the amount written on paper, not the Prokip list price.
- If the search finds more than one product, the script stops and lists them. Add
  `variation_id` to the line and run again.
- Login: the script reads `PROKIP_USER` and `PROKIP_PASS`, else a file
  `.prokip-login` next to the script (user on line 1, password on line 2), else it
  asks.

**`.prokip-login` is not in this repo and must never be committed.** Ask the user
for the login, or set the two environment variables.

## Working rules that are easy to get wrong

- Keep the source store and the invoice location separate, and report them
  separately.
- A Special Goods photo may only be recorded in the **Special Goods** location.
  If the item is stocked elsewhere, set `alarm`, keep the row pending, and ask the
  user. Never post it somewhere else on your own.
- Never record a pending Unilorin sale on a Tanke invoice, and never move a Tanke
  sale to Unilorin. The only cross-location location is **Extra Goods (Both
  Locations)**.
- All `Extra goods/` photos come from Tanke. Check Extra Goods first, then Tanke.
- Matching needs the product or a known alias, the size, the quantity and the
  amount. A price match alone is not enough. The invoice can be dated after the
  photo.
- Record all ready rows of one photo on one invoice, per location. Prokip invoices
  have one stock location. Report a split when rows use different locations.
- Approved aliases (Victory Elixir 100 ml, Candy storm 250 ml, Genie 9am Rebel,
  Fantasy 50/55 ml, Khamrah 50 ml Agabson, Burmi Oud/Naseem 6/8 ml) are listed in
  `AGENTS.md`. Read them before you search.

## State at the last commit

- Photos and records from 1 to 15 December 2026 for all four stores. Every photo
  is extracted and sits in its store `Archive/` folder, also the photos that
  still carry pending rows: 50 photos, 50 records, 50 CSVs.
- 9 rows still pending, see `pending-prokip-sales.csv`:
  - Tanke 14 December rows 5 and 9. The user asked on 15 December 2026 to keep
    both pending for the picture date. Row 5 is the unclear `Paper Air freshener`
    at 1,000; its money still sits on INV-1736 as a second AER line and that line
    must come off the invoice or be corrected. Row 9 is `Oud Mood 30ml`, which has
    no 30 ml listing in Tanke.
  - Tanke 15 December row 2 `Angham lattafa 100ml` at 31,000: no Tanke or Extra
    Goods listing. Special Goods has Angham 100ML with zero stock, which is not a
    valid location for a Tanke sale. Row 3 `Philos Pura 100ml` at 16,000: Tanke
    SKU 4767540 has zero stock.
  - Unilorin 15 December row 2 `Ramz Lattafa 100ml` at 19,000: the sheet gives no
    colour, and Unilorin lists RAMZ SILVER 100ML (20,000) and Ramz Gold (25,000).
    Row 3 `Mon jool Addictico 50ml` at 4,300: no Unilorin listing.
  - Two Unilorin rows that wait for stock, one Tanke row (Rayan) that waits for
    stock.
- The Special Goods alarm of 13 December stays on its row but is settled in Prokip:
  the user confirmed it is a Tanke sale and INV-1731 stands. Only the physical
  Special goods sheet still needs a correction.
- Highest invoice seen: INV-1743. The 15 December photos were posted on 16 December
  2026: Tanke INV-1741 (29,000), Unilorin INV-1742 (18,300), Extra Goods INV-1743
  (1,500). The 14 December photo of Tanke is split across INV-1736 (27,500),
  INV-1738 (15,000) and INV-1740 (14,000).
- Unrecorded amount: 60,000 on Tanke (13,000 on 14 December, 47,000 on 15
  December) and 27,600 on Unilorin. Total 87,600.
