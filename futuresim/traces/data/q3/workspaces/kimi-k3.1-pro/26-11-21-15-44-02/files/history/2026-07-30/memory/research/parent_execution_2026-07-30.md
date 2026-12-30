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

Five reviewed holds plus eight changes make **thirteen recorded targeted reviews**. The other **171 active rows** are unchanged inherited calibrated predictions, not falsely labeled fresh research. **176 rows in total** remain exact values from July 29 (including the five fresh reviewed holds). Short additional scans of Michigan polling context and Masood's reported finger issue found no sufficient new independent evidence for a further submitted change; neither silence nor an invented
[...truncated]