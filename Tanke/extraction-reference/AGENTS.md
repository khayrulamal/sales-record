# Sales record documentation — agent rules

October 2025 through November 2026 are complete and their photos are archived.
Pick the right job before doing anything.

| Prompt | Job | Read first |
|---|---|---|
| November 2026 / MonthlySalesVerif / Nov2026 Rec | **November 2026 Sales Record (complete)** | `NOV2026_STATE.md` |
| October 2026 / Oct2026 Sales Rec | **October 2026 Sales Record (complete)** | `OCT2026_STATE.md` |
| September sales / Sept Sales Rec | **September Sales Record (complete)** | `SEP_STATE.md` |
| August sales / Aug Rec | **August Sales Record (complete)** | `AUG_STATE.md` |
| July sales / July Sales Rec | **July Sales Record (complete)** | `JUL_STATE.md` |
| June sales / June Rec | **June Sales Record (complete)** | `JUN_STATE.md` |
| May sales / May Rec | **May Sales Record (complete)** | `MAY_STATE.md` |
| anything about April / Apr | **Apr Sales Record (complete)** | `APR_STATE.md` |
| anything about March / Mar | **Mar Sales Record (complete)** | `MAR_STATE.md` |
| anything about February / Feb | **Feb Sales Record (complete)** | `FEB_STATE.md` |
| anything about January / Jan | **Jan Sales Record (complete)** | `JAN_STATE.md` |
| anything about December, or just `continue` | **Dec Sales Record (complete)** | `DEC_STATE.md` |
| November 2025 / Nov Sales Rec | **November 2025 Sales Record (complete)** | `NOV_STATE.md` |
| October 2025 / Oct Sales Record Pics | **October 2025 Sales Record (complete)** | `STATE.md` |

## If the job is November 2026 (complete; photo copies archived)
Read `NOV2026_STATE.md` and use `nov2026_progress.json` for the verified entries.
November added 277 sales in rows 4277–4553. The workbook ends on 30 November 2026.
Check December's opening lines against the November ledger, including the deferred
1 December sale, before appending at row 4554. Never reopen cached photos.

## If the job is October 2026 (complete; photos archived)
Read `OCT2026_STATE.md` and use `oct2026_progress.json` for the verified entries.
October 2026's 17 photos added 314 sales in rows 3963–4276, ending on 31 October.
November's 11 overlapping entries were checked against the October ledger and
skipped. Never reopen cached or archived photos.

## If the job is September (complete; photos archived)
Read `SEP_STATE.md` and use `sep_progress.json` for the verified entries.
September's 14 photos added 245 sales in rows 3718–3962. The workbook ends on
30 September 2026. Check the next month's opening overlap against the cached
September ledger before appending at row 3963. Never reopen cached or archived photos.

## If the job is August (complete; photos archived)
Read `AUG_STATE.md` and use `aug_progress.json` for the verified entries.
August's 12 photos added 207 sales in rows 3511–3717. The workbook ends on
31 August 2026. Check the next month's opening overlap against the cached August
ledger before appending at row 3718. Never reopen cached or archived photos.

## If the job is July (complete; photos archived)
Read `JUL_STATE.md` and use `jul_progress.json` for the verified entries.
July's 12 photos are complete in rows 3273–3510. Rows 3492–3510 contain 19 sales
dated 1–2 August 2026; check the next month's opening overlap against those rows
and the cached July ledger. The next append starts at row 3511. Never reopen
cached or archived photos.

## If the job is June (complete; photos archived)
Read `JUN_STATE.md` and use `jun_progress.json` for the verified entries.
June's 12 photos are complete in rows 3047–3272. June closes on 30 June 2026.
July started at row 3273 after checking for overlap against the cached June
ledger. Never reopen cached or archived photos.

## If the job is May (complete; photos archived)
Read `MAY_STATE.md` and use `may_progress.json` for the verified entries. Rows
3043–3046 contain four sales dated 1 June 2026. They were checked for overlap
before the June append began at row 3047.

## If the job is April (complete; photos archived)
Read `APR_STATE.md` and use `apr_progress.json` for the verified entries. April's
14 photos are complete in rows 2587–2855. Rows 2847–2855 contain nine sales dated
1–4 May 2026; use those rows and the cached ledger to check the next month's overlap.

