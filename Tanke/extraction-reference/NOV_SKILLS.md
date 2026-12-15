# NOV SKILLS — review rules learned from past entries

Read this file **before reading any November photo**. These are not guesses: each
rule comes from a correction or confirmation the user actually made during the
October job (or is stated in `AGENTS.md`). Apply them silently while extracting;
only escalate to the user when a case is genuinely new.

`nov_sales.py apply-review` appends new rules under *Learned from reviews* with an
`S-###` id, the evidence, and the date. Never delete a rule; supersede it with a
new one that names the old id.

## Reading discipline
- **S-001 — Written amounts are authoritative.** Transcribe what the handwriting
  shows into `written`, and put that number in `amount`. If quantity × unit price
  disagrees with the written total, keep the written total and flag the mismatch —
  the cashier wrote what was collected.
- **S-002 — Non-numeric amounts stay text.** A figure like `28,00` (10 Oct) is
  preserved literally in `written` with `amount: null`, and excluded from totals.
  Never "fix" it into 2,800 on your own.
- **S-003 — Read each photo once.** Downscale to ~1024 px, read once, commit with
  `nov_sales.py save` immediately. Never reopen a committed photo; read the ledger.
- **S-004 — Blank total, clear line.** When the total is blank but quantity and
  unit price are legible, propose the product (14: Zam Zam water, 4 × 1,200 =
  4,800) as a question — do not write it in as fact.

## Arithmetic and grouping
- **S-005 — "in 2 places" means one grouped sale.** `1700 in 2places` became
  quantity 2 × ₦1,700 = ₦3,400 in a single row — not two rows of ₦1,700.
- **S-006 — Per-dozen lines.** When a line says dozen, quantity is in dozens and
  the stated unit price is per dozen unless the writing says otherwise. Check
  qty × price against the written total before saving.
- **S-007 — Gift-set descriptors are not quantities.** `3-in-1` / `5-in-1` belong
  to the product name (Lattafa Pride 5-in-1 gift set), never to the Quantity column.
  Record **41** was `5-in-1`, not `5 ml`.

## Names and products
- **S-008 — Match the price-list vocabulary, don't phoneticise.** October needed
  these fixes: `Arabson`→**Agabson**, `Phylia`→**Ophylia**, `agabson`→Agabson,
  plus Nebras, Lavenda, FA, Genie, Saheb, Lasgidi, Al Maleky, D'nill, Zabeb,
  Shafaq Zafaran, Mukhallat Naseem, Bushra, Laeqah, Cairo Cap, Storm Elixir,
  Touch oil, Azhar, New Musk for Women. If a word is one or two letters off a
  known product, propose the known spelling as the reading and note the source.
- **S-009 — Keep an approved oddity.** `blay flame` (record 19) was kept exactly as
  transcribed because the user approved it. Do not normalise previously approved
  literals; do not invent replacements for words nobody has confirmed.
- **S-010 — Sizes are written, not inferred.** The `ml` after a name is part of the
  record (30 ml, 50 ml, 100 ml). Never copy a size from a similar product.

## Markings on the page
- **S-011 — Fully crossed-out lines are excluded.** Two lines in picture 17 and one
  in picture 22 were excluded. A partly struck line is a question, not a deletion.
- **S-012 — Overwritten figures.** Prefer the clear total; treat the smudged digit
  as a question (Oct: unit `1,000` recovered from a total of `2,000` for 2 caps).
- **S-013 — Margin writing is not a sale.** Moniepoint tallies and customer/account
  labels go into `source_margin_notes`, never into an individual row's Amount or
  Notes unless the user says which sale they belong to.

## Ask, don't guess
- **S-014 — Every `amount: null` needs a question.** `save` refuses records with a
  null amount and no `question`. Batch all of a run's questions into one numbered
  message rather than interrupting per photo.
- **S-015 — One batch, one review.** Present all 10 photos' questions together with
  the review numbers and provisional totals; the user answers once per batch.
- **S-016 — Dates carry the year.** Record `d Month yyyy` (`31 October 2025`), never
  a bare month and day. The year is `year` in `nov_progress.json` and is stamped
  automatically: Oct–Dec 2025, then 2026 from January onward. A month's first photo
  may open with the previous month's final day; append it in sequence and only ask
  if it duplicates a row already in the sheet.
- **S-017 — The Date column is a database key.** Cells are real Excel dates shown as
  `d mmmm yyyy`; the ledger keeps ISO `YYYY-MM-DD`. That makes the sheet sortable,
  filterable and auditable, so never type a date as text and never reorder rows:
  `verify` fails if a date goes backwards down the sheet. Do not trust the written
  weekday blindly — the script cross-checks it against the real date and reports
  mismatches.

