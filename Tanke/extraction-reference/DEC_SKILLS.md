# December review rules

Read `NOV_SKILLS.md` first: its previously learned rules still apply.
New December decisions are added here through `dec_sales.py apply-review`.
Initial checkpoint: no December-specific decisions had been recorded.

## Learned from reviews

### S-001 — Confirmed December product literals: Kaly oil 5 ml (Genie), Aventus 25 ml (Summe
**Rule.** Confirmed December product literals: Kaly oil 5 ml (Genie), Aventus 25 ml (Summer Scent), Hayaati Hayan 30 ml, and Cherry incense stick (More). For the reviewed Pineapple reed diffuser #13, retain Needens as the user-supplied brand spelling and 110 ml as its size. Apply these confirmed spellings to matching future ambiguous readings, but do not bulk-change unrelated cached entries or substitute case-specific prices.
**Evidence.** User corrected #4 and #77 to Kaly, #62 to Aventus, #169 to Hayaati hayan, #200 to cherry, and #13 to Needens reed diffuser pineapple 110ml 5800.
**Source.** December user review, batch 1 (21 Nov 2026)

### S-002 — S/W is the brand abbreviation Smart World, not a 5 ml size. Expand it when the h
**Rule.** S/W is the brand abbreviation Smart World, not a 5 ml size. Expand it when the handwriting uses it as the brand suffix, while preserving independently written sizes and never copying a size from another sale.
**Evidence.** User explicitly stated #160 is S/W meaning smart world. The reviewed Berries Weekend row has no separately established size.
**Source.** December user review, batch 1 (21 Nov 2026)

### S-003 — The reviewed Touch oil #179 is Touch oil Majesyic Oud 5 ml, quantity 3 at 1,100 
**Rule.** The reviewed Touch oil #179 is Touch oil Majesyic Oud 5 ml, quantity 3 at 1,100 each, total 3,300. Preserve Majesyic exactly as supplied rather than silently correcting it to Majestic. The initial yellow/pink and Naseem reading is superseded for this entry; do not infer those descriptors for matching future readings.
**Evidence.** User wrote #179 is Touch oil Majesyic oud 5ml 1100 x3.
**Source.** December user review, batch 1 (21 Nov 2026)

### S-004 — Case-specific numeric confirmations: #44 is 3 pieces x 7,800 = 23,400; #156 is 1
**Rule.** Case-specific numeric confirmations: #44 is 3 pieces x 7,800 = 23,400; #156 is 10 x 3,666.6 = 36,666; #157 and #158 each use the explicitly supplied 3,666, not 3,666.6; #178 is 13 units at the clear source price 1,000, total 13,000; #199 is 4,500; #13 is 5,800; #40 has quantity 1. Keep original overwritten/fractional literals in written and retain the correction in the audit note. Do not generalize these prices or round the supplied precision without another user instruction.
**Evidence.** User supplied 3pcs x 7800 for #44, 3666.6 x 10 for #156 and parenthetical 3666 for #157/#158, 13units for #178, 4500 for #199, 5800 for #13 and quantity 1 for #40.
**Source.** December user review, batch 1 (21 Nov 2026)

### S-005 — For #100, the corrected product is Storm Elixir spray 200 ml and the requested r
**Rule.** For #100, the corrected product is Storm Elixir spray 200 ml and the requested row note is exactly from Tripple goods. This name/note correction does not independently resolve the amount choice; retain an amount question until the user selects a numeric amount or explicitly approves an empty amount.
**Evidence.** User corrected #100 to storm elixir spray 200ml and requested the note from Tripple goods, without selecting the proposed 2,700 amount.
**Source.** December user review, batch 1 (21 Nov 2026)

### S-006 — Retain the reviewed Aswad Leowetens 50 ml literal for #171 under the user's inst
**Rule.** Retain the reviewed Aswad Leowetens 50 ml literal for #171 under the user's instruction that other entries stay as suggested. Do not substitute a speculative brand spelling or size.
**Evidence.** The user did not replace the proposed Leowetens spelling and explicitly said others should stay as suggested.
**Source.** December user review, batch 1 (21 Nov 2026)