## If the job is March (complete; photos archived)
`MAR_STATE.md` is the resume contract; `mar_progress.json` is the source of truth.
Run `./.venv/bin/python mar_sales.py status` and do the single next action it names.
Use the same stages and extraction procedure below, running `mar_sales.py`.
March has 19 photos in `Mar Sales Rec/`, in batches of 10 and 9; initialize once
with `init --year 2026`. Continue the shared workbook from row 2231.
Read `NOV_SKILLS.md`, `DEC_SKILLS.md`, `JAN_SKILLS.md`, `FEB_SKILLS.md`, and
`MAR_SKILLS.md` before each batch. Save new March review rules in `MAR_SKILLS.md`
via `apply-review`. Check overlapping 1–2 March entries against the cached February
ledger and workbook rows 2215–2230; never reopen archived photos or silently
duplicate those committed sales. Never write without an approved batch.

## If the job is February
`FEB_STATE.md` is the resume contract; `feb_progress.json` is the source of truth.
Run `./.venv/bin/python feb_sales.py status` and do the single next action it names.
Use the same stages and extraction procedure below, running `feb_sales.py`.
February has 17 photos in `Feb Rec Sales/`, in batches of 10 and 7; initialize once
with `init --year 2026`. Continue the shared workbook from row 1887.
Read `NOV_SKILLS.md`, `DEC_SKILLS.md`, `JAN_SKILLS.md`, and `FEB_SKILLS.md`
before each batch. Save new February review rules in `FEB_SKILLS.md` via
`apply-review`. Never reopen a cached photo or write without an approved batch.

## If the job is January
`JAN_STATE.md` is the resume contract; `jan_progress.json` is the source of truth.
Run `./.venv/bin/python jan_sales.py status` and do the single next action it names.
Use the same stages and extraction procedure below, running `jan_sales.py`.
January has 19 photos in batches of 10 and 9; initialize once with `init --year 2026`.
Read `NOV_SKILLS.md`, `DEC_SKILLS.md`, and `JAN_SKILLS.md` before each batch.
Save new January review rules in `JAN_SKILLS.md` via `apply-review`.
Never reopen a cached photo or write the workbook without an approved batch.

## If the job is December (the default for `continue`)
`DEC_STATE.md` is the resume contract; `dec_progress.json` is the source of truth.
Run `./.venv/bin/python dec_sales.py status` and do the single next action it names.
Use the same stages and extraction procedure below, but run `dec_sales.py`, not
`nov_sales.py`. December has 22 photos in batches of 10, 10 and 2; it continues the
same workbook from row 992, with the record year fixed at 2025.
Read `NOV_SKILLS.md` (shared learned rules) and `DEC_SKILLS.md` before each batch.
Save new December review rules in `DEC_SKILLS.md` via `apply-review`.
Never read a committed image or write the workbook without an approved batch.

## If the job is November 2025 (complete; photos archived)
`NOV_STATE.md` is the resume contract; `nov_progress.json` is the source of truth.
Run `./.venv/bin/python nov_sales.py status` and do the single next action it names.
Stages: **S0** preflight → **S1** extract 10 photos → **S2** self-verify → **S3** ask
the user about unclear entries → **S4** apply answers + save them as rules in
`NOV_SKILLS.md` → **S5** append to the workbook and verify → next batch until the
25 photos are done. Never restart at stage 1, never re-read a committed photo, and
never write to the workbook without an approved batch.

The procedure is code, not memory: `prep --image N`, then read that preview once,
then `save --file`, then `questions`, then `apply-review --file`, then
`append --batch N`, then `verify`. `save` refuses an unreadable null amount without
a `question`; source blanks use `amount: null`, `written: "[blank]"`, no amount
question, and remain empty in Excel. `append` refuses an unapproved batch or an
unresolved non-blank amount. Both make a mid-run crash cheap.

## If the job is October 2025
1. Read `STATE.md` first. It is the source of truth for what is already done.
2. Copy the todo list from `STATE.md` verbatim. Resume at the first item not
   marked done — never rebuild the list from the original request.
3. If your own plan disagrees with `STATE.md`, `STATE.md` wins. If it is unclear,
   ask; do not start over.