## Learned from reviews

_(empty — new rules are appended here by `apply-review`)_

### S-018 — Blank source amounts stay empty without amount review. Supersedes S-004 and the 
**Rule.** Blank source amounts stay empty without amount review. Supersedes S-004 and the blank-total part of S-014: use amount: null, written: '[blank]', and no amount question. Leave the Excel Amount cell empty and exclude it from numeric totals, even if quantity x unit price could be calculated. Illegible, overwritten or non-numeric non-blank amounts still require review.
**Evidence.** User explicitly left #35 and #99 empty and instructed that any empty amount must stay empty without further review. #34 had a blank source amount and no numeric amount was suggested or supplied.
**Source.** user review, batch 1 (18 Nov 2026)

### S-019 — Lovely is the approved Naseem product name for the initial D. Valley reading. Pr
**Rule.** Lovely is the approved Naseem product name for the initial D. Valley reading. Preserve the written size rather than copying a size from another Lovely sale.
**Evidence.** User corrected #7 to Lovely Naseem; this entry is 24 ml at 3,700.
**Source.** user review, batch 1 (18 Nov 2026)

### S-020 — Keep these confirmed product literals: Suger Black 30 ml (not Super/Sugar Black)
**Rule.** Keep these confirmed product literals: Suger Black 30 ml (not Super/Sugar Black), Qissa 25 ml (Exotic Genie), Affectio 25 ml (Exotic Genie; not Affection), GK Men Brown (not GH/GLH), and Heiba 25 ml (Genie; not Hejla/Hijla). These approved spellings take precedence over speculative normalisation under S-008, consistent with S-009.
**Evidence.** User corrected #8, #9, #10, #169 and #207 and confirmed the GK Men Brown amount as 3,000.
**Source.** user review, batch 1 (18 Nov 2026)

### S-021 — Every Shamoky 25 ml entry is Shamoky 25 ml (Summer Scent), even when Summer Scen
**Rule.** Every Shamoky 25 ml entry is Shamoky 25 ml (Summer Scent), even when Summer Scent is omitted in the handwriting. Normalise the reviewed Shanoky/Shaonky readings to Shamoky, but retain each line's written amount.
**Evidence.** User corrected #73 and #212 and explicitly defined this rule for any Shamoky 25 ml. Their written amounts remain 3,200 and 2,200 respectively.
**Source.** user review, batch 1 (18 Nov 2026)

### S-022 — Reviewed descriptors and size: #22 is Khamrah Black 30 ml, and #61 is Amazon 9pm
**Rule.** Reviewed descriptors and size: #22 is Khamrah Black 30 ml, and #61 is Amazon 9pm Black 50 ml. Do not infer the size of every other 9pm entry from this single reviewed size; S-010 still applies.
**Evidence.** User confirmed Black for #22 and 50 ml for the overwritten size in #61.
**Source.** user review, batch 1 (18 Nov 2026)

### S-023 — The diagonal pen mark across November photo 3's Mukhallat and Dani sales does no
**Rule.** The diagonal pen mark across November photo 3's Mukhallat and Dani sales does not cancel #58 or #59. The struck-out prefix on #169 does not cancel the remaining GK Men Brown sale. This is specific to these confirmed lines; retain S-011 for other fully crossed-out or genuinely unclear cancellations.
**Evidence.** User explicitly confirmed #58-59 as valid despite the pen mark and confirmed GK Men Brown #169 at 3,000.
**Source.** user review, batch 1 (18 Nov 2026)

### S-024 — For the reviewed 9 November Lattafa Pride gift-set sale, #155 is quantity 2 at 3
**Rule.** For the reviewed 9 November Lattafa Pride gift-set sale, #155 is quantity 2 at 35,000 each, total 70,000. Preserve the source unit-price discrepancy in the audit note; do not use 35,000 as a default price for unrelated later sales.
**Evidence.** User confirmed 35,000 each for #155; two units reconcile with the written total 70,000.
**Source.** user review, batch 1 (18 Nov 2026)

### S-025 — Reviewed overwritten totals: #87, 5 November Amazon Badee Al Oud Oud & Glory 50 
**Rule.** Reviewed overwritten totals: #87, 5 November Amazon Badee Al Oud Oud & Glory 50 ml, is 9,000; #203, 12 November Andaleeb Flora Purple 100 ml, is 16,000. These are case-specific confirmations, not prices to substitute for future written totals.
**Evidence.** User confirmed #87 as 9,000 and #203 as 16,000.
**Source.** user review, batch 1 (18 Nov 2026)

