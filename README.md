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
photo-corrections.csv          replaced photos and their Prokip/website checks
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
  Archive/Superseded/          old photos kept after a photo was replaced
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
- `photo_history` (only when a photo was replaced) lists the replacement date,
  the old and new photo, where the old photo is kept, the change and the
  Prokip/website checks.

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

## Photo corrections (replacing an extracted photo)

A rep can send a corrected photo for a sheet that was already extracted and
recorded. Handle it as an audited replacement, never as a silent overwrite.

1. Put the corrected photo in the store's `Archive/` folder and move the photo it
   replaces to `Archive/Superseded/` (never delete it). Keep the old file name so
   a later audit can find it.
2. Point the record at the corrected photo: set `source_image` and add a
   `photo_history` entry with `replaced_on`, `old_image`, `new_image`,
   `old_image_kept_at`, the change and the Prokip/website checks.
3. Change only the rows the corrected photo confirms (for example a struck-through
   row becomes `status: excluded`), update `summary`, and add a note in
   `prokip_comparison.notes`.
4. Effect the change in Prokip and on the website. Verify the invoice for the
   photo and location no longer carries the cancelled line, and that no website
   order carries it. Edit or delete only what the user confirmed, and record the
   invoice and order checks in the JSON.
5. Add one row to `photo-corrections.csv` at the sales root. Run
   `python3 rebuild_csv.py` and update the README state.

`photo-corrections.csv`:

| Column | What it holds |
|---|---|
| `corrected_on` | Date the correction was handled |
| `sale_date` | Sale date on the sheet |
| `store` | Store folder of the photo |
| `record_file` | The extraction record that was updated |
| `old_image` | Photo that was replaced |
| `new_image` | Corrected photo that replaced it |
| `old_image_kept_at` | Where the old photo is kept for audit |
| `change` | What changed on the sheet |
| `prokip_action` | The Prokip check or edit |
| `website_action` | The website check or edit |
| `note` | Extra audit context |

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
python3 prokip_record.py find "storm 250" "oud mood" --store tanke  # several terms, one login
python3 prokip_record.py post spec.json          # dry run, shows the lines
python3 prokip_record.py post spec.json --yes    # posts the invoice
python3 prokip_record.py post a.json b.json --yes  # several invoices, one login
python3 prokip_record.py list 2026-12-12 --store tanke
```

Batch all searches for one photo, and all spec files for one run, into a single
command and login. The sales root for this workspace is recorded in
`.opencode/prokip-storage.local.md` (`/storage/emulated/0/Prokip/`).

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
  Fantasy 50/55 ml, Khamrah 50 ml Agabson, Burmi Oud/Naseem 6/8 ml, Angham,
  Monjool mud/Mon jool Addictico) are listed in
  `AGENTS.md`. Read them before you search.

## Recording on Prokip POS

`prokip_record.py` now posts with `is_direct_sale=0` and no `INV-` prefix so new sales show on the POS page `/pos`. Invoices `INV-1721` to `INV-1755` are direct sales (`is_direct_sale=1`) and only show under `/sells`, not `/pos`. From 18 December the invoices are plain POS numbers (`1756` to `1779`) and show on `/pos`.

## State after 26 December 2026 (25 December missing website products uploaded)

- Uploaded the three missing website products from Prokip details via the direct
  Supabase route (category 100MLs; stock set to Prokip current + the unposted
  sale):
  - `Mask Off 100ml` (MASTER id 13631c05-91fc-4090-8ca8-1953361978f4, ₦45,000,
    tanke normal 5).
  - `Attacks by Assaf 100ml` (MASTER id 8217cbf2-87c1-446a-b688-89599b75fbdb,
    ₦75,000, tanke normal 2).
  - `Brulee 100ml` (MASTER id 8a061b93-2b5a-4b55-86c6-345e1a3ad34c, ₦60,000,
    tanke special 2).
- Recorded the remaining rows:
  - Tanke 25 Dec order `#f64f36d1` (outlet tanke, 107,500, 2 lines): row 2
    Mask Off 100ml normal 39,500 and row 3 Attacks by Assaf 100ml normal 68,000.
  - Special goods 25 Dec order `#7f0db773` (outlet tanke, 50,000, 1 line):
    row 1 Brulee 100ml special 50,000.
- Website stock after: Mask Off tanke normal 4, Attacks by Assaf tanke normal 1,
  Brulee tanke special 1, all matching Prokip.
- Both orders were created 26 December 2026, so they appear on Daily Sales
  26 December 2026 (the earlier 25 December orders stay on 25 December).
- Record JSONs (Tanke 2026-12-25, Special goods 2026-12-25) updated with the
  upload ids and order references; CSVs rebuilt.

## State after 25 December 2026 (25 December website orders posted)

- Posted 4 paid/verified website orders via the direct REST route, all created
  25 December 2026 (so they appear on Daily Sales 25 December 2026):
  - Order `#c2aeafc8` (outlet tanke, 204,500, 5 lines) for Tanke 25 Dec rows 1
    Ignite Oud extra 70,000, 4 King of Arabia extra 46,500, 5 Ignite Oud extra
    73,000, 6 CARBBEAN VANILLA normal 5,000 and 7 Genie Haramain 60ml normal
    10,000. Rows 2 Mask Off 100ml and 3 Attacks by Assaf 100ml were not created:
    no MASTER website product.
  - Order `#8437fb0b` (outlet tanke, 1,000, 1 line) for Extra goods 25 Dec row 1
    Cufflinks grade 1 extra, 2 x 500.
  - Order `#ccd17b9e` (outlet tanke, 82,000, 2 lines) for Special goods 25 Dec
    row 2 London City of Contrast 100ml special 37,000 and row 3 Teriaq Intense
    100ml special 45,000. Row 1 Brulee 100ml was not created: no MASTER website
    product.
  - Order `#63117f66` (outlet unilorin, 31,300, 4 lines) for the Unilorin 22-23
    Dec rows 1 NOW WOMEN PINK 100ML normal 21,000, 2 Desert Genie Body Mist
    extra 800, 3 PENCIL PERFUME normal 1,000 and 4 9pm Night Out 50ML normal
    8,500.
- Stock synced to Prokip before posting: Ignite Oud tanke extra 1->5 (sold 2
  -> 3), Cufflinks grade 1 tanke extra 17->77 (sold 2 -> 75), London City of
  Contrast tanke special 0->2 (sold 1 -> 1). After posting, website stock
  matches Prokip for every recorded item.
- Record JSONs updated with the order references (Tanke 2026-12-25, Extra goods
  2026-12-25, Special goods 2026-12-25, Unilorin 2026-12-22); CSVs rebuilt.
- Still missing website listings: Mask Off 100ml, Attacks by Assaf 100ml and
  Brulee 100ml. Ask the user before uploading them.

## State after 25 December 2026 (Unilorin 22-23 December photo recorded)

- Extracted `Unilorin/IMG-20261225-WA0011.jpg` (4 rows, 4 units, written total
  31,300) and moved the photo to `Unilorin/Archive/`. The sheet has two dated
  sections, 22-12-2026 (rows 1-3) and 23-12-2026 (row 4), so the record is
  `Unilorin/2026-12-22-sales.json` / `.csv` with both dates in `records`.
- Posted on 25 December 2026 (all Bank Transfer; cash column scribbled out):
  - Unilorin invoice 1799 dated 22 December (22,000, 2 lines): row 1
    `Now Woman pick Rave 100mL` 21,000 as NOW WOMEN PINK 100ML (SKU 4298612,
    stock 1, list 25,000); row 3 `Badeo oil oud pocket perf` 1,000 as PENCIL
    PERFUME (SKU 4298625, stock 83, list 1,000), the generic pocket perfume
    listing.
  - Unilorin invoice 1800 dated 23 December (8,500, 1 line): row 4
    `9pm Night out 50ml` 8,500 as 9pm Night Out 50ml (SKU 6170046, stock 3,
    list 10,000).
  - Extra Goods (Both Locations) invoice 1801 dated 22 December (800, 1 line):
    row 2 `Genie desert body mist 40ml` recorded cross-location as Desert Genie
    Body Mist (SKU 6220672, stock 30, list 800) at 800. The price column shows
    600 with +200 on Sunday written above it. Source location is Unilorin;
    invoice location is Extra Goods.
