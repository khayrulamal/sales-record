# Prokip sales records

- Use the rules in the project's `extraction-reference/` or the copy under `Tanke/extraction-reference/` in the sales root. Their historical monthly jobs, workbook paths, and commands belong to the original documentation project.
- Read new source photos from the store folder in the locally configured sales root. Check for an existing extraction before opening a photo and use the saved record for later work.
- Keep one record per handwritten sale line, in source order. Preserve the written date, quantities, sizes, and totals; note unclear readings and keep margin notes separately. Record Prokip matches and discrepancies without replacing the handwritten values.
- When a price or amount is written across two or more sale lines (shared, struck through, or a diagonal/brace mark crossing lines), do not split or guess it yourself. Note the shared price on each affected row, keep the written total, ask the user for verification first, and only post after the user confirms the allocation.
- Save the extraction beside the source photo. Use the JSON as the record and the CSV for spreadsheet review. Update both when a reading is confirmed.

## Match Tanke and Unilorin sales in Prokip

- The `Extra goods/` photos all come from Tanke. Keep the source store and stock location separate: check **Extra Goods (Both Locations)** first for these photos, then Tanke for goods stocked there.
- Unilorin writes regular and Extra Goods sales in the same record. It rarely sells Special Goods; check that stock location when the item or other evidence points there.
- For photos in `Tanke/` or `Unilorin/`, check the corresponding stock location first. If the product or sale line cannot be matched there, check **Extra Goods (Both Locations)** in Prokip before classifying it as missing. Compare the product or known alias, size, quantity, and amount; a price match alone is insufficient. The invoice can be dated later than the photo.
- Explicitly report sales from a Tanke or Unilorin photo that were recorded under Extra Goods. Include the source date and row, item and Prokip label if different, quantity, amount, and invoice number and date. Keep the source location and the invoice location separate. Label uncertain matches as possible. On 6 December 2026, Tanke row #11, written as `undiluted oil 6ml`, was confirmed as `Filled oil 6ml` on Extra Goods invoice #1692.
- Never record a pending Unilorin sale on a Tanke invoice, and never move a Tanke sale to Unilorin. If the store on the photo has no stock, keep the row pending for that store and report it. Cross-location recording is only for **Extra Goods (Both Locations)**.
- Maintain `pending-prokip-sales.csv` in the sales root for confirmed sales that have not been recorded in Prokip, including products that must be added first. Keep one pending entry per source photo and row, with the sale date, location, item, quantity, amount, and reason. When a sale is confirmed recorded, update the extraction with the invoice and remove it from the pending list.
- Record all ready sales from one photo together on one Prokip invoice. Prokip invoices have one stock location; if rows use different locations, group by location and report the split. For a pending row, note the existing invoice for that photo and stock location when known. When the row is ready, edit that invoice and verify the other lines, payments, and new total. Avoid duplicating posted lines.

### Photo corrections (corrected photos)

- When a rep sends a corrected photo for a sheet that was already recorded, put the corrected photo in the store's `Archive/` folder and move the photo it replaces to `Archive/Superseded/` under its original name. Never delete the old photo.
- Point the record at the corrected photo: update `source_image` and add a `photo_history` entry with `replaced_on`, `old_image`, `new_image`, `old_image_kept_at`, the change, and the Prokip/website checks.
- Apply the correction to Prokip and the website. Verify the invoice for that photo and location no longer carries a cancelled row, and that no website order carries it; edit only what the user confirmed, and record the checks in the JSON.
- Add one row to `photo-corrections.csv` at the sales root so the replacement date is kept for future audit. Run `rebuild_csv.py` after changing the JSON.
- Change only the rows the corrected photo confirms. Keep the written values, void only the confirmed row, and note the correction in the record.

### Special goods sales

- Record a sale written in a `Special goods/` photo only in the **Special Goods** stock location. Never record a Special Goods sale in Tanke, Unilorin, or Extra Goods.
- If a Special Goods photo shows an item that Special Goods does not stock but another stock location does, do not post it. Raise an alarm for that row: set `status` to `alarm` and keep a `question` that names the other location and its stock. Ask the user before recording it.
- Keep the row in `pending-prokip-sales.csv` with the reason `Special Goods alarm` until the user confirms where it must be recorded.
- If a Special Goods sale was posted by mistake in another stock location, reverse it there and report the reversal.
- Keep the alarm on the row until the user confirms the issue. The alarm exists so that rep mistakes are detected here and corrected in the physical store; never drop it to make a row look clean.
- When the user confirms that a Special goods row was a rep mistake and the sale belongs to another store, keep the `alarm` status on the row, note the confirmation and the store that must correct its sheet, and report it. Do not post or move a Special goods sale to another stock location before that confirmation.
- On 14 December 2026 the user confirmed that the Musammam white 100ml row of 13 December was written on the Special goods sheet by mistake and is a Tanke sale, so Tanke invoice #1731 stands and the row keeps its alarm flag.