### S-007 — For the reviewed Azhar 24 ml #46, retain the row with an empty numeric amount an
**Rule.** For the reviewed Azhar 24 ml #46, retain the row with an empty numeric amount and put Already Packed in the note. The user identified the text as a note, so classify its monetary amount as blank: amount null, written [blank]. The original Already Packed transcription is preserved in review history. This case-specific reclassification does not erase an explicit numeric amount on another Already Packed row, such as #97.
**Evidence.** Asked whether #46 should remain with an empty amount and the Already Packed note or be excluded, the user answered: let the Already packed note be there. The preceding instruction was that other entries stay as suggested; no numeric amount was supplied.
**Source.** December user clarification, batch 1 (21 Nov 2026)

### S-008 — #100 is Storm Elixir spray 200 ml, amount 2,700, with the row note exactly from 
**Rule.** #100 is Storm Elixir spray 200 ml, amount 2,700, with the row note exactly from Tripple goods. This resolves the pending amount part of DEC_SKILLS.md S-005. Keep the source annotation as a note, not an extra sale or extra amount; this price remains case-specific.
**Evidence.** After correcting the product and source note, the user explicitly selected Yes, 2,700 when asked whether to retain that written amount.
**Source.** December user clarification, batch 1 (21 Nov 2026)

### S-009 — Show the date written in the source picture beside every numbered review questio
**Rule.** Show the date written in the source picture beside every numbered review question, including the record year. Use the cached ledger date, not the camera capture date. If a question combines review numbers from different dates, show each number and its own picture date separately so the user can trace the entry easily.
**Evidence.** User requested: you should add the picture date for each number so I can trace the easily. No sales corrections or batch approval were supplied.
**Source.** December user review format, batch 2 (21 Nov 2026)