- All 4 rows are recorded; nothing pending. Website orders for these rows have
  not been posted yet.
- Highest invoice seen: 1801 (Extra Goods, 22 December, plain POS number).

## State after 25 December 2026 (Extra goods and Special goods)

- Extracted `Extra goods/IMG-20261225-WA0007.jpg` (1 row, 2 units, written
  total 1,000) and `Special goods/IMG-20261225-WA0008.jpg` (3 rows, 3 units,
  written total 132,000); both photos moved to their store `Archive/`. Records
  are `Extra goods/2026-12-25-sales.json` and `Special goods/2026-12-25-sales.json`
  (CSVs rebuilt).
- Posted on 25 December 2026:
  - Extra Goods (Both Locations) invoice 1798 (1,000, Other, 1 line): row 1
    `Cufflinks Button` 2 x 500 = 1,000 as Cufflinks grade 1 (SKU 5604525,
    stock 77, list 500); the written unit price 500 matches grade 1. Source
    store is Tanke; invoice location Extra Goods.
  - Special Goods invoice 1797 (132,000, Other, 3 lines): row 1 `Brulee by
    Ahed A.` 50,000 as Brulee 100ml (SKU 6823273, stock 2, list 60,000); row 2
    `London city of Contrast 100ml Lattafa` 37,000 as London City of Contrast
    100ml (SKU 6511884, stock 2, list 40,000); row 3 `Teria 2 Interes 100ml`
    45,000 as Teriaq Intense 100ml (SKU 5927237, stock 1, list 50,000).
- Payment columns mix providers (Extra goods note unclear `4mm Faw2a`; Special
  goods mixes moniepoint, Scent, Isha perfume), so both invoices use Other.
  Website orders for these rows have not been posted yet.
- Highest invoice seen: 1798 (Extra Goods, 25 December, plain POS number).

## State after 25 December 2026 (25 December Tanke photo recorded)

- Extracted `Tanke/IMG-20261225-WA0006.jpg` (7 rows, 7 units, written total
  312,000) and moved the photo to `Tanke/Archive/`. Record is
  `Tanke/2026-12-25-sales.json` / `.csv`.
- Posted Tanke invoice 1795 (122,500, Other, 4 lines) on 25 December 2026 at
  21:30 for the ready rows, all at the written amounts:
  - Row 2 Mask off black 39,500 as Mask Off 100ml (SKU 6842861, stock 5, list
    45,000).
  - Row 3 Attacks Assaf 100ml 68,000 as Attacks by Assaf 100ml (SKU 6842865,
    stock 2, list 75,000).
  - Row 6 Caribbean Vanilla 100ml 5,000 as Carrbean Vanilla (SKU 4256700, stock
    2, list 4,000); size read tentatively as 100ml.
  - Row 7 Genie Haramain 60ml 10,000 as Genie Haramain (SKU 5867936, stock 8,
    list 10,000).
- Posted Extra Goods (Both Locations) invoice 1796 (189,500, Other, 3 lines) on
  25 December 2026 at 21:50 after the user confirmed the cross-location matches,
  all at the written amounts:
  - Row 1 Ignite oud by A.A 60ml 70,000 and row 5 Ignite oud by A.A 60ml 73,000
    as Ignite oud 100ml (SKU 6483625, stock 5, list 80,000).
  - Row 4 King of Arabia 100ml Pride Lattafa 46,500 as King of Arabia 100ml
    (SKU 5997110, stock 2, list 55,000).
  - Source location is Tanke; the invoice location is Extra Goods.
- All 7 rows are now recorded (312,000); `pending-prokip-sales.csv` has no rows
  for this photo.
- Payment column mixes moniepoint, Ile Albert and Alida, so the invoices use
  Other. Website orders for the 25 December rows have not been posted yet.
- Highest invoice seen: 1796 (Extra Goods, 25 December, plain POS number).

## State after 25 December 2026 (16 December correction photo)

- Received the corrected 16 December Tanke photo `IMG-20261225-WA0005.jpg`.
  Row 9 `Oud mood 50ml Zafaran` 6,000 is struck through (sale cancelled) and a
  `Star` mark is added at the top right; rows 1 to 8 are unchanged.
- Replaced the old photo `IMG-20261216-WA0010.jpg` in `Tanke/Archive/`; the old
  photo is kept at `Tanke/Archive/Superseded/IMG-20261216-WA0010.jpg` for audit.
  `Tanke/2026-12-16-sales.json` now points at the corrected photo, carries a
  `photo_history` entry, and the replacement is logged in `photo-corrections.csv`.
- Prokip check: Tanke INV-1744 is 6 lines, 52,000 (rows 3-8). Row 9 Oud Mood
  50ml is not on it (removed 22 December 2026). No Prokip change was needed.
- Website check: no website order carries the 16 December Oud Mood row. Orders
  `#63bd5188` and `#58a7d698` hold rows 1, 2, 3, 4, 5, 6, 7 and 8. No website
  change was needed.
- The 16 December summary `recorded_amount` was corrected to 85,500 to include
  the 16 December Extra Goods rows 1 and 2 (INV-1745, 33,500) with the Tanke
  rows (INV-1744, 52,000).

## State after 24 December 2026 (website orders posted 25 December 2026)

- Posted 5 paid/verified website orders (all outlet `tanke`, direct REST) for the
  24 Dec photos, total ₦255,800:
  - `#ca3fa731` ₦30,800 — WA0042, 7 lines, all normal.
  - `#eea24402` ₦174,500 — WA0043, 22 of 24 lines: 18 normal + 4 extra
    (Supremacy Efunaan, Supremacy By Afnan 100ml, Desert Genie Body Mist,
    25ml Genie Exotic). Rows 14 Mousuf 25ml and 20 Pikasso 100ml were not
    created.
  - `#f5ae0817` ₦28,500 — WA0044, 4 lines (3 normal + 1 extra MOUSUF BROWN 100ML).
  - `#73183e5e` ₦4,000 — Extra goods WA0040, 1 line extra (Filled honey 500ml).
  - `#5b43ec36` ₦18,000 — Special goods WA0041 row 2, 1 line special (Hayaati
    Black 100ml).
- Stock synced before posting: Supremacy By Afnan 100ml tanke extra 0→2,
  Hayaati Black 100ml tanke normal 0→2, Hayaati Black 100ml tanke special 0→2,
  Desert Genie Body Mist tanke extra 0→1 and unilorin extra 25→24.
- After posting, website stock matches Prokip for every sold item.
- On 25 December 2026 the user confirmed two follow-ups (direct REST):
  - `MOUSUF 50ML GENIE` tanke normal was restocked 49→58 to match the Prokip
    restock of +9 dated 10 December 2026 (reason recorded).
  - `Mousuf 25ml Newest` on the website is `Mousuf 25ml` on Prokip, and
    `Pikasso 100ml` was uploaded to the website (₦12,000, tanke normal 2) from
    the Prokop stock detail. Order `#5c42706b` ₦14,800 recorded both remaining
    WA0043 rows: row 14 Mousuf 25ml Newest 2,800 and row 20 Pikasso 100ml
    12,000. Website stock after: MOUSUF 50ML GENIE 58, Mousuf 25ml Newest 6,
    Pikasso 100ml 1 — all match Prokip.
- Daily Sales: the 6 orders (5 + follow-up `#5c42706b`) were created 25
  December 2026, so they appear on Daily Sales 25 December 2026, not 24 December.
- Still not created: Special goods row 1 (`Now Black 100ml`) stays on Special
  Goods alarm and has no website order.

## State after 24 December 2026 (Extra goods and Special goods)