### S-026 — If an item is a spray and its size is ambiguous between 20 ml and 200 ml, use 20
**Rule.** If an item is a spray and its size is ambiguous between 20 ml and 200 ml, use 200 ml without asking another size-review question. This supersedes S-010 only for that specific ambiguity, not for unrelated sizes, oils, or clearly different volumes.
**Evidence.** User confirmed #266 as 200 ml and explicitly instructed this rule for any ambiguous 20/200 ml spray. It also resolves the 20 ml-looking Storm Elixir Illusion spray #280.
**Source.** user review, batch 2 (18 Nov 2026)

### S-027 — Keep the date written in each picture and append an approved, unappended batch i
**Rule.** Keep the date written in each picture and append an approved, unappended batch in correct chronological sequence when capture order differs. Record append_order: 'date' in the user review; sort by source date then original review number. Preserve original review numbers and source order within each date, and record the actual appended review order. This is the user-approved exception to S-017's no-reordering rule; never reorder already committed rows or change a photographed date just to fit capture order. A date earlier than the committed workbook boundary still requires review before writing.
**Evidence.** Photos 15-16 say 17 November but were captured after photo 14's 18 November section. User instructed: for dates, let the date in picture follow in the correct sequence. Their 50 rows retain 17 November and precede the 18 November rows in the approved append.
**Source.** user review, batch 2 (18 Nov 2026)

### S-028 — The reviewed Naseem product initially read as Al Ameer is Al Aqmar 24 ml (Naseem
**Rule.** The reviewed Naseem product initially read as Al Ameer is Al Aqmar 24 ml (Naseem). Keep the exact Al Aqmar spelling. The reviewed sale #310 is quantity 2 at 3,700 each, total 7,400; these figures are case-specific, not a default price for future sales.
**Evidence.** User wrote #307 is Al Aqmar 24ml Naseem not Ameer and confirmed the proposed price. The Al Ameer question was actually #310; actual #307 is Amani and was left unchanged. This reference mismatch was disclosed and recorded in the review payload.
**Source.** user review, batch 2 (18 Nov 2026)

### S-029 — Retain both Amazon and Genie in the reviewed product name Mousuf Amazon Brown Ge
**Rule.** Retain both Amazon and Genie in the reviewed product name Mousuf Amazon Brown Genie 30 ml; do not force a choice between the two handwritten labels. The confirmed #356 total is 4,000. Preserve the written size rather than substituting 25 ml from other Genie products.
**Evidence.** User explicitly confirmed #356 as Mousuf Amazon brown Genie 30ml, amount 4000.
**Source.** user review, batch 2 (18 Nov 2026)

### S-030 — Keep handwritten brand and size descriptors, including Oud Bushra 24 ml (Naseem)
**Rule.** Keep handwritten brand and size descriptors, including Oud Bushra 24 ml (Naseem) for #285. The reviewed sale is two units at 3,700 each, matching total 7,400. Do not generalise 24 ml or 3,700 to other Bushra entries with different written sizes or prices.
**Evidence.** User corrected #285's unit price to 3,700 and specifically required Naseem 24 ml as written in the picture.
**Source.** user review, batch 2 (18 Nov 2026)

### S-031 — Case-specific review confirmations: #242 Lattafa Asad body spray 200 ml is 3,000
**Rule.** Case-specific review confirmations: #242 Lattafa Asad body spray 200 ml is 3,000; #370 Cocktail Fragrance is 50 ml at 4,000. Preserve original overwritten readings in the audit history and do not substitute these prices or sizes for unrelated later written entries.
**Evidence.** User confirmed #242 as 3000 and #370 as suggested for both price (4,000) and size (50 ml).
**Source.** user review, batch 2 (18 Nov 2026)

### S-032 — A monetary price written in the source unit box belongs in unit_price_stated, no
**Rule.** A monetary price written in the source unit box belongs in unit_price_stated, not quantity. When that box contains a price but no explicit quantity, record quantity 1. A notation such as 2 x 1,000 means quantity 2 at unit price 1,000. Keep genuinely blank source amounts empty under S-018; do not derive amounts or quantities to erase a discrepancy.
**Evidence.** User explicitly explained the mixed-use unit box and instructed quantity 1 when only a price is present. Applied to #516 (price 4,000), #517 (price 1,000), and the cached price 500 on #519; existing grouped quantity x price entries were already separated correctly.
**Source.** user review, batch 3 (19 Nov 2026)

