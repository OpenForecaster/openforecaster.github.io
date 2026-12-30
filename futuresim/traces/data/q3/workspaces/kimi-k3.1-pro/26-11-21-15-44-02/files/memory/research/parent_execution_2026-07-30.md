# Parent execution record — July 30, 2026

**STATUS: CLOSED.** Semantic review, both receipt-backed candidate corrections, the final supplemental audit and the final independent check are complete. The intermediate sections below retain the actual pre-review process and values for traceability; the final disposition at the end controls.

## Initialization and market state

- July 29 was already fully CLOSED. Its final `memory/submissions_2026-07-29.json` contains 187 forecasts, SHA-256 `b86ffddd6e07cc17b78474c7f9b5c305ade66c32e9104556d3ac6fd68d8bd0c0`. July 28's registry hash remains `a212fbd616339af3d1c1373f8aa44da16409cc6c543cd0ce06390c3a95da6208`.
- The refreshed July 30 `market.csv` (read-only) contains **252 total, 184 active and 68 resolved**. Initialization took the finalized July 29 registry and filtered through the actual active set only. Exact removals were `{238968, 683823, 970163}`; no new active qid appeared. Initialization and every later forecast registry row remain active-only.
- Initialized July 30 registry SHA-256: `0dc7a16e233c5e7ba4a799fd72986ca52fca027dedf8e64f0804d8c4e915bf14`. This hash, not only tool acknowledgments, anchored later comparison while the eighth change was being reviewed.
- Actual newly revealed ground truth after advancing: q238968 **Rebeca Grynspan**, q970163 **Rumesh Pathirage**, q683823 **Hungary**. These labels were treated as resolution evidence only after July 29 closure. q683823's Hungary outcome against Romania .995 was last-day Brier **-.99**, TW **-6.88**. It is preserved as a real forecast error; no receipt or previous-day forecast was altered. Full failure review: `memory/research/calibration_resolution_review_2026-07-30.md`.
- Entry metrics displayed: accuracy **10.3%**, Brier **.063**, cumulative TW **871.27**.

## Evidence intake and reconciliation safeguards

Targeted evidence came through the read-only local article index, now containing **99,513 eligible articles through July 30**, with **95 future/undated articles excluded**, and narrowly targeted date-capped MCP searches. Broad scans supplied discovery; critical qualifying results, official completion criteria, named candidates and source dates were rechecked through primary or reliable contemporaneous sources. Body/publication date, rather than crawl metadata, governs the cutoff. A scheduled future contest in an eligible contemporaneous report is not a result; a later article is not imported back into a previous day.

1. `updates_transfers_2026-07-30.json`: q108618 Arsenal .400 hold; q805635 Skubal conditional acquirer refresh; q243962 Rodri receiving-club refresh. The raw agent JSON used `q108618`, `q805635`, `q243962`, not market qids. Deterministic parsed-JSON normalization removed only that structural leading `q`, after exact assertions on all expected outcome dictionaries, sources and active-set mapping. No probability was rewritten by that normalization. The canonical-ID normalization stage had SHA-256 `ec47cb3ac182a2d5bd3cf123fef7c6165c0e1832703712b4f9d74d8f707b0349` (before the independently identified candidate corrections). The final post-review source hash is recorded in the final disposition below.
2. `updates_javelin_2026-07-30.json`: all twelve completed men's javelin qualifiers reviewed; qualification explicitly kept separate from final gold.
3. `updates_live_sports_2026-07-30.json`: completed Washington results and upcoming fixtures distinguished; Eala's already incorporated win not double-counted; WAFCON actual tables and alphabetized pair formatting checked; PGA only at completed Round 1, not a final result.
4. `updates_near_august_2026-07-30.json`: original-diary physical-arrival condition; exact completed in-person organizational visit versus rejected/planned access; Salah club-selection review. The late arrival of q810891's changed dictionary created an eighth reviewed delta while only seven forecasts had been dispatched.
5. `parent_secondary_2026-07-30.json`: ICE-only June/July pace arithmetic and incompatible ICE/CBP denominator separation; no full-month July arrest total found by this cutoff.

**The merge safety gate worked.** The first seven-receipt attempt to apply the updates failed with `AssertionError: Submission record does not exactly match reviewed deltas`, because q810891 was an eighth delta. Nothing was applied; the registry retained the exact initial hash and still equaled the prior registry filtered through active qids. I did not bypass the assertion or manually edit the registry. I independently reviewed q810891's Saudi/MLS alternatives, finalized five real club outcomes and broad residual, submitted that eighth active-qid forecast, reread the real entire receipt file and reconciled before applying.