- Two loose photos extracted and moved to their store `Archive/`:
  - `Extra goods/2026-12-24-sales.json` / `.csv` (1 row, written total 4,000)
    from `Extra goods/IMG-20261224-WA0040.jpg`.
  - `Special goods/2026-12-24-sales.json` / `.csv` (2 rows, written total 40,000)
    from `Special goods/IMG-20261224-WA0041.jpg`. CSVs rebuilt.
- Posted on 25 December 2026:
  - Extra Goods (Both Locations) invoice 1793 (4,000, Other, 1 line): row 1
    `Honey half litre` 4,000 as Filled honey 500ml (SKU 5604508, stock 2, list
    4,000). Source store is Tanke; invoice location Extra Goods.
  - Special Goods invoice 1794 (18,000, Other, 1 line): row 2 `Hayaati Black
    100ml` 18,000 as Hayaati Black 100ml (SKU 5824466, stock 2, list 20,000).
- Special Goods alarm on row 1 `Now Black 100ml` 22,000: Special Goods does not
  stock it (Rave Now black 100ml, SKU 5835455, zero stock); Unilorin has NOW
  BLACK 100ML (SKU 4298608, stock 1, list 25,000). Kept in
  `pending-prokip-sales.csv` with reason `Special Goods alarm`; not posted.
- Highest invoice seen: 1794 (Special Goods, 24 December, plain POS number).

## State after 24 December 2026 (24 December Tanke photos recorded)

- Three loose Tanke photos extracted and moved to `Tanke/Archive/`:
  - `Tanke/2026-12-24-sales.json` / `.csv` (7 rows, 8 units, written total
    30,800) from `Tanke/IMG-20261224-WA0042.jpg`.
  - `Tanke/2026-12-24-WA0043-sales.json` / `.csv` (24 rows, 24 units, written
    total 189,300) from `Tanke/IMG-20261224-WA0043.jpg`.
  - `Tanke/2026-12-24-WA0044-sales.json` / `.csv` (4 rows, 4 units, written
    total 28,500) from `Tanke/IMG-20261224-WA0044.jpg`.
- Posted on 24 December 2026, with all nine confirmed rows added on 25 December
  2026; every row of the three photos is now recorded:
  - Tanke invoice 1788 (30,800, Other, 7 lines): all WA0042 rows. Ready rows 1
    Oud Mood 50ml Zafaran 4,000 (SKU 4262565), 2 Khamrah black 30ml PA 5,700
    (Khamrah 30ml Myth Avenue, SKU 4402743), 3 Genie oil 5ml 1,000 (SKU
    4262426) and 7 Genie Sahiib black 25ml 4,700 (SAHEB GENIE 25ML, SKU 4269166).
    Confirmed rows added on 25 December: 4 Mousuf Wardi 4,200 (MOUSUF GENIE
    50ML, SKU 4285749), 5 Genie 6pm Red / 6pm Black 2 x 3,500 = 7,000 (Genie
    O clock, SKU 4334117) and 6 Genie Al Dar 4,200 (Al Dirghaam Genie 30ML, SKU
    4256625).
  - Tanke invoice 1789 (91,300, Other, 20 lines): all WA0043 Tanke rows. Ready
    rows posted 24 December; confirmed rows added 25 December: 1 Genie Mousuf
    Musk 4,200 (MOUSUF GENIE 50ML, SKU 4285749), 13 Sugar White 50ml 7,700
    (SUGER 50ML, SKU 4269195) and 14 Genie mosuf Remadi 25ml at the confirmed
    2,800 (Mousuf 25ml, SKU 4262496).
  - Extra Goods (Both Locations) invoice 1790 (98,000, Other, 4 lines): WA0043
    cross-location rows 15 Supremacy Collector Efunan 50ml 14,000 (Supremacy
    Efunaan 50ml, SKU 6220660), 22 Genie desert collection 40ml mist 800
    (Desert Genie Body Mist, SKU 6220672), 24 Genie exotic 25ml 3,200 (25ml
    Genie Exotic, SKU 5604548) and, added 25 December, 16 Supremacy Collectors
    Ext 100ml 80,000 (Supremacy By Afnan 100ml, SKU 5856097). Source location is
    Tanke; invoice location is Extra Goods.
  - Tanke invoice 1791 (11,500, Other, 3 lines): all WA0044 Tanke rows. Row 1
    Genie Bakkarat 25ml Satin oud 4,500 (Barakat Genie Collection 25Ml, SKU
    4256669) posted 24 December; confirmed rows added 25 December: 2 Jadow
    Surrati oil 6ml 3,000 (SURRATI 6MLS OIL, SKU 4269198) and 4 Genie Mousuf
    Aliya 50ml 4,000 (MOUSUF GENIE 50ML, SKU 4285749).
  - Extra Goods (Both Locations) invoice 1792 (17,000, Other, 1 line): Tanke
    photo WA0044 row 3 Mousuf Brown 100ml 17,000 (Mousuf 100ml Brown, SKU
    6220664); Tanke MOUSUF BROWN 100ML had zero stock.
- `pending-prokip-sales.csv` cleared of the 9 new rows; 7 remain.
- Website orders for the 24 December rows have not been posted yet.
- Highest invoice seen: 1792 (Extra Goods, 24 December, plain POS number).

## State after 23 December 2026 (23 December photos recorded)

- Two loose 23 December photos extracted and moved to their store `Archive/`:
  - `Tanke/2026-12-23-sales.json` / `.csv` (6 rows, 8 units, written total
    92,500) from `Tanke/IMG-20261223-WA0030.jpg`.
  - `Special goods/2026-12-23-sales.json` / `.csv` (1 row, written total
    25,000) from `Special goods/IMG-20261223-WA0029.jpg`.
- Posted on 23 December 2026:
  - Tanke invoice 1785 (21,000, Other, 4 lines): row 1 `Fantacy Club de Nuit
    50ml` as Fantacy Perfumes 55ml (SKU 6106913, list 6,500), row 2 `Genie oil
    5ml` 2 x 1,000 as Genie oil 5Ml (SKU 4262426), row 3 `Summer Scent 25ml`
    (Raml Gold / Asad) 2 x 4,500 as SUMMER SCENTS 25ML (SKU 4269197), row 5
    `Musk Bushra 24ml Naseem` 4,000 as Musk Bushra 24ml Naseem (SKU 4262516).
  - Extra Goods (Both Locations) invoice 1786 (71,500, Other, 2 lines): Tanke
    rows 4 `Reef 33` 68,000 as Reef 333 (SKU 6483606) and 6 `Olive Goat's milk
    soap` 3,500 as Goat Milk Soap (SKU 6397581). Source location is Tanke;
    invoice location is Extra Goods.
  - Special Goods invoice 1787 (25,000, Other): row 1 `Ameer Al oudh 100ml` as
    Ameerul Oud 100ml (SKU 5723816, list 32,000).
- Website orders posted on 23 December 2026:
  - Tanke website order #101c8785 (₦92,500, 6 lines, outlet tanke): all six
    rows of the Tanke photo; rows 1, 2, 3, 5 grade normal and rows 4, 6 grade
    extra. Stock after: Fantasy 23, Genie oil 118, Summer Scents 125, Reef 2,
    Musk Bushra 7, Goat Milk Soap 34.
  - Special goods website order #16b10a6d (₦25,000): row 1 at tanke special
    grade, stock 1 -> 0.
  - Website stock matches Prokip for all items except Musk Bushra 24ml Naseem:
    website tanke normal 7 vs Prokip Tanke 11 (4 short), website unilorin normal
    1 vs Prokip Unilorin 3 (2 short). Prokip stock history shows the cause:
    29 August 2026 purchases PO2026/0242 (+4 Tanke) and PO2026/0245
    (+2 Unilorin) were never recorded on the website (audit trail has only the
    2 June 2026 bulk import). On 23 December 2026 the user asked to add the
    missing restocks to the website: tanke 7 -> 11 (stock_adjustment reason
    "Restock from Prokip PO2026/0242 on 29 Aug 2026 (+4)") and unilorin 1 -> 3
    (reason "Restock from Prokip PO2026/0245 on 29 Aug 2026 (+2)"). Website
    stock now matches Prokip: tanke 11, unilorin 3.