### Approved Prokip product matches

- **Victory Elixir 100 ml:** The generic `Victory 100ml` item (SKU 6764789) is the Victory Elixir item. Use it for written `Victory Elixir` rows and keep the written amount.
- **Avanti Black 100 ml:** This is the `Avanti for him` item (Tanke SKU 4256653). The user confirmed it on 15 December 2026 for Tanke 14 December row 3. Keep the written amount, even when it is below the listing price. On 23 December 2026 the user confirmed the names work in both directions: a written `Avanti for him` row also uses the website `Avanti Black 100ml` listing.
- **Maahir Legacy 100 ml (Lattafa):** This is the Unilorin `MAAHIR SILVER NEW` item (SKU 4298561) and the website `Maahir Silver Legacy Lattafa 100ML` listing. The user confirmed it on 23 December 2026 for Unilorin 8 December row 4.
- **Shamokey summer scent 25 ml:** This is the `SUMMER SCENT 25ML` item (Unilorin SKU 4298698). The user confirmed it on 15 December 2026. Keep the written amount.
- **Candy storm spray 250 ml:** This is the `Storm Men/Ladies 250ml` item (SKU 6219534). The written prefix Candy is part of this listing.
- **Genie 9am Rebel 25 ml:** This is the `Genie O clock` item. Use Tanke SKU 4334117 when the row is in Tanke; Extra Goods SKU 6220690 and Unilorin SKU 4334147 are the same product at those locations.
- **Fantasy Perfume 50 ml and 55 ml:** Both sizes are recorded under the shared 50 ml item. Treat them as equivalent for matching and retain the actual invoice label, which appears as `Fantacy Perfumes 55ml` on invoice #1681. Report any difference in amount separately.
- **Khamrah 50 ml (Agabson):** Also check the alternate Khamrah 50 ml item (`Khamra 50ml Genie` on invoice #1681). It is used for Agabson sales to offset earlier entries recorded under the Agabson item by mistake. Keep the handwritten brand and the actual Prokip label.
- **Burmi Oud (Almas) and Naseem oils:** For the same product, 6 ml and 8 ml can be recorded under either size when only one size has a Prokip listing at that location. Use the matching size when both are listed. Preserve the size written in the photo and the size used on the invoice.
- **Angham 100 ml (Lattafa):** This is the Tanke `Anghaam Lattafa` item (SKU 4256640). The user confirmed it on 16 December 2026 for Tanke 15 December row 2. Keep the written amount, even when it is below the listing price.
- **Mon jool Addictico 50 ml / Monjool mud 50 ml:** This is the Unilorin `Genie Munjul 50ml` item (SKU 6801091). The user confirmed it on 16 December 2026 for Unilorin 15 December row 3. Keep the written amount, even when it is below the listing price.
- **Honey in bottle:** This is the Tanke `Al burj Honey small` item (SKU 4256624). The user confirmed it on 18 December 2026 for Extra goods photo IMG-20261218-WA0001.jpg row 1. Record it in Tanke at the written 1,000; it is not the Extra Goods Filled honey items.
- **Al faris Gift set Black:** This is a Special Goods sale, recorded as `ALFARES GIFT SET` (Special Goods SKU 5824472) at the written 20,000. The user confirmed on 18 December 2026 that the rep wrote Tanke 18 December row 4 on the Tanke sheet by mistake; keep the alarm on the row, note that the Tanke sheet must be corrected, and report it.
- **Tusk Another 31 100 ml:** This is the Unilorin `TUSK PERFUME 100ML` item (SKU 4298708). The user confirmed it on 19 December 2026 for Unilorin 18 December row 1. Keep the written 15,000 though the listing is 12,000.
- **Deniyah Naseem 24 ml:** This is the Unilorin `DALIYA 24ML NASEEM` item (SKU 4298480), not `Dani 24ml Naseem Oil`. The user confirmed it on 19 December 2026 for Unilorin 18 December row 2. Keep the written 5,000.
- **Dolce Anti-perspirant spray:** The written Dolce is the Tanke `Dove Spray` item (SKU 5867954). The user confirmed it on 19 December 2026 for Tanke 19 December row 2. Keep the written 5,000 though the listing is 6,000.
- **Hawas Ice 50 ml:** This is the Tanke `Hawas 50ml` item (SKU 6219449). The user confirmed it on 19 December 2026 for Tanke 19 December row 3. Keep the written 6,000 though the listing is 7,000.
- **Fragrance deal my man 50 ml:** This is the Tanke `My man Mini` item (SKU 6106914). The user confirmed it on 19 December 2026 for Tanke 19 December row 4. Keep the written 5,500 though the listing is 6,500.
- **Ameer al oudh 50 ml (intense oud):** This is the Tanke `Ameer al Oud 50ml` item (SKU 4751227), not the Extra Goods 100 ml oil. The user confirmed it on 19 December 2026 for photo IMG-20261219-WA0006.jpg row 1 (filed under Extra goods then, moved to Tanke Archive on 21 December 2026). Keep the written 5,500 though the listing is 8,000.
- **Oud Mood 50 ml Zafaran:** Zafaran is the same as the Tanke `OUD MOOD 50ML` item (SKU 4262565). The user confirmed it on 21 December 2026 for Tanke 16 December row 9. Keep the written 6,000 though the listing is 5,000.
- **Oud Mood 100 ml (Lattafa):** This is the Tanke `OUD MOOD 100ML` item (SKU 4262564); record it as Tanke normal on the website. The user confirmed it on 23 December 2026 for Tanke 15 December row 1.
- **Musammam Black 100 ml:** Tanke and Unilorin sales use the normal grade at the selling store; the website product is `Musammam Black 100ml`. The user confirmed it on 23 December 2026 for Tanke 12 December row 6 and Unilorin 21 December row 2.
- **Avanti Velvet 100 ml:** This is the `Avanti Velvet` item (SKU 4262551); the website product is `AVANTI VELVET 100ML` and the sale is Tanke normal. The user confirmed it on 23 December 2026 for Tanke 21 December row 5.
- **Club de Nuit Intense Man 105 ml:** This is the Unilorin `Club de nuit Intense man 105ml` item (SKU 6513273); the website product is `Club de nuit 105ml black` and the sale is Unilorin normal. The user confirmed it on 23 December 2026 for Unilorin 20 December row 2.
- **Summer oud 63 A.A / 65 A.A 100 ml:** This is the Extra Goods (Both Locations) `Summer oud 100ml` item (SKU 6483832). The user confirmed it on 22 December 2026 for Tanke 22 December row 1. Record it cross-location in Extra Goods at the confirmed written amount 85,000, keeping the source location Tanke.
- **Genie Bakkarat 25 ml:** This is the Tanke `Barakat Genie Collection 25Ml` item (SKU 4256669). The user confirmed it on 22 December 2026 for Tanke 22 December row 2. Keep the written 4,000 though the listing is 3,500.
- **Supremacy Desaint 50 ml:** This is the Extra Goods (Both Locations) `Desert Supremacy 50ml` item (SKU 6220680). The user confirmed it on 22 December 2026 for Tanke 22 December row 3. Record it cross-location in Extra Goods at the written 13,000; keep the source location Tanke.
- **Genie mosuf oil small 5 ml:** This is the Unilorin `GENIE OIL` item (SKU 4298510). The user confirmed it on 19 December 2026 for Unilorin 18 December row 7. Keep the written 1,000 though the listing is 1,200. Unilorin has no Mosuf 5 ml oil listing.

## Fast, reliable run order

Every photo run follows these steps, in this order. The aim is one clean pass per photo, not repeated re-reads.

1. **Check before opening.** Look for an existing extraction in the store folder and `pending-prokip-sales.csv`. Never reopen an archived photo or a photo whose values are already in the JSON/CSV; read the record instead.
2. **Read the photo once.** Read the full photo at normal size and write down every row in source order. Crop only a specific word, digit or annotation that is genuinely unreadable after the first look; do not make repeated crops of rows that already read clearly. Mark uncertain readings as tentative.
3. **Search once per unknown item.** For a Tanke photo search Tanke first, then Extra Goods only if Tanke has no match. For an Extra goods photo search Extra Goods first, then Tanke. For Unilorin search Unilorin first, then Extra Goods. For Special goods search Special goods only. Use the exact handwritten name or one distinctive word; if that returns nothing, try one alternate spelling and stop. Check name, size, stock and price together; a price match alone is not enough. Batch all searches for one photo into one login session. Do not search Special Goods for Tanke/Unilorin rows unless the evidence points there.
4. **Post ready rows at once.** As soon as the photo is read and the clear rows are matched, post all ready rows from that photo together on one invoice for that stock location. Do not hold a ready invoice open waiting for ambiguous rows. Add pending rows to the same invoice later after confirmation.
5. **Ask once per photo.** Collect every unresolved row into one short confirmation message for the user, each with the handwritten name and amount, the suggested Prokip item with SKU, stock and list price, and the proposed location. Keep the row pending in `pending-prokip-sales.csv` until the user answers. If the user says an item stays pending, leave it pending without re-asking.
6. **Reverse-location rows.** When the user confirms a cross-location match, post those rows on a separate Extra Goods (Both Locations) invoice, report that the source is Tanke/Unilorin, and keep the row's `prokip_match.location` and `status: recorded_cross_location` with the Extra Goods invoice number. Note the existing source-store invoice in the pending reason.
7. **Close the run in one pass.** Update the JSON (records in source order, written values, `summary`, `prokip_comparison.invoices`, `prokip_comparison.notes`, `source_margin_notes`), add or remove rows in `pending-prokip-sales.csv`, move the photo to `Archive/`, run `python3 rebuild_csv.py` once, update README state and report the invoice numbers, totals, matches, cross-location splits and pending rows. Do not run extra verification passes on values already recorded.

### Where things go

- Written values stay in `records[*]` (`item_as_written`, `quantity`, `amount`, `written`, `date`) and are never replaced by Prokip values.
- Payment column words (names, moniepoint, Opay, Alfa, etc.) belong in `source_margin_notes`, not in the item name.
- The invoice payment method is `Other` when the payment column mixes providers; otherwise use the single written method.
- If a row cannot be matched, keep it in `pending-prokip-sales.csv` with the reason and `edit_invoice` pointing at the invoice for that photo and stock location.

## Safety: never clear data

- Never click **Clear Database** or run any destructive/admin action on the Alfawzaan admin page, Prokip, Supabase, or the storefront. That includes deleting all products/inventory/orders/deliveries, clearing tables or storage buckets.
- On the admin page, restrict work to read-only checks and the specific task the user asked for (for example viewing Daily Sales and downloading its PDF). Never press Clear Database, even if a form or button is visible.
- Never run SQL `TRUNCATE`, `DROP`, `DELETE` without `WHERE`, or Supabase reset/clear commands unless the user explicitly asks for that exact operation and confirms it.
- A wrong invoice line is corrected only with the targeted delete/edit method in `AGENTS.md`, never by clearing databases.

## Recording tool

- Use `prokip_record.py` in this folder to post an invoice. It logs in, finds the product, checks stock, posts the invoice and prints the new invoice number and link.
- `python3 prokip_record.py find "summer scents" --store tanke` lists products that match a name.
- `python3 prokip_record.py post spec.json` shows the lines and totals first. Add `--yes` to post.
- `python3 prokip_record.py list 2026-12-12 --store tanke` shows the invoices already made that day.
- One spec file holds one invoice run. Put `"store"` on a line when the sale comes from another stock location.
- `prokip_record.py` posts sales with `is_direct_sale=0` and an empty invoice prefix so they appear on the Prokip POS page `/pos`. The `/pos` list hides every sale with `is_direct_sale=1` (those are `/sells` invoices prefixed `INV-`). Never switch this back to `is_direct_sale=1` or an `INV-` prefix; the earlier `INV-1721` to `INV-1755` invoices are hidden from `/pos` for that reason. Keep the written date in `transaction_date`.
- `.prokip-login` holds the login in two lines. Keep it private and never copy it into a record.
- To delete a wrong invoice, use an HTTP DELETE to `/pos/<sell_id>` with the page's `X-CSRF-TOKEN` and `X-Requested-With: XMLHttpRequest`; then post the corrected invoice and record the deletion in the JSON. On 18 December 2026 Extra Goods invoice 1758 (Honey in bottle posted as Filled honey) was deleted and reposted as Tanke invoice 1760 (Al burj Honey small).