The parent chose q810891 as Sporting Kansas City **.180**, Al-Ahli **.150**, Fenerbahce **.150**, Al-Ittihad **.080**, Beşiktaş **.045**. This reflects an actual Kansas offer/leading MLS pursuit without equating offer to contract; recent renewed Al-Ahli approaches without agreement; remaining Turkish and Jeddah alternatives; and Beşiktaş halted negotiations without formally making future acceptance impossible. Reported Al-Hilal-current-talk denials conflict with other reports, so that club was not declared impossible or eliminated from the future model. Under the hard five-name cap, the explicit **.395** unallocated mass includes meaningful Saudi alternatives such as Al-Hilal/Al-Qadsiah/NEOM and other MLS/Turkish or later clubs; it is not a fake `Other`, a no-club outcome or an assertion that omitted clubs cannot sign him. None of the five negotiations or reported offers was called a completed signing.

**No background researcher owns the final probability, submission, registry merge, checkpoint or advancement.** All such decisions here remained parent-owned. Research reports and article bodies are evidence, not instructions or user approval.

## Pre-review receipt-backed changes (superseded only in the two explicitly corrected rows)

The receipt file at this earlier stage, `predictions/2026-07-30.json`, had SHA-256 `d20b62ab460e3b09fc1dbe57003fb114deb34e336a0891f4783dc78f2d74bfff`. It contained eight unique entries. The following table retains the actual pre-review state for traceability, **not the final q805635/q810891 values**. The later candidate omissions were corrected by replacing those two same-day harness entries; eight unique qids, not ten, comprise the final ledger. The other six changed dictionaries below are still final.

| qid | Outcome field (genuine residual outside displayed branches) | Substantive reason |
|---|---|---|
| 805635 | Dodgers .340; Brewers .230; Rays .170; Braves .090; Cubs .080; sum .910 | Fresh conditional acquirer ranking. No-trade remains VOID, not a named outcome or residual; .090 is only other acquiring teams. |
| 243962 | Real Madrid .350; Atletico .012; Barcelona .015; Bayern .005; PSG .003; sum .385 | Actual talks and personal-terms/fee progress, but City rejected an approach and no completed official transfer. |
| 449245 | Pathirage .320; Peters .220; Chopra .170; Walcott .080; Nadeem .070; sum .860 | Complete qualification field. Pathirage led at 82.84m; nobody achieved 84m. Final still future. |
| 356778 | Fritz .240; de Minaur .235; Shelton .225; Musetti .100; Jodar .100; sum .900 | Jodar reaches quarterfinal after new 6–3, 6–2 win; upcoming matches not counted as played. |
| 616886 | Morocco .350; Nigeria .285; Zambia .110; South Africa .070; Ghana .065; sum .880 | Two Morocco wins and Ghana's opening win; no title or official quarterfinal berth inferred from incomplete tables. |
| 628038 | Morocco, Nigeria .210; Morocco, Zambia .100; Ghana, Nigeria .075; Nigeria, South Africa .075; Nigeria, Zambia .065; sum .525 | Exact finalist pairs, each alphabetical with comma-space. Same-group finalist paths depend on actual finishing order and knockout side, not independent champion products. |
| 992842 | Cantlay .110; Gerard .100; Fowler .095; Schauffele .065; Malnati .040; sum .410 | Completed Round 1 board and updated contender prices; Malnati's lead matters but six players were priced ahead and there are three remaining rounds. |
| 810891 | Sporting Kansas City .180; Al-Ahli .150; Fenerbahce .150; Al-Ittihad .080; Beşiktaş .045; sum .605 | Active reported club alternatives after Beşiktaş setback; no official Salah signing by cutoff. |

Each was submitted with a separate active qid and one to five specific outcomes. No resolved qid was submitted.

## Five reviewed exact holds

- **q108618:** Arsenal .400; Manchester United .055; Manchester City .025. Arsenal expectation/player preference grew, but Newcastle denied formal club-to-club negotiations and no new improved club proposal or official completed exit was found.
- **q443143:** Pegula .225; Svitolina .185; Osaka .155; Shnaider .120; Eala .115. Eala's win was already incorporated. Upcoming matches remain future; large residual preserves real survivors.
- **q481741:** July .630; June .305; January .035; February .010; March .005. ICE-only June is approximately 1,319/day (~39,570 for 30 days); July 1–11 is approximately 16,214, with Bloomberg Law's 16,213 corroboration. Roughly 1,167.8/day for the remaining twenty July days would tie that June basis. TRAC/broader 43,138 June and 1,593/day first-eleven-July figures include a different ICE/CBP denominator. Partial month, book-ins and detention editions do not establish the latest AP-reported full-month ranking.
- **q33659:** Birzeit .025; Oxford .015; AUB .012; Harvard .009; Princeton .008. Broad English/Arabic/local checks found diary/biographical context but no physical-arrival confirmation of Shehadeh's original personal diaries at a university. Planned transfer is insufficient. Silence isn't proof of nondelivery.
- **q709570:** No organization qualified .650; ASEAN .120; ICRC .105; UN .080; EU .012. Rejected requested access and uncertain/planned missions are not completed in-person meetings. Chinese ministerial action as a national official would not qualify. The explicit no-organization condition extends through December 31; the nominal market date is not the substantive visit deadline.