- No pending rows from either photo; 7 remain in `pending-prokip-sales.csv`.
- Highest invoice seen: 1787 (23 December, plain POS number).

## State after 22 December 2026 (Extra goods and Special goods update)

- Both loose photos extracted in one pass and moved to their store `Archive/`:
  `Extra goods/2026-12-22-sales.json` (5 rows, written total 47,500) and
  `Special goods/2026-12-22-sales.json` (1 row, written total 20,000). CSVs
  rebuilt; 79 records, 79 CSVs.
- Posted on 23 December 2026:
  - Extra Goods (Both Locations) invoice 1782 (47,500, Other), rows 1-5 at the
    written amounts: Arabiyat Car Diffuser 2 x 4,000 (SKU 5876695, list 5,500),
    Zabeeb small 2 x 1,500 (SKU 5604504), Nedens Diffuser 2 x 7,000
    (SKU 5604534, list 6,500), Salah Wrist Watch 1 x 20,000 (SKU 6764876) and
    Stick Car Diffusers 1 x 2,500 (SKU 5856091, list 3,000).
  - Special Goods invoice 1783 (20,000, Other): row 1 Oud Al Layl Gift Set
    1 x 20,000 (SKU 5723784, list 18,000), Special Goods only, no alarm.
- No pending rows from either photo; 8 total remain in `pending-prokip-sales.csv`.
- Highest invoice seen: 1783 (Special Goods, 22 December, plain POS number).

## State after 22 December 2026 (Tanke update)

- Loose Tanke photo from 22 December 2026 extracted and moved to `Tanke/Archive/`:
  `Tanke/2026-12-22-sales.json` (5 rows, written total 109,000), CSV rebuilt.
  77 records, 77 CSVs.
- Posted on 22 December 2026:
  - Tanke invoice 1780 (7,500, Other): rows 2 and 5. Row 5 `Riggs Terra 250ml
    body spray` 3,500 as RIGGS SPRAY LATEST (SKU 4269158, stock 64, list 5,000)
    posted first; row 2 `Genie Bakkarat 25ml` 4,000 added after the user
    confirmed it is Tanke Barakat Genie Collection 25Ml (SKU 4256669, stock 30,
    list 3,500).
  - Extra Goods (Both Locations) invoice 1781 (98,000, Other): Tanke rows 1 and
    3 recorded cross-location after user confirmation. Row 1 `Summer oud 63 A.A`
    at confirmed 85,000 as Summer oud 100ml (SKU 6483832, stock 1, list 80,000);
    row 3 `Supremacy Desaint 50ml` at written 13,000 as Desert Supremacy 50ml
    (SKU 6220680, stock 1, list 10,000). Source location is Tanke; invoice
    location is Extra Goods.
- 1 new Tanke row pending, 8 total in `pending-prokip-sales.csv`:
  - Tanke 22 December row 4 `Original spray 250ml` 3,500 kept pending by the
    user on 22 December 2026: no Original spray listing in Tanke or Extra Goods;
    Unilorin ORIGINAL SPRAY (SKU 4298618) has zero stock. Existing invoice for
    this photo is Tanke 1780.
- Highest invoice seen: 1781 (Extra Goods, 22 December, plain POS number).

## State after 23 December 2026 (website backlog cleared)

- User confirmed on 23 December 2026 that Leen, Hayaati Al Maleky, Asad Bourbon,
  Now Pink, Azhar Naseem 24ml and Mufaddal 24ml are all on the website and
  should be restocked at the required Tanke grade and recorded.
- Website stock set to Prokip current + unposted sales: Leen tanke special
  created 2; Hayaati tanke special 0→1; Asad tanke special 0→2; Now Pink tanke
  special 0→2; Azhar Nazeem 24Ml new tanke normal 0→8; Mufaddal tanke normal
  0→8 and Unilorin normal 0→4.
- Posted 9 orders for the last 10 rows, total ₦280,500:
  - `Leen Lattafa 100ML` `#a9f8d8b8` ₦52,000 (Special goods 9 Dec r1) and
    `#3277c531` ₦52,500 (Special goods 21 Dec r1).
  - `HAYAATI BLUE AL- MALEKY 100ML` `#bc59e3d0` ₦17,500 (Special goods 9 Dec r3).
  - `Asad Bourbon 100ML` `#6b319f26` 2 x ₦28,500 = ₦57,000 (Special goods 17 Dec
    r2 and r7).
  - `NOW WOMEN PINK 100ML` `#a582f67e` 2 x ₦21,000 = ₦42,000 (Special goods
    17 Dec r5).
  - `Azhar Nazeem 24Ml new` `#2bfa6243` 5 x ₦4,000 = ₦20,000 (Tanke 4 Dec r6),
    `#7ba1b6be` ₦4,000 (5 Dec r3) and `#97cbd26a` 2 x ₦3,750 = ₦7,500 (20 Dec r6).
  - `Mufaddal Naseem 24ml` `#1f2fd0e0` 7 x ₦4,000 = ₦28,000 (Tanke 4 Dec r7).
- Final stock matches Prokip: Leen special 0, Hayaati special 0, Asad special 0,
  Now Pink special 0, Azhar tanke normal 0, Mufaddal tanke normal 1 and
  Unilorin normal 4.
- Blocked list is now empty (0 rows, ₦0). Across the 23 December passes, all 41
  backlog rows were cleared for ₦753,100 in 38 orders.

## State after 23 December 2026 (backlog: Musammam, Avanti Velvet and Club de Nuit)

- User confirmed on 23 December 2026 that these follow the Prokip invoice
  location into normal grade: Musammam Black 100ml Tanke and Unilorin, Avanti
  Velvet Tanke, and Club de Nuit 105ml Unilorin (website name `Club de nuit
  105ml black`).
- Prokip stock checked: Musammam Black Tanke 0 and Unilorin 0; Avanti Velvet
  Tanke 0; Club de Nuit Unilorin 0.
- Website inventory set to Prokip current + unposted sale: `Musammam Black 100ml`
  created Tanke normal 1 and set Unilorin normal 0→1; `AVANTI VELVET 100ML`
  created Tanke normal 1; `Club de nuit 105ml black` created Unilorin normal 1.
- Posted 4 orders for 4 rows, total ₦167,000:
  - `Musammam Black 100ml` `#0d6549fa` ₦58,000 (Tanke 12 Dec r6) and
    `#077530ed` ₦46,000 (Unilorin 21 Dec r2).
  - `AVANTI VELVET 100ML` `#bb6c1310` ₦13,000 (Tanke 21 Dec r5).
  - `Club de nuit 105ml black` `#2c018c67` ₦50,000 (Unilorin 20 Dec r2).
- Final website normal stock is 0 for all four, matching Prokip.
- Blocked list now 10 rows (₦280,500). Across the 23 December passes, 31
  backlog rows have been cleared for ₦472,600 in 29 orders.
- `alfawzaan_website_record.py stock` now creates a missing outlet/grade
  inventory row as well as updating an existing one. Added the reusable skill
  `prokip-website-backlog` at `/root/.agents/skills/prokip-website-backlog`.

## State after 23 December 2026 (backlog: Maahir, Avanti and Oud Mood fixed)

- User confirmed on 23 December 2026: the Maahir row is a naming issue (Unilorin
  sheet, Unilorin Prokip); Avanti Black and Avanti for him are the same product,
  listed on the website as `Avanti Black 100ml`; Oud Mood 100ml is a Tanke
  normal-grade sale.
- Prokip stock checked before restocking: `MAAHIR SILVER NEW` Unilorin 0,
  `Avanti for him` Tanke 0, `OUD MOOD 100ML` Tanke 0.