## Never do this (any job)
- Never `read` the same image twice. Each original costs ~3–4k tokens *and* a
  multi-MB base64 payload; re-reading them every turn refills the window, forces a
  compaction, and makes you forget the work.
- Never re-read a photo after its rows are cached. Read the month's progress JSON
  instead (`extraction.json` for October 2025).
- Never restart an extraction pass because one amount is illegible.
- Never hand-edit the workbook; append through the script so the backup and the
  verification always run.

## Extraction protocol
- Extract photo by photo. Commit each photo's rows the moment it is read:
  `{date, weekday, name, item, quantity, unit_price_stated, amount, written, note, question}`.
- Each distinct written sale line is a separate sale, even when its values match
  another line. Keep both without asking about matching values alone. Check for
  the same physical line appearing in overlapping photos or committed records.
- Omit a clearly crossed-out product prefix or suffix on an otherwise legible
  sale. Keep the remaining wording and sale without asking about the deleted words.
  Omit fully cancelled lines; ask if it is unclear whether the sale itself was cancelled.
- Written amounts are authoritative; keep the reading the handwriting supports and
  put disagreements in `note`.
- **O/C means Official Crystal**, regardless of capitalization. Preserve the source
  wording in the ledger. In the workbook's Item column, every item tagged with
  either spelling must contain both `Official Crystal` and `O/C`, so searching or
  filtering by either finds the same sales across all months.
- Do not keep totals in your head — recompute them from the ledger.
- Illegible or overwritten amounts: `amount: null`, keep `written`, explain in
  `note`, add a `question`, and batch all open questions into one message per run.
- Originally blank amounts: `amount: null`, `written: "[blank]"`; keep the Excel
  amount empty, exclude it from numeric totals, and do not ask about it (user rule).

## Workbook
- Target: `Oct Sales Records.xlsx` in this working directory. Open it by exact path,
  never by pointing the agent at the folder wholesale.
- Back up before the first write of each run (monthly scripts: done automatically by
  `append`).
- Report totals as provisional until the user confirms the open questions.
- November continued from row 456; December continues from row 992. Do not split the history.
- **Every date is a real Excel date** — a date value displayed `d mmmm yyyy`
  (`1 November 2025`), stored ISO in the month's progress ledger. Never type dates as text;
  the sheet is sorted and audited on this column, and `verify` fails if a date goes
  backwards. The first October–December jobs are 2025; January is created with
  `init --year 2026` and stays 2026 through December, then rolls again.
- A new month's first photo may open with the previous month's final day
  (November may start at 31 October 2025). Append it in sequence; only ask if it
  duplicates a row already in the sheet.
- User-approved `append_order: "date"` keeps photographed dates and sorts only the
  unappended approved batch chronologically, preserving source order within a date
  and original review numbers. Never reorder committed rows or change source dates
  just to match capture order; append refuses decreasing dates before writing.

## Images
Downscale to ~1024 px long edge JPEG under `/tmp` before reading a photo
(`dec_sales.py prep` does this). Read the original only when a specific cell is
genuinely unreadable, and say which cell.

## Cleanup after a completed month
- Archive root: `/root/Sales Record Archive`, outside this working directory.
- Run `cleanup_sales.py` with the project Python for a dry run; add `--apply` to move.
- After the final approved append and a passing `verify`, set the month's stage to
  `S5_verified` / status `complete`, then run `./.venv/bin/python cleanup_sales.py --apply`.
- Only fully appended and verified registered photo folders may be archived.
  Never move an active/partially extracted folder, delete originals, or reopen archived photos.
- Keep the shared workbook and cached ledgers here. The procedure updates source
  paths, checks every moved/copied file's hash, and keeps recovery snapshots outside the workspace.
- Read `CLEANUP.md` when importing the next month. Do not scan archived folders by default.

## After a compaction
Re-read `NOV2026_STATE.md` for November 2026, `OCT2026_STATE.md` for October 2026, `SEP_STATE.md` for September, `AUG_STATE.md` for August, `JUL_STATE.md` for July, `JUN_STATE.md` for June, `MAY_STATE.md` for May, `APR_STATE.md` for April, `MAR_STATE.md` for March, `FEB_STATE.md` for February, `JAN_STATE.md` for January, or `DEC_STATE.md` (or the requested month's state), and its ledger before the next
tool call. Do not re-derive the plan from the original request.