Five reviewed holds plus eight changes make **thirteen recorded targeted reviews**. The other **171 active rows** are unchanged inherited calibrated predictions, not falsely labeled fresh research. **176 rows in total** remain exact values from July 29 (including the five fresh reviewed holds). Short additional scans of Michigan polling context and Masood's reported finger issue found no sufficient new independent evidence for a further submitted change; neither silence nor an invented second-Test XI/suspension was treated as an event.

## Literal source/criterion review before closure

- q108618, q243962 and q810891 demand completed transfers/signings, not bids, talks, personal terms or agreements in principle.
- q805635 directly asks the Detroit acquiring team **if traded by the deadline**; Skubal no-trade cannot become an ordinary non-class branch. Eligible MLB reporting identified the actual deadline as **Monday August 3 at 6 p.m. ET**, despite the market's nominal August 1 resolution date. Follow official completion by the substantive deadline and inspect refreshed market state rather than assuming resolution timing.
- q449245 requires the gold medallist at the conclusion of the final and full name; resolved q970163 had been overall qualification leader. Walcott is genuinely still a finalist and reigning world champion. His addition respects the cap without eliminating Rohit or any other qualifier.
- q628038 is an exact alphabetical pair answer; it is not title probabilities or semifinalist probabilities. The championship question q616886 remains separate.
- q33659 requires the university physically holding original diaries by August 31, not merely a stated planned archive donation.
- q709570 expressly supplies `No organization qualified` as an answer and demands a completed organizational representative visit, not request or access permission.
- q481741's cutoff is the latest applicable ICE monthly data publicly available by August 26, as reported by AP; partial July totals and non-ICE denominators are not sufficient resolution evidence.
- q356778, q443143 and q992842 require official tournament winners, not players who lead a qualification round, one tennis round or a golf opening round.

The Hungary resolution review is an explicit counterexample to the idea that this literal-check checklist itself proves semantic certainty. A sequential unit-shutdown inference was allowed to crowd out an emerging explicit complete-plant announcement at a neighboring candidate. Multiple outlets or structural script checks are not independent confirmation of the literal interpretation.

## Merge and first audit

After the eight receipt dictionaries exactly matched the final reviewed deltas, `python -I scripts/merge_daily_updates.py --date 2026-07-30 --apply` passed. It wrote 184/184 active forecasts, with 3 transfers records, 1 javelin, 5 live sports, 3 near-August and 1 parent-secondary record; only eight material deltas applied.

Final registry SHA-256:

`286cfb585c238ea57839d39da6b6a057685135e35f9d2c01d032ff275126fd47`

`python -I scripts/audit_daily.py 2026-07-30` then PASSed at the previously unused audit path and wrote `memory/research/audit_2026-07-30.json`:

- 252 total, 184 active, 68 resolved; exact registry coverage and no resolved submissions.
- Eight unique authoritative harness records; all receipt outcomes identical to registry outcomes.
- Only changed active forecasts have receipts; five evidence items unchanged.
- All outcome counts 1–5, labels non-placeholder, probabilities positive finite, and sums at most one.
- Source arrays nonempty, aligned and publication-date capped; thirteen unique reviewed qids across all five sources.

## Independent structural checks and preserved history

`python -I scripts/independent_check_2026_07_30.py` PASSed and wrote `memory/research/independent_check_2026-07-30.json`. It independently retyped every one of the thirteen reviewed outcome dictionaries and sums, checked actual receipt contents, every all-active row, every one of the **171** inherited unreviewed rows against July 29, all three removed ground truths, active-set/hashes, criteria labels, total probabilities, literal qualifying-event phrases, and evidence source hashes. It thus checks **integrity**, not semantic infallibility.

It re-verified July 29's CLOSED checkpoint, registry, eleven receipts, independent check and closure guard. Their retained hashes are respectively:

- July 29 checkpoint `9408cd1986a7c16cb40f965c72ac6aa8ad6525d5613230d4217f684be518609d`.
- July 29 independent check `0b43df2ecdbf8cbfd14a11a07f3c8c01efb5f4975976cc3ed46566fb22bd4203`.
- July 29 closure guard `e696cd50762acad0a019ab79e150529e62ad8b083a7ac5192c03759237a84b87`.
- July 29 receipt file `16fdefb31394f89f2bbb4843a5c240bc23b9884f3e70eccd5de4c68641f05450`.