- Website stock set to Prokip current + unposted sales: `Maahir Silver Legacy
  Lattafa 100ML` Unilorin normal 0→1; `Avanti Black 100ml` Tanke normal 0→3;
  `OUD MOOD 100ML` Tanke normal 0→1.
- Posted 4 orders for 5 rows, total ₦98,000:
  - `Maahir Silver Legacy Lattafa 100ML` `#52a1413e` ₦31,000 (Unilorin 8 Dec r4).
  - `Avanti Black 100ml` `#cb570374` ₦14,000 + ₦15,000 = ₦29,000 (Tanke 14 Dec
    r3 and r7; both Prokip lines use `Avanti for him`, SKU 4256653).
  - `Avanti Black 100ml` `#d81e5fc4` ₦13,000 (Tanke 21 Dec r4).
  - `OUD MOOD 100ML` `#6f1b0756` ₦25,000 (Tanke 15 Dec r1).
- Final website stock is 0 for all three, matching Prokip.
- Blocked list now 14 rows (₦447,500). Across the 23 December passes, 27
  backlog rows have been cleared for ₦305,600 in 25 orders.

## State after 23 December 2026 (backlog: 8 more rows cleared)

- User confirmed on 23 December 2026: Nivea Men spray = website
  `NIVEA SPRAYS A`; Lasgidi pistachio/gelato crush = `Lasgidi Mist Newest`.
  Azhar Naseem, Khamrah Mira and Needens 525 were to be added as their own
  website products at the Prokip restock quantity before posting.
- Uploaded three website products:
  `AZHAR NASEEM 24ML` (`b0a95c4e…`, Naseem Oils, ₦5,000, Unilorin normal 4),
  `Khamrah Mira 100ml` (`638fbd01…`, 100MLs, ₦45,000, Tanke special 2) and
  `Neden Diffuser 525ml Big` (`609ec147…`, Home Fragrance, ₦20,000, Tanke extra 8).
- Synced `Lasgidi Mist Newest` Unilorin normal 12→32 (Prokip 30 + unposted 2).
- Posted 7 orders for 8 rows, total ₦90,300:
  - `NIVEA SPRAYS A` `#ee4812af` 2 x ₦5,000 = ₦10,000 (Tanke 9 Dec r5).
  - `Lasgidi Mist Newest` `#b3299b02` 2 x ₦1,650 = ₦3,300 (Unilorin 19 Dec
    r1-2).
  - `AZHAR NASEEM 24ML` `#03972085` ₦5,000 (Unilorin 4 Dec r9) and
    `#dfcce6df` ₦4,000 (Unilorin 17 Dec r1).
  - `Khamrah Mira 100ml` `#53455162` ₦40,000 (Special goods 18 Dec r1).
  - `Neden Diffuser 525ml Big` `#77c26526` ₦20,000 (Tanke 9 Dec r7).
  - `Victory 100ml` `#d780c19d` ₦8,000 (Tanke 9 Dec r12), using the listing
    uploaded in the previous pass; stock synced 0→1 then sold to 0.
- Final website stock matches Prokip: Nivea 8, Lasgidi 30, AZHAR NASEEM 2,
  Khamrah Mira 1, Neden 525 7, Victory 0.
- Blocked list now 19 rows (₦545,500). Across both 23 December passes, 22
  backlog rows were cleared for ₦207,600 in 21 orders.

## State after 23 December 2026 (backlog: 14 more rows cleared)

- Added `stock SPEC [--yes]` to `alfawzaan_website_record.py`: sets an existing
  outlet/grade inventory row to a target quantity and writes `stock_adjustments`
  plus an ARCHIVE `ADJUSTMENT` audit row. Used `Prokip current + unposted
  backlog quantity`, so website stock ends equal to Prokip after posting.
- Uploaded six missing MASTER products at the written price:
  `Sublime Water 24ml` (`c39cab9c…`, Naseem Oils, ₦4,000, Tanke normal 2),
  `Genie Munjul 50ml` (`00720d9a…`, 50MLs, ₦4,300, Tanke normal 8 + Unilorin
  normal 4), `Afrika 100ml` (`378bd584…`, ₦10,000, Tanke normal 2),
  `Noor Iman 100ml` (`09436cb9…`, ₦10,000, Tanke normal 2), `Imagination Spray`
  (`3b8f4ffd…`, Body Sprays, ₦3,200, Tanke normal 4) and `Victory 100ml`
  (`d5d27109…`, ₦8,000, Tanke normal 2 + Unilorin normal 1).
- Synced six existing inventory rows before posting: TESORI 100ML tanke normal
  0→2, Najdia Intense 100ml tanke special 0→2, Dani Naseem 24ml tanke normal
  1→9, Dn hill tanke extra 0→3, and Desert Genie Body Mist moved 1 unit
  (Unilorin extra 26→25, Tanke extra 0→1).
- Posted 14 website orders, total ₦117,300 (Tanke 12 orders ₦105,000; Unilorin
  2 orders ₦12,300), all paid/verified on 23 December 2026 and grouped on
  Daily Sales 23 December 2026:
  - Tanke: Sublime Water 24ml `#d5ef70bf` ₦4,000 (3 Dec r3); Genie Munjul
    50ml `#7f93ef3a` ₦4,300 (6 Dec r1); Afrika 100ml `#6bca274c` ₦10,000
    (9 Dec WA0001 r2); Victory 100ml `#fd9bac70` ₦8,000 (9 Dec r1); Noor Iman
    100ml `#13d6c2c3` ₦10,000 (12 Dec WA0002 r1); Imagination Spray
    `#aad0c8f3` ₦3,200 (12 Dec r4); Victory 100ml `#64812e73` ₦8,000
    (13 Dec r1); TESORI 100ML `#7ddb48dd` ₦8,000 (14 Dec r6); Najdia Intense
    100ml `#1d9324af` ₦17,000 (Special goods 16 Dec r2); Dani Naseem 24ml
    `#58a7d698` 4 x ₦4,000 = ₦16,000 (16 Dec r5); Dn hill `#18d4de73`
    ₦15,000 (17 Dec r7); Desert Genie Body Mist `#8ac0e58b` ₦1,500 (20 Dec r1).
  - Unilorin: Genie Munjul 50ml `#c547bfe0` ₦4,300 (15 Dec r3); Victory 100ml
    `#7a07a6a5` ₦8,000 (15 Dec r4).
- Website stock after posting matches Prokip for every item: Sublime 1, Munjul
  7/3, Afrika 1, Noor Iman 1, Imagination 3, Victory 0/0, Tesori tanke normal 1,
  Najdia tanke special 1, Dani tanke normal 5, Dn hill extra 2, Desert Genie 25
  total.
- `website-missing-sales-dec1-22-2026.csv` updated for the 14 rows; blocked
  list now 27 rows (₦635,800). Remaining blockers: mapping variants (Nivea A/B,
  Azhar/AFZAL, Khamrah Waha/Mira, Lasgidi, Nedens 525, Club de Nuit 105), no
  stock, and wrong grade/location rows.

## State after 23 December 2026 (website backlog 1-22 December posted)

- Posted 156 of 197 ready backlog website rows for 1-22 Dec 2026 in 49 paid/verified
  website orders via `alfawzaan_website_record.py post SPEC --yes`:
  - 34 Tanke orders ₦1,105,500 and 15 Unilorin orders ₦320,796; total ₦1,426,296.
  - Every line uses the handwritten amount and the target outlet/grade:
    normal → selling store; extra → Tanke extra (Unilorin extra for the listed
    Unilorin extra rows); special → Tanke special.
  - All 49 orders created 23 Dec 2026 (10:47–11:11 UTC), so Daily Sales shows
    them on **23 December 2026**; the handwritten sale dates are in the order
    notes and each row's `website_order` in the source JSON/CSV.
  - Website stock deducted for each line; totals/items verified against the
    manifest `/tmp/opencode/backlog_post_results.json`.
- Existing website order `3c6f40e2` (created 22 Dec, 43,000) linked to Tanke
  21 Dec row 1 Khamra 100 ml in `Tanke/2026-12-21-sales.json`.
