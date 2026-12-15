# Prokip sales records

- Use the rules in the project's `extraction-reference/` or the copy under `Tanke/extraction-reference/` in the sales root. Their historical monthly jobs, workbook paths, and commands belong to the original documentation project.
- Read new source photos from the store folder in the locally configured sales root. Check for an existing extraction before opening a photo and use the saved record for later work.
- Keep one record per handwritten sale line, in source order. Preserve the written date, quantities, sizes, and totals; note unclear readings and keep margin notes separately. Record Prokip matches and discrepancies without replacing the handwritten values.
- Save the extraction beside the source photo. Use the JSON as the record and the CSV for spreadsheet review. Update both when a reading is confirmed.

## Match Tanke and Unilorin sales in Prokip

- The `Extra goods/` photos all come from Tanke. Keep the source store and stock location separate: check **Extra Goods (Both Locations)** first for these photos, then Tanke for goods stocked there.
- Unilorin writes regular and Extra Goods sales in the same record. It rarely sells Special Goods; check that stock location when the item or other evidence points there.
- For photos in `Tanke/` or `Unilorin/`, check the corresponding stock location first. If the product or sale line cannot be matched there, check **Extra Goods (Both Locations)** in Prokip before classifying it as missing. Compare the product or known alias, size, quantity, and amount; a price match alone is insufficient. The invoice can be dated later than the photo.
- Explicitly report sales from a Tanke or Unilorin photo that were recorded under Extra Goods. Include the source date and row, item and Prokip label if different, quantity, amount, and invoice number and date. Keep the source location and the invoice location separate. Label uncertain matches as possible. On 6 December 2026, Tanke row #11, written as `undiluted oil 6ml`, was confirmed as `Filled oil 6ml` on Extra Goods invoice #1692.
- Never record a pending Unilorin sale on a Tanke invoice, and never move a Tanke sale to Unilorin. If the store on the photo has no stock, keep the row pending for that store and report it. Cross-location recording is only for **Extra Goods (Both Locations)**.
- Maintain `pending-prokip-sales.csv` in the sales root for confirmed sales that have not been recorded in Prokip, including products that must be added first. Keep one pending entry per source photo and row, with the sale date, location, item, quantity, amount, and reason. When a sale is confirmed recorded, update the extraction with the invoice and remove it from the pending list.
- Record all ready sales from one photo together on one Prokip invoice. Prokip invoices have one stock location; if rows use different locations, group by location and report the split. For a pending row, note the existing invoice for that photo and stock location when known. When the row is ready, edit that invoice and verify the other lines, payments, and new total. Avoid duplicating posted lines.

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
- **Avanti Black 100 ml:** This is the `Avanti for him` item (Tanke SKU 4256653). The user confirmed it on 15 December 2026 for Tanke 14 December row 3. Keep the written amount, even when it is below the listing price.
- **Shamokey summer scent 25 ml:** This is the `SUMMER SCENT 25ML` item (Unilorin SKU 4298698). The user confirmed it on 15 December 2026. Keep the written amount.
- **Candy storm spray 250 ml:** This is the `Storm Men/Ladies 250ml` item (SKU 6219534). The written prefix Candy is part of this listing.
- **Genie 9am Rebel 25 ml:** This is the `Genie O clock` item. Use Tanke SKU 4334117 when the row is in Tanke; Extra Goods SKU 6220690 and Unilorin SKU 4334147 are the same product at those locations.
- **Fantasy Perfume 50 ml and 55 ml:** Both sizes are recorded under the shared 50 ml item. Treat them as equivalent for matching and retain the actual invoice label, which appears as `Fantacy Perfumes 55ml` on invoice #1681. Report any difference in amount separately.
- **Khamrah 50 ml (Agabson):** Also check the alternate Khamrah 50 ml item (`Khamra 50ml Genie` on invoice #1681). It is used for Agabson sales to offset earlier entries recorded under the Agabson item by mistake. Keep the handwritten brand and the actual Prokip label.
- **Burmi Oud (Almas) and Naseem oils:** For the same product, 6 ml and 8 ml can be recorded under either size when only one size has a Prokip listing at that location. Use the matching size when both are listed. Preserve the size written in the photo and the size used on the invoice.

## Recording tool

- Use `prokip_record.py` in this folder to post an invoice. It logs in, finds the product, checks stock, posts the invoice and prints the new invoice number and link.
- `python3 prokip_record.py find "summer scents" --store tanke` lists products that match a name.
- `python3 prokip_record.py post spec.json` shows the lines and totals first. Add `--yes` to post.
- `python3 prokip_record.py list 2026-12-12 --store tanke` shows the invoices already made that day.
- One spec file holds one invoice run. Put `"store"` on a line when the sale comes from another stock location.
- `.prokip-login` holds the login in two lines. Keep it private and never copy it into a record.