### S-033 — The disputed Lattafa body spray name on #457 is Mayar, not Majar or Mazar. Retai
**Rule.** The disputed Lattafa body spray name on #457 is Mayar, not Majar or Mazar. Retain its written 200 ml size and case-specific amount 3,500; do not use that amount as a default for other sales.
**Evidence.** User answered '#457 is Mayar'.
**Source.** user review, batch 3 (19 Nov 2026)

### S-034 — The disputed cap name on #519 is Gerrad cap. Its confirmed amount is 2,500, so t
**Rule.** The disputed cap name on #519 is Gerrad cap. Its confirmed amount is 2,500, so the initial cached blank reading for this particular row is superseded. This does not supersede S-018 for genuinely blank source amounts elsewhere.
**Evidence.** User stated '#519 is gerrad cap and its amount is there in the pic as 2500'. The cached unit price 500 is not separately user-confirmed; its discrepancy with the recorded amount is kept in the note.
**Source.** user review, batch 3 (19 Nov 2026)

### S-035 — The disputed words after Pink Love on #525 are Pencil Perfume, not Tenal or Tend
**Rule.** The disputed words after Pink Love on #525 are Pencil Perfume, not Tenal or Tendy. The reviewed sale is Pink Love Pencil Perfume 35 ml, amount 900 rather than 9,000. Preserve each other sale's own size and amount rather than generalising this price.
**Evidence.** User explicitly corrected #525's product wording and amount to 900.
**Source.** user review, batch 3 (19 Nov 2026)

### S-036 — Keep the confirmed product spelling Onleeu, not Onleew or Onleen. The reviewed #
**Rule.** Keep the confirmed product spelling Onleeu, not Onleew or Onleen. The reviewed #533 sale is 100 ml, quantity 1, unit price 6,000 and amount 6,000; these figures are case-specific, not default prices for other entries.
**Evidence.** User stated '#533 is Onleeu and its price is 6000 and quantity is 1'. This also agrees with the cached literal spelling on #502.
**Source.** user review, batch 3 (19 Nov 2026)

### S-037 — Case-specific overwritten or unclear amount confirmations: Maahir air freshener 
**Rule.** Case-specific overwritten or unclear amount confirmations: Maahir air freshener 300 ml #446 is 5,000; Riggs London Chief roll-on #486 is 2,500. Match a mistaken review number to an unambiguous named question only when the mismatch is disclosed and recorded; do not modify the unrelated record carrying the supplied number.
**Evidence.** User wrote '#466 Maahir Airfreshner 300ml 5000', but the Maahir question is #446; actual #466 is Ur Way 50 ml and remains unchanged. User separately confirmed #486 as 2,500.
**Source.** user review, batch 3 (19 Nov 2026)

### S-038 — An instruction only to note a quantity/amount mistake does not authorise silentl
**Rule.** An instruction only to note a quantity/amount mistake does not authorise silently replacing an explicit source quantity or selecting an ambiguous numeric amount. Keep the source fields and discrepancy note, and obtain the final amount when a non-blank amount remains unresolved.
**Evidence.** For #487 the source quantity is 1, unit price 3,700 and amount writing '3,700 x 3'. User instructed 'note the mistake there' without selecting the final numeric amount; the note was saved and the amount clarification remains open.
**Source.** user review, batch 3 (19 Nov 2026)

### S-039 — For the reviewed Naseem Azhar 24 ml sale #487, the source quantity 1 is a mistak
**Rule.** For the reviewed Naseem Azhar 24 ml sale #487, the source quantity 1 is a mistake. Record quantity 3, unit price 3,700 and amount 11,100, with the original quantity error noted. This resolves the particular pending clarification recorded in S-038; its general requirement not to infer corrections without confirmation still applies.
**Evidence.** After being offered 1 unit/11,100, 1 unit/3,700 or 3 units/11,100, the user explicitly selected '3 units, ₦11,100'.
**Source.** user clarification, batch 3 (19 Nov 2026)

### S-040 — A price repeated in the source unit box and price/amount box is not a quantity o
**Rule.** A price repeated in the source unit box and price/amount box is not a quantity or an additional sale. With no explicit quantity, record quantity 1, put the price in unit_price_stated and retain the written amount once. For Gerrad cap #519, both figures are 2,500: quantity 1, unit price 2,500, amount 2,500. This supersedes the specific cached price 500 and discrepancy mentioned in S-032/S-034's evidence, not their general unit-box or blank-amount rules.
**Evidence.** User clarified that Gerrad cap's price was written inside both the unit box and the price box; the earlier review explicitly confirmed its amount as 2,500. No photo was reopened.
**Source.** user clarification after batch 3 append (19 Nov 2026)