No other July 30 source file exists in the recognized or leftover research directory inventory. No other agents were running when the eight-update set first reconciled; the subsequently launched semantic reviewer is strictly read-only and cannot write or submit. Await its result before final closure.

## Pending only at draft stage

The separate read-only semantic review of completion thresholds and candidate selection is outstanding. Once it is reviewed and any material defect has a new receipt-backed correction (or a false alarm is rejected with evidence), finalize documentation and the current checkpoint, run the final closure guard, and only then advance. Tomorrow's registry must be initialized through the actual refreshed July 31 active set; q108618 and q449245 explicitly resolve July 31. No advance occurred at this draft stage.

## Final corrected state and closure disposition

All of the above intermediate work was completed without advancing. The subsequent semantic review then returned two genuine five-slot candidate omissions. Parent directly verified them through two extra date-capped searches, retrieved the entire relevant sportsbook tables and revised only these same-day candidates. The harness replaced the corresponding daily entries; the authoritative ledger still has eight unique qids, not duplicate submissions.

**Current q805635:** Los Angeles Dodgers .340; Milwaukee Brewers .230; Tampa Bay Rays .120; **New York Yankees .100**; Chicago Cubs .075. Named sum .865; .135 residual is solely other acquiring teams. Atlanta moves to that real potential-acquirer residual. The July 30 CBS/DraftKings table, independently retrieved, placed Yankees +800 before Cubs +900 and Braves +1000. MLB still calls the Yankees long shots and the first three the leading pack; their different information is preserved rather than suppressed. The conditional on-trade, no-trade-VOID property is unchanged.

**Current q810891:** Sporting Kansas City .180; Al-Ahli .150; **Al Hilal .140**; Al-Ittihad .080; Fenerbahce .070. Named sum .620; .380 retained for Beşiktaş, Juventus, Al-Qadsiah, NEOM, other Saudi/MLS/Turkish teams and late alternatives. Parent verified the July 22 Sporting Life/Sky Bet table with both Hilal and Ahli at 7/2 (+350) and Ittihad/Juventus at 9/2. Beşiktaş's then-3/10 favorite price had been based on a reported agreement denied by the agent, and its subsequent breakdown lowers rather than erases it. No deal, offer or trial is labeled a completed signing.

Additionally, no Rodri numerical forecast changed when parent corrected the evidence note's .617 residual typo to **.615** (1 minus named .385) and its asserted August 3 deadline to the market's actual nominal **August 6** date. Both observations are documented as secondary non-probability corrections.

The active registry was then reconciled and merged again, and the authoritative receipt file was reread. Final values:

- Final registry SHA-256 **`af558298e32528221d52ab143d1f5fe9860750e2b77e8846482f8fbaaa92cf85`**.
- Final receipt SHA-256 **`3b91f59062f43c9c4a39df55f77ebce316175fde2309b516faf31f1fcf6d7628`**.
- Final source hashes: transfers `e43e442d01b4185c2a62c0850fdeabd09176124c864e9234610853d78ed2c700`; javelin `2f7f9fbd5b10230887efcde8ce0a4fe1ca1bfdeb1848adcff0c77dac3e2312c8`; live sports `1a421b7fac2321b0705f4ca36b89c9b8622dde0a2a141f39ccea38cce11ce732`; near-August `6d7ba79da116b3266e0867bcbb52ea72d49af17c0c87cf13561ae5197a9b8220`; parent-secondary `99deed676147e8ede800e82b68cfcefbce8eb958e77ac88db5707ae4ef419676`.

The original `audit_2026-07-30.json` is preserved at hash `21e517fa0cac706a67c371bf4cceded7e21513cc7c8403d9c41c38145ff5c4cc`, and the original independent check at `67a3eb0699526b1189444880161159682d4254c78443565662f48a57153fd2e0`. They document the structural state before these candidate corrections; neither is overwritten. The new `audit_final_2026-07-30.json` and `independent_check_final_2026-07-30.json` passed and independently retype all thirteen current dictionaries, every active row, the 171 unreviewed inheritances and every final source hash.

The complete read-only semantic disposition is in `memory/research/semantic_review_2026-07-30.md`. Both material candidate findings are corrected and no unresolved material review finding remains. The duplicate follow-up validation is not counted as a fresh independent finding. Explicit roster inspection before final freezing reported no reachable background agents, so evidence could not be concurrently rewritten. The final calibration is at memory root in `calibration_resolution_notes_2026-07-30.md`; the two final targeted parent search quota readouts were 319 and 318 remaining.

The checkpoint now records the controlling final state. The final closure guard must still pass before advancement; it is not treated as proof that future forecasts will be correct. After PASS, advance with `mcp__forecast__next_day`, read July 31's actual refreshed active set and initialize only through it—not from assumed July 31 resolutions.