### S-010 — Confirmed December names: Hayaati Official Crystal O/C Florence 30 ml (#232; pre
**Rule.** Confirmed December names: Hayaati Official Crystal O/C Florence 30 ml (#232; preserve O/C literally); Mousuf Alya (#245 and #364, not Alye/Elya); Genie Kaly Vardy 50 ml (#267, not Kay/Wardi); Duru Natural Blue soap (#320); Now Black 100 ml (Rave) (#326, not Palle/Paile); Official Crystal Berries Weekend 35 ml (#333); Official Crystal Angam 30 ml (#380, not Amgam); and FA Taskin concentrated perfume 6 ml (#388, not Taokin). Apply these spellings to matching future ambiguous handwriting, retaining each line's own written size, brand and amount; do not invent missing brand labels or bulk-change unrelated committed entries.
**Evidence.** User supplied corrections for #232, #245, #267, #320, #326, #333, #364, #380 and #388. #364 has no source Genie label, unlike #245.
**Source.** December user review, batch 2 (21 Nov 2026)

### S-011 — For the reviewed Qur'an #347, the source unit ml is a mistake: the user says pcs
**Rule.** For the reviewed Qur'an #347, the source unit ml is a mistake: the user says pcs is intended and explicitly requests pcs in brackets before the written ml. Record the item as Qur'an 30 (pcs) ml and explain the source unit error in the note. Keep the transaction quantity 2, stated price 12,500 and amount 25,000; do not treat the product wording 30 as the sale quantity or silently delete ml.
**Evidence.** User wrote #347 is a mistake with ml it should be pcs, so just put pcs into a bracket in front of the ml.
**Source.** December user review, batch 2 (21 Nov 2026)

### S-012 — Case-specific batch-2 numeric confirmations: Medinah Qur'an #348 is 5 x 6,500 = 
**Rule.** Case-specific batch-2 numeric confirmations: Medinah Qur'an #348 is 5 x 6,500 = 32,500, replacing the unclear source quantity resembling 6; #289 is the proposed 2 units at 1,500, total 3,000; #324 is the proposed 4,500. Preserve the original obscured/overwritten readings in written or review history and explain the confirmed correction in the note. These are not default prices or quantities for unrelated future sales.
**Evidence.** User explicitly supplied #348 is 6500 x 5 and instructed others should remain as suggested, confirming the outstanding #289 quantity and #324 amount proposals.
**Source.** December user review, batch 2 (21 Nov 2026)

### S-013 — For reviewed #363, keep the amount empty (amount null, written [blank]) as expli
**Rule.** For reviewed #363, keep the amount empty (amount null, written [blank]) as explicitly instructed. The proposed literal Kaly Yu Marshmallow 50 ml remains under the user's instruction that other readings stay as suggested; do not silently change Yu to Yum. This preserves, rather than supersedes, the shared blank-source-amount rule.
**Evidence.** User wrote #363 amount should be empty and others should remain as you suggested.
**Source.** December user review, batch 2 (21 Nov 2026)

### S-014 — The struck-through Hayaati Black #404 on 30 December 2025 is user-excluded. Keep
**Rule.** The struck-through Hayaati Black #404 on 30 December 2025 is user-excluded. Keep its original review number, source fields and review evidence in the ledger with status excluded; omit it from workbook appends, sales counts and numeric totals. Never delete or renumber cached records or replace an excluded sale with a zero/blank amount. This is a case-specific cancellation, not authority to exclude other partly struck or overwritten lines without review.
**Evidence.** User explicitly wrote #404 should be excluded. Its source quantity 4 and amount 18,000 are retained only as audit evidence.
**Source.** December user review, batch 2 (21 Nov 2026)

### S-015 — For Qur'an Medina #464, photo 22, dated 31 December 2025, the user confirmed the
**Rule.** For Qur'an Medina #464, photo 22, dated 31 December 2025, the user confirmed the overwritten amount as 6,000. Keep the original written transcription 6,[overwritten]00 and the initial reading in audit history. This confirmation is specific to #464, not a default price for other Qur'an sales.
**Evidence.** User wrote #464 is 6000. The source quantity is 1; the unit price was not stated.
**Source.** December user review, batch 3 (partial) (21 Nov 2026)

### S-016 — For Riggs Hero roll-on 50 ml #429, photo 21, dated 31 December 2025, the user co
**Rule.** For Riggs Hero roll-on 50 ml #429, photo 21, dated 31 December 2025, the user confirmed 1 unit at 2,300, total 2,300. The earlier reference to #439 was explicitly corrected by the user as a typo for #429; leave Tayiba #439 unchanged. Preserve the initial overwritten quantity reading in review history. These are case-specific figures, not default prices for other roll-on sales.
**Evidence.** Previous message: #439 is 2300 x1, #464 is 6000. User clarification: #439 was a typo error in my previous message. i wanted to type #429.
**Source.** December user review, batch 3 (number clarification) (21 Nov 2026)

### S-017 — Paper air freshner is AER Air Freshner in Prokip
**Rule.** Match handwritten `Paper Air freshner` or `paper air freshener` to `AER Air Freshner` in Prokip. Preserve the handwritten wording, quantity, and amount in the extraction and use the AER listing for the sale location.
**Evidence.** The user confirmed this match for Tanke row #4 on 10 December 2026 (1 unit, ₦1,000).
**Source.** Tanke user review (10 Dec 2026)

### S-018 — Check Extra Goods when a product is missing in Unilorin
**Rule.** For Unilorin photos, check Unilorin first, then check `Extra Goods (Both Locations)` for a product or sale that cannot be matched there. Keep Unilorin as the source location and the actual invoice location in the Prokip match.
**Evidence.** The user confirmed that `Kaly Touch Genie collection 5ml` on Unilorin row #3, 7 December 2026, uses `Touch oil 5ml` (SKU `5856083`) in Extra Goods.
**Source.** Unilorin user review, 7–9 Dec 2026 photos

### S-019 — Use the regular Ameer Al Oud 50 ml listing unless FA is written
**Rule.** Match `Ameer al Oud 50ml` to the regular listing when the photo does not specify FA. Use the FA listing only when FA is specified. In Unilorin, the regular listing is SKU `4751248`.
**Evidence.** The user confirmed the regular listing for Unilorin row #6 on 8 December 2026.
**Source.** Unilorin user review, 7–9 Dec 2026 photos

### S-020 — Saadat Naseem air freshner uses the Naseem 300 ml listing
**Rule.** Match handwritten `Saadat` or `Sadaat` Naseem air freshener to `NASEEM AIR FREHNERS 300ML` (Unilorin SKU `4298593`). Keep the handwritten wording and any written size in the extraction.
**Evidence.** The user confirmed this match for Unilorin row #1 on 9 December 2026.
**Source.** Unilorin user review, 7–9 Dec 2026 photos

### S-021 — Group sales from one photo on one Prokip invoice
**Rule.** Put all ready rows from the same photo on one invoice. If they must use different stock locations, use one invoice per location for the photo and report the split. Track deferred rows by photo and row, with the existing invoice for their stock location when known. When a deferred row is ready, edit that invoice and verify the retained lines, payments, and total.
**Evidence.** The user requested grouped posting and later edits to the original photo invoice, after noticing that some rows from one photo were posted on separate invoices.
**Source.** Tanke sales instructions, 11 Dec 2026

### S-022 — Record Special Goods sales only in the Special Goods stock location
**Rule.** Record a sale from a `Special goods/` photo only in the Special Goods stock location. Never record it in Tanke, Unilorin, or Extra Goods. When Special Goods does not stock the written item but another location does, do not post it: raise an alarm on that row, name the other location and its stock, keep the row pending, and ask the user before recording. If a Special Goods sale was posted in another location by mistake, reverse it and report the reversal. Keep the alarm on the row until the user confirms the issue: the alarm is how rep mistakes are found here and corrected in the physical store, so never drop it to make a row look clean. When the user confirms that the row is a rep mistake and the sale belongs to another store, keep the alarm flag, note the confirmation and the store that must correct its sheet, and report it.
**Evidence.** On 14 December 2026 the user asked to return the Musammam white 100ml sale that had been posted under Tanke on invoice #1731, and gave this rule. Later the same day the user confirmed that the Special goods sheet was a rep mistake and that the sale is a Tanke sale, so #1731 stood and the row kept its alarm flag.
**Source.** Special goods user review, 13–14 Dec 2026 photos

### S-023 — Victory 100ml is the Victory Elixir item; Candy storm spray is Storm Men/Ladies 250ml
**Rule.** Match handwritten `Victory Elixir 100ml` to `Victory 100ml` (Tanke SKU `6764789`). Match handwritten `Candy storm spray 250ml` to `Storm Men/Ladies 250ml` (Tanke SKU `6219534`); the `Candy` prefix is part of this listing. Keep the written wording and amount in the extraction, and use the Prokip label for the invoice.
**Evidence.** The user confirmed both matches on 14 December 2026 for row #12 of 9 December and rows #1–#2 of 13 December.
**Source.** Tanke user review, 13–14 Dec 2026 photos

### S-024 — Never move a pending Unilorin sale onto a Tanke invoice
**Rule.** Keep a pending Unilorin sale pending until Unilorin has the stock. Do not post it on a Tanke invoice, and do not move a Tanke sale to Unilorin. A cross-location invoice is allowed only for **Extra Goods (Both Locations)**.
**Evidence.** The user gave this rule on 14 December 2026, when the Be Sugar 6 ml and Zamzam Almas 6 ml Unilorin sales were offered as Tanke invoices.
**Source.** Unilorin user review, 14 Dec 2026

### S-025 — Genie 9am Rebel 25 ml is Genie O clock; Genie Monjoo mud 50 ml is Munjool Genie 50 ml
**Rule.** Match handwritten `Genie 9am Rebel 25ml` to `Genie O clock` (Tanke SKU `4334117`, Extra Goods `6220690`, Unilorin `4334147`). Match handwritten `Genie Monjoo mud 50ml` to `Munjool Genie 50ml` (Tanke SKU `6764764`, Unilorin `6801091`). Keep the written wording, size and amount; post at the written amount even when the listing price is higher.
**Evidence.** The user gave both matches on 14 December 2026. Row 11 of 9 December was posted on INV-1735 at 3,500 (listing 5,000); row 1 of 6 December was posted on INV-1734 at 4,300 (listing 6,000).
**Source.** Tanke user review, 14 Dec 2026