- 41 blocked rows (₦753,100) remain unposted:
  - 18 missing website listing/mapping ₦200,100 (Sublime Water, Azhar Naseem 24ml,
    Munjool Genie 50ml, Afrika 100ml, Victory 100ml/Elixir, Nivea Spray B,
    Neden Diffuser 525ml Big, Noor Iman 100ml, Imagination Spray, Genie Munjul
    50ml, Khamrah Mira 100ml, Lasgidi Vanilla Crush Mist, Club de Nuit Intense
    Man 105ml).
  - 4 no website inventory row at required outlet/grade ₦175,500 (Leen Lattafa
    100ML special ×2, Musammam Black 100ml tanke normal, Avanti Velvet 100ml
    tanke normal).
  - 19 insufficient website stock ₦377,500 (Azhar Nazeem 24Ml new ×8, Mufaddal
    Naseem 24ml ×7, Maahir Silver Legacy, Hayaati Al Maleky special, Avanti for
    him/Avanti Black, Tesori 100ml, OUD MOOD 100ml, Najdia Intense special,
    Dani Naseem 24ml ×4 (site 2), Asad Bourbon special ×2, Now pink special ×2,
    Dn hill extra, Desert Genie extra after earlier rows, Musammam Black
    Unilorin).
  - Detail list: `website-backlog-blocked-dec1-22-2026.csv`.
- 1 pending row excluded: Tanke 14 Dec row 5 Air freshener ₦1,000.
- Audit CSV `website-missing-sales-dec1-22-2026.csv` updated with
  `website_status`/`website_order_ref`/`website_order_id`/outlet/grade/unit
  price/daily-sales date columns for all 156 posted rows.

## State after 23 December 2026 (Salah Wrist Watch website aligned)

- Uploaded product `Salah Wrist Watch` (id c53f3e3f-d41d-42a0-9484-6702b8e20f9a)
  Tanke extra stock set to 21 (matching Prokip PO2026/0284 +21), then the four
  prior sales recorded on the website at 1 x 20,000 each (grade extra, outlet tanke):
  - 8 Dec row 4 (Prokip INV-1715): Order #cf5d60a9
  - 9 Dec row 6 (Prokip INV-1716): Order #b990bda6
  - 16 Dec row 1 (Prokip INV-1747): Order #1b859778
  - 22 Dec row 4 (Prokip invoice 1782): Order #169a7e42
- Website Tanke extra stock now **17**, matching Prokip 17.
- All four orders appear on Daily Sales 23 Dec 2026 (order created date).
- Extraction JSON/CSV updated for the four dates; pending list has no Salah entry.
- Note: INV-1715/1716/1747 Prokip invoices are dated 8/9/16 Dec 2026; the website
  orders were created 23 Dec 2026.

## State after 23 December 2026 (Salah Wrist Watch website upload)

- Prokip Extra Goods `Salah Wrist Watch` (SKU 6764876) stock ledger: purchase
  PO2026/0284 +21 (10 Dec 2026), 4 sold; current stock 17.
- Uploaded website product `Salah Wrist Watch` (id c53f3e3f-d41d-42a0-9484-6702b8e20f9a,
  Accessories, ₦20,000) via direct Supabase route with Tanke extra stock 17.
- Extra goods 22 Dec row 4 sale (1 x 20,000 written) still not created as a
  website order; awaiting confirmation.

## State after 23 December 2026 (Extra goods and Special goods 22 December website)

- Recorded through the direct Supabase route (`alfawzaan_website_record.py`):
  - Extra goods 22 Dec rows 1, 2, 3, 5 as website order `8e1c62a6`
    (outlet tanke, status paid, total 27,500): Arabiyat Car Diffuser 2 x
    4,000 extra, Zabeeb small 2 x 1,500 extra, Nedens Diffuser 2 x 7,000
    extra, Stick Car Diffusers 1 x 2,500 extra. Website Tanke extra stock:
    28->26, 18->16, 15->13, 34->33.
  - Special goods 22 Dec row 1 as website order `6a38f3cf` (outlet tanke,
    status paid, total 20,000): Oud Al Layl Gift Set 1 x 20,000 grade special.
    Website Tanke special stock 2->1.
  - Daily Sales places both on 23 December 2026 (order created date).
- Not created: Extra goods 22 Dec row 4 `Salah Wrist Watch` 20,000; no MASTER
  product on the website.
- `Extra goods/2026-12-22-sales.json`/`.csv` and
  `Special goods/2026-12-22-sales.json`/`.csv` updated.

## State after 23 December 2026 (Unilorin prayer mat recorded)

- User confirmed on 23 December 2026 that Unilorin 21 December row 4
  `Thanks Giving Home prayer Mat 120cm` 14K is Prokip `Velvet prayer mat`
  (Extra Goods SKU 5604512, stock 11, list 10,000).
- Posted in Extra Goods (Both Locations) invoice 1784 (14,000, Bank Transfer)
  dated 2026-12-21 with the written 14,000. Source location is Unilorin;
  invoice location is Extra Goods. Unilorin invoice 1779 still holds rows 1-3.
- `Unilorin/2026-12-21-sales.json`/`.csv` updated, pending entry removed from
  `pending-prokip-sales.csv`. CSVs rebuilt.

## State after 23 December 2026 (Summer oud website order)

