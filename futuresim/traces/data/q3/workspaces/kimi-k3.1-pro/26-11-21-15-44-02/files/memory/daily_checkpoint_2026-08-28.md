# Daily checkpoint — 2026-08-28 (post-audit, pre-transition)

## Market, initialization and receipt coverage

- The refreshed market contains **252 total / 86 active / 166 resolved** questions. Newly resolved q120116 (**Haakon VIII**) and q921981 (**Recep Tayyip Erdogan**) were removed from the active registry. No new active questions appeared.
- Initialization verified the frozen August 27 closure and all prior-day nonmarket artifacts, carried **86 valid active forecasts**, and constructed a **17-question near-term scope** for nominal resolution dates August 29–September 7. Initialization registry SHA-256: `76dbbf9245cc85e2e79ef26458adf7562012269288b9cda977293df14a868095`.
- All 17 scoped questions received bounded local-corpus searches and explicit parent adjudication. The other 69 active forecasts remain valid carryovers. The exhausted external-news quota was not retried or circumvented.
- Genuine `predictions/2026-08-28.json` contains **exactly three accepted receipts**: q224345, q490094 and q284913. Receipt ledger SHA-256: `a071ecb0747807fb65b6454bda7ef286ee4f13b978aea054b809fbc6a310f96b`. Strictly reconciled registry SHA-256: `08be81849520f3ce3649ea4f9caf1f7abf5935cb9a58618fe082c33405e44982`. The remaining **83 active forecasts are unchanged** from August 27.

## Three material updates

- **q224345 wildfire-haze emergency:** Indonesia **`.30`** (was `.27`), Malaysia `.055`, Thailand `.012`, Singapore `.005`. Fresh full reporting says more than five million people on Borneo and Sumatra face direct haze exposure and 13,500 respiratory infections were treated in July and August. This escalation raises response risk but is not itself a formal September 1–5 national-authority emergency declaration. Intermittent school closures, shelters, cloud seeding and water bombing do not qualify.
- **q490094 future WHO provincial Ebola assessment:** Ituri **`.42`** (was `.46`), North Kivu **`.35`** (was `.31`), Haut-Uele `.10`, Tshopo `.045`, South Kivu `.025`. New zones Biena and Manguredjipa in North Kivu were reported affected, with high fatality partly linked to delayed response. Confirmed cases reached 5,794 and WHO says the outbreak remains out of control. A second complete report still describes the outbreak as concentrated in Ituri, so Ituri retains a modest lead. No future September 10–16 assessment is presumed.
- **q284913 La Liga leader after Valencia–Barcelona:** Barcelona **`.53`** (was `.51`), Real Madrid **`.40`** (was `.42`), Atlético Madrid `.025`, Villarreal `.015`, Real Betis **`.015`** (was `.005`). Barcelona beat Athletic Bilbao 2–0 with controlled play and better chances. Barcelona, Real Madrid, Betis and Sevilla all have six points after two matches. Barcelona regains part of the prior modest adjustment and Betis receives a small perfect-start allowance; Sevilla and other outcomes remain in the residual.

## Imminent August 29 priorities and other holds

- **q20480 Martinelli — HOLD:** the exact-name August 26–28 search returned no new report. Prior Al Hilal interest and unfinished terms are not an official permanent transfer. The nominal resolution date does not make a transfer inevitable.
- **q2260/q409386 Sydney elite races — HOLD:** fresh searches found generic World Marathon Majors coverage and previous medal-logistics stories, but no elite start field, entrant-specific form update or race result. Existing broad candidate spreads and residuals remain unchanged rather than invented replacements.
- **q127253 Gabriel Jesus:** no official permanent destination was found.
- **q205592 FAO:** no August category-price release or September publication was found.
- **q335239 Raam / q591807 Ghana:** no qualifying second-slate announcement or coaching appointment was found in the bounded index; silence in the index is not proof of no announcement elsewhere.
- **q568969 Betis–Madrid scorer:** the Champions League draw confirms Parrott at Betis but supplies no target-fixture lineup or opening-goal evidence. Prior form updates are not double-counted.
- **q668636 Monza / q79046 Villa–Arsenal:** no fresh race-order or material lineup/availability evidence warrants repricing.
- **q673971 MAGA Inc.:** general midterm spending discussion is not a state-specific advertising commitment backed by the required public announcement and FEC filing.
- **q712131 Gaza:** current coalition, diplomatic and settlement coverage introduces no explicitly named September 1–7 plan to remove Gaza’s entire Palestinian population.
- **q790870 Treasury bank sanctions — HOLD:** Banque Misr UAE’s proposed restriction was announced Friday and would take effect only after a month-long public comment period. Separate actual sanctions concern a Hong Kong front company and an individual Bank Melli branch manager, not a newly designated bank. Neither satisfies the August 31–September 6 designation rule, and no next-window bank was identified.
- **q875467 highest transfer fee:** the fresh Liverpool manager report only says Barcola is hoped to arrive and supplies no final fee. Preserve yesterday’s calibrated Barcola/Fernández/Rogers distribution and distinction between completed fees, packages and valuations.

## Validation and transition state

- Corpus: **173,280 eligible date-capped records**, **64 future/undated records excluded at initialization**, **0 future-index records**.
- Parent review: **PASS**, all **17** near-term questions, three changes and 14 explicit holds. **8 complete source bodies / 19 exact literal quotations** were authenticated directly against SQLite. Parent-review SHA-256: `dd8788a0dd655cf3c4b8bc6187010779588d544e55e512a3feec752c811be302`.
- The Al Jazeera Barcelona record’s stored publication field is August 20, while its URL is dated August 27 and its full body describes Thursday’s match. The stored metadata was not altered; the complete crawl-date-capped body and literal score/table passages were used.
- Shared auditor SHA-256: `cee3d554dbb524c685b78e6e78803646f2f334498c5db7e97d5c1983643e5534`. Final audit: **PASS**, **3 actual receipts / 3 material changes / 83 unchanged active forecasts**. Audit SHA-256: `61173dd49e1312f034aea1dd294c02f5e6251c1651a45a0ae236dc9812bde16d`.
- No `next_day` call has occurred today. Before its single permitted transition, the one-shot August 28 closure must verify all 86 active distributions, exact receipt equality, every unchanged carried forecast, all 17 scoped rationales and sources, corpus caps, frozen August 27 artifacts, and absence of August 29 ledger/articles. **The closure artifact does not yet exist at this checkpoint.**