- Created storefront order `04a4bce0` (Order #04a4bce0) for Tanke 22 Dec
  row 1, outlet `tanke`, Summer oud 100ml 1 x 85,000. Verified in admin
  Orders with grade `extra` at the written 85,000; status `paid` at
  2026-12-23T05:14:59Z. Website Tanke extra stock 1 -> 0.
- Daily Sales places it on 23 December 2026 (order created date), not 22 Dec.
- `Tanke/2026-12-22-sales.json`/`.csv` updated with the order reference.
  Only row 4 Original spray 250ml remains uncreated.

## State after 23 December 2026 (Summer oud website product upload)

- Prokip stock history for `Summer oud 100ml` (SKU 6483832, Extra Goods):
  one purchase +1 on 09 Oct 2026 (PO2026/0257, AbdurRahman), sold -1 on
  22 Dec 2026 (INV-1781), current stock 0.
- Uploaded the missing website product via admin **NEW PRODUCT** on
  23 Dec 2026: `Summer oud 100ml`, category 100MLs, global price 85,000,
  Tanke extra stock 1. Website product id `ce6a76a6-53b0-42b2-9ad7-6c6698eeb95f`.
- `Tanke/2026-12-22-sales.json`/`.csv` updated with the upload reference.
  The website order for 22 Dec row 1 has not been created yet.

## State after 23 December 2026 (Tanke 22 December website update)

- Created one storefront order for Tanke 22 December rows 2, 3 and 5 and
  verified it on the admin Orders page at the written amounts:
  - Order `10296df7` (Order #10296df7), outlet `tanke`, total 20,500, status
    `paid`/verified on 23 December 2026: row 2 Barakat Genie Collection 25Ml
    1 x 4,000 grade `normal`; row 3 Desert Supremacy 50ML 1 x 13,000 grade
    `extra`; row 5 RIGGS SPRAY LATEST 1 x 3,500 grade `normal`.
  - Stock after verification in website inventory: Barakat Genie normal 29
    (Tanke), Desert Supremacy extra 1 (Tanke), RIGGS SPRAY LATEST normal 68
    (Tanke).
  - Daily Sales places the verified order on 23 December 2026 (3 items,
    20,500, Tanke), because Daily Sales groups by website order created date,
    not the handwritten 22 December date. PDF saved at
    `/root/prokip/.playwright-mcp/alfawzaan-daily-sales-20261223-both.pdf`.
- Not created as website orders:
  - Row 1 Summer oud 100ml 85,000: no Summer oud listing exists on the
    website (the only Summer product is SUMMER SCENTS 25ML; Oud and Roses at
    85,000 is Prokip Oud and Roses 100ml SKU 6483623, a different item from
    Summer oud 100ml SKU 6483832). Left uncreated; needs a website product or
    user confirmation.
  - Row 4 Original spray 250ml 3,500: still pending in Prokip; website
    ORIGINAL SPRAY has no Tanke or Unilorin stock.
- Website workflow rules added at `.opencode/alfawzaan-website.md` and loaded
  from `.opencode/opencode.jsonc`. The admin Record New Sale form remains a
  nonfunctional stub.
- `Tanke/2026-12-22-sales.json`/`.csv` now include the website order refs.

## State after 22 December 2026 (Unilorin update)

- Loose Unilorin photo from 21 December extracted and moved to `Unilorin/Archive/`:
  `Unilorin/2026-12-21-sales.json` (4 rows), CSV rebuilt. 74 records, 76 CSVs.
- Posted on 22 December 2026:
  - Unilorin invoice 1779 (92,500, Bank Transfer): Unilorin 21 December rows 1-3:
    `Daliya Naseem oil 24ml` 4,500 as DALIYA 24ML NASEEM (SKU 4298480),
    `Musammam Black ... 100ml` 46,000 as Musammam Black 100ml (SKU 6724833),
    `Ishq Al Shuyukh 100ml` (Gold Lattafa) 42,000 as ISHQ SHUYUUKH
    (SKU 4298549). Transfer column MP marks, Cash crossed out, so Bank Transfer.
- 1 new Unilorin row pending, 7 total in `pending-prokip-sales.csv`:
  - Unilorin 21 December row 4 `Thanks Giving Home prayer Mat 120cm` 14K
    (14,000): Unilorin BIG PRAYER MAT (SKU 4298448) has zero stock; Extra Goods
    prayer mats differ in name/price. Existing invoice for the photo is 1779.
- Highest invoice seen: 1779 (21 December, plain POS number).

## State after 22 December 2026

- Both loose photos from 21 December are extracted and moved to their store
  `Archive/` folders: `Tanke/2026-12-21-sales.json` (7 rows) and
  `Special goods/2026-12-21-sales.json` (1 row), CSVs rebuilt. 73 records, 75 CSVs.
- Posted on 22 December 2026:
  - Special Goods invoice 1777 (52,500, Other): Special goods 21 December row 1
    `Leen 100ml lattafa` as Leen 100ml (SKU 6724821, list 55,000), written amount
    kept. Special Goods only, no alarm.
  - Tanke invoice 1778 (99,800, Other): Tanke 21 December all rows 1-7.
    Rows 3-7 posted first: RIGGS SPRAY LATEST 4,000 (SKU 4269158), Avanti for
    him 13,000 (SKU 4256653, approved alias), Avanti Velvet 13,000
    (SKU 4262551), Avanti Red 100ml 13,000 (SKU 6219521, row 6 written Avanti
    For Her with red above; possible, stated in the note and question, posted on
    the Red listing), Temptation 100ml 3,800 (SKU 5867945, list 6,000).
    Rows 1-2 added on 22 December 2026 after user confirmation: row 1
    `Khamrah Black 100ml` as Tanke Khamra 100ml (SKU 4262457, list 35,000) at
    the confirmed 43,000 (photo amount corrected from tentative 3,000); row 2
    `Kaly Yum marshmallow 50ml` (Genie) as Tanke Kaly 50ml perfume
    (SKU 4262455, list 12,000) at the written 10,000.
- No pending rows from 21 December; 6 total remain in `pending-prokip-sales.csv`.
- Highest invoice seen: 1778 (21 December, plain POS number).

## State after 21 December 2026

- All six loose photos from 19-21 December are extracted and moved to their
  store `Archive/` folders: `Tanke/2026-12-20-sales.json`,
  `Unilorin/2026-12-19-sales.json`, `Unilorin/2026-12-20-sales.json`,
  `Extra goods/2026-12-19-sales.json`, `Extra goods/2026-12-20-sales.json`,
  `Special goods/2026-12-20-sales.json` (plus CSVs rebuilt). 71 records, 71 CSVs.
- Posted on 22 December 2026:
  - Extra Goods invoice 1767 (1,800, Bank Transfer): Unilorin 19 December row 3
    `genie desert body mist 40ml x2` as 2 x 900 Desert Genie Body Mist (SKU 6220672),
    cross-location from the Unilorin photo.
  - Unilorin invoice 1771 (3,300, Bank Transfer): Unilorin 19 December rows 1-2
    `lasgidi pistachio crush` and `gelato crush`; the user confirmed the diagonal
    price 3,300 covers both rows and split equally, 1,650 each, recorded on
    LASGIDI VANILLA CRUSH MIST (SKU 4298551, list 2,000).
  - Unilorin invoice 1768 (81,600, Bank Transfer): 20 December rows 1-3,
    Badee al oud Hnour and Glory 29,000 (user confirmed `Badee Al oud white 100ml`
    is Honour and Glory, SKU 5457237), Club de nuit Intense man 105ml (SKU 6513273)
    50,000 and STORM ELIXIR SPRAY (SKU 4298690) 2,600.
  - Extra Goods invoice 1769 (1,800, Bank Transfer): Unilorin 20 December row 4
    `Genie body mist Dessert collection 40ml x2` as 2 x 900 Desert Genie Body Mist.
  - Tanke invoice 1770 (17,500, Other): 20 December rows 2-6, Club de nuit Spray
    (SKU 6219476) 4,000 (user confirmed `Club de Nuit men Spray` is Club de nuit
    Spray), Lattafa 200ml Spray Latest 4,000, TAYYIBA 8ML 1,000, Candy 8Ml Nazeem
    1,000 and Azhar Nazeem 24Ml new 2 x 3,750 = 7,500.
  - Extra Goods invoice 1772 (1,500, Cash): Tanke 20 December row 1
    `Desert body mist` as Desert Genie Body Mist (SKU 6220672), cross-location;
    user confirmed it is the same Genie desert item.
  - Extra Goods invoice 1773 (2,000, Cash): Extra goods 20 December `Car diffuser`
    as Stick Car Diffusers (SKU 5856091, list 3,000); user confirmed.
  - Special Goods invoice 1774 (66,000, Other): Special goods 20 December rows 1-2
    `Ameer al oudh` as Ameerul Oud 100ml (SKU 5723816, list 32,000); user confirmed
    Ameer Al Oud is 100ml. Special Goods only, no alarm.
- 1 new row pending, 6 total in `pending-prokip-sales.csv`:
  - Extra goods 19 December row 1 `nigob 3 layers` 11,000 kept pending by the user.
- Highest invoice seen: 1774 (20 December, plain POS number).

## State after 19 December 2026

- Photos and records from 1 to 19 December 2026 for all four stores. Every photo
  is extracted and sits in its store `Archive/` folder, also the photos that
  still carry pending rows: 66 photos, 65 records, 65 CSVs (Tanke 22 + 1
  replacement photo, Unilorin 19, Special goods 13, Extra goods 11).
- 5 rows still pending, see `pending-prokip-sales.csv`:
  - Tanke 14 December row 5 `Air freshener` at 1,000: kept pending by the user;
    its money still sits on INV-1736 as a second AER line and that line must come
    off the invoice or be corrected.
  - Tanke 15 December row 3 `Philos Pura 100ml` at 16,000: Tanke SKU 4767540
    has zero stock.
  - Tanke 8 December row 6 Rayan, Unilorin 8 December row 2 Be Sugar 6 ml,
    Unilorin 11 December row 5 Zamzam Almas 6 ml: wait for stock.
- On 21 December 2026 the user confirmed Tanke 16 December row 9 `Oud mood 50ml
  Zafaran` 6,000 is the Tanke OUD MOOD 50ML listing (SKU 4262565) and it was
  added to INV-1744 (now 58,000, 7 lines).
- The 19 December photos were posted on 19 December 2026:
  - Tanke photo IMG-20261219-WA0005.jpg: row 1 `Nedens reed diffuser 110ml` 6,000
    cross-location on Extra Goods invoice 1763 (Nedens Diffuser, SKU 5604534,
    stock 37) because Tanke Nedens listings have zero stock. Rows 2-4 were
    confirmed by the user on 19 December 2026 and posted together on Tanke
    invoice 1766 (16,500, Other): row 2 `Dolce Anti-perspirant spray` 5,000 as
    Dove Spray (SKU 5867954), row 3 `Hawas Ice 50ml` 6,000 as Hawas 50ml
    (SKU 6219449), row 4 `Fragrance deal my man 50ml` 5,500 as My man Mini
    (SKU 6106914). The written amounts were kept.
  - Tanke photo IMG-20261219-WA0006.jpg (previously filed under Extra goods,
    moved to Tanke Archive on 21 December 2026): rows 2 `freeze`
    40,000, 4 `Pencil perfume` 1,500, 5 `Naseem Bushra 24ml` 2 x 4,000 = 8,000
    and, after user confirmation, row 1 `Ameer al oudh 50ml (intense oud)` 5,500
    as Tanke Ameer al Oud 50ml (SKU 4751227) on Tanke invoice 1764 (now 55,000,
    Other); row 3 `Oud & Roses` 65,000 on Extra Goods invoice 1765
    (Oud and Roses 100ml, SKU 6483623) since Tanke has no listing. Record moved
    to `Tanke/2026-12-19-WA0006-sales.json`/`.csv`.
- Highest invoice seen: 1766 (19 December, plain POS number).

## State after 18 December 2026

- Photos and records from 1 to 18 December 2026 for all four stores. Every photo
  is extracted and sits in its store `Archive/` folder, also the photos that
  still carry pending rows: 64 photos, 63 records, 63 CSVs (Tanke 20 + 1
  replacement photo, Unilorin 19, Special goods 13, Extra goods 11).
- 5 rows still pending, see `pending-prokip-sales.csv`:
  - Tanke 14 December row 5 `Air freshener` at 1,000: kept pending by the user;
    its money still sits on INV-1736 as a second AER line and that line must come
    off the invoice or be corrected.
  - Tanke 15 December row 3 `Philos Pura 100ml` at 16,000: Tanke SKU 4767540
    has zero stock.
  - Tanke 8 December row 6 Rayan, Unilorin 8 December row 2 Be Sugar 6 ml,
    Unilorin 11 December row 5 Zamzam Almas 6 ml: wait for stock.
- On 21 December 2026 the user confirmed Tanke 16 December row 9 `Oud mood 50ml
  Zafaran` 6,000 is the Tanke OUD MOOD 50ML listing (SKU 4262565) and it was
  added to INV-1744 (now 58,000, 7 lines).
- The Special Goods alarm of 13 December stays on its row but is settled in Prokip:
  the user confirmed it is a Tanke sale and INV-1731 stands. Only the physical
  Special goods sheet still needs a correction.
- Highest invoice seen: 1762 (18 December, plain POS number, posted 19 December 2026). The 18 December
  photos were posted on 18 and 19 December 2026:
  - Tanke photo IMG-20261218-WA0003.jpg: rows 1, 3 and 5 on Tanke invoice 1756
    (17,700, Other) — Dove Spray 2 x 4,000, Khamrah 30ml Myth Avenue 5,700,
    MOUSUF GENIE 50ML 4,000. Row 2 `Genie desert collection 40ml mist` 5 x 800
    cross-location on Extra Goods invoice 1757 (4,000, Other, Desert Genie Body
    Mist). Row 4 `Al faris Gift set Black` 20,000 was confirmed by the user as a
    Special Goods sale written on the Tanke sheet by mistake; posted in Special
    Goods invoice 1761 (ALFARES GIFT SET, Other) and the alarm stays on the row.
  - Extra goods photo IMG-20261218-WA0001.jpg (Tanke): row 1 `Honey in bottle`
    1,000 was confirmed by the user as Tanke `Al burj Honey small`; posted on
    Tanke invoice 1760 (Cash) after deleting the earlier Extra Goods invoice
    1758 (Filled honey smallest size).
  - Special goods photo IMG-20261218-WA0002.jpg: row 1 `Khamrah Mira lattafa`
    100ml 40,000 on Special Goods invoice 1759 (Other, Khamrah Mira 100ml).
  - Unilorin photo IMG-20261218-WA0004.jpg: all 7 rows posted on 19 December
    2026 on Unilorin invoice 1762 (37,300, Bank Transfer) at the written
    amounts. User confirmations: row 1 `Tusk Another 31` → TUSK PERFUME 100ML
    at 15,000 (list 12,000); row 2 `Deniyah Naseem 24ml` → DALIYA 24ML NASEEM
    at 5,000; row 7 `Genie mosuf oil Small 5ml` → GENIE OIL at 1,000 (list
    1,200); the Transfer column annotations (`20K` across rows 1-2, diagonal
    `Helen / 3000` across rows 5-6) were confirmed not to affect the distinct
    written row prices and are kept only as margin notes. Rows 3, 4 and 5 use
    the generic listings BE SUGAR 24ML NASEEM (5,500), RIGGS SPRAY (4,000) and
    CONFETTI SPRAY (3,300); row 6 is MY WAY IMPERIO NEW at 3,500.
  The 17 December photos were posted on 17 December 2026:
  - Tanke photo IMG-20261217-WA0008.jpg: ready rows 1, 3, 4, 5, 6, 8, 9, 10 on
    Tanke INV-1749 (31,600, Other). Row 2 `Genie Club luxe Man 25ml` was added
    on 18 December 2026 as Genie Club De Nuit 25ml at 5,500 after the user
    confirmed Club luxe is Genie Club De Nuit, raising INV-1749 to 37,100. Row 7
    `D'nill Almas oil 100ml` was posted under Extra Goods on INV-1755 (15,000)
    after the user confirmed it is Dn hill in Extra Goods.
  - Extra goods photo IMG-20261217-WA0006.jpg (Tanke): both Zabeeb rows on Extra
    Goods INV-1750 (4,000, Other).
  - Special goods photo IMG-20261217-WA0007.jpg: all 7 rows (12 units) on Special
    Goods INV-1751 (337,000, Other).
  - Unilorin photo IMG-20261217-WA0009.jpg: rows 1-5 on Unilorin INV-1752
    (21,000, Bank Transfer).
  - Unilorin photo IMG-20261217-WA0010.jpg: row 6 `party time` cross-location to
    Extra Goods INV-1753 at 5,000 (Bank Transfer) and row 9 `Genie mist
    pistachio 40ml` added there as Desert Genie Body Mist at 900 after user
    confirmation (INV-1753 now 5,900). Rows 7 (`pencil perfume 35ml x4`) and 8
    (`Ladystorm daily intimate vanilla 150ml`) share one written 6,000 payment;
    the user confirmed on 18 December 2026 the split: row 8 as LADY'S STORM
    INTIMATE SPRAY at 2,500 and row 7 at 874 each = 3,496, so Unilorin INV-1754
    is 5,996 (4 short of the written 6,000).
  The 16 December photos were posted on 16 December 2026: Tanke INV-1744
  (52,000) and Extra Goods INV-1745 (33,500), Special Goods INV-1746 (34,500),
  Extra Goods INV-1747 (24,500), Unilorin INV-1748 (5,000). The 15 December photos
  were posted on 16 December 2026: Tanke INV-1741 (60,000), Unilorin INV-1742
  (41,600 after Ramz was added), Extra Goods INV-1743 (1,500). The 14 December
  photo of Tanke is split across INV-1736 (27,500), INV-1738 (15,000) and
  INV-1740 (14,000).
- Unrecorded amount: 27,000 on Tanke (4,000 Rayan 8 December, 1,000 on 14
  December, 16,000 on 15 December, 6,000 on 16 December) and 4,300 on Unilorin
  (2,300 Be Sugar 6 ml, 2,000 Zamzam Almas 6 ml). Total 31,300.
