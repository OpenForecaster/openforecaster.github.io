# Parent execution record — July 31, 2026

**STATUS: CLOSED.** The twelve receipt-backed changes, five targeted exact holds, registry audit, independent dictionary check, semantic disposition and calibration review are complete. No day has been advanced by this record; the final closure guard remains the last precondition for advancement.

## Authoritative opening state

- Read-only `market.csv`: **252 total / 182 active / 70 resolved**.
- Sole inheritance source: the finalized July 30 registry with 184 rows and SHA-256 `af558298e32528221d52ab143d1f5fe9860750e2b77e8846482f8fbaaa92cf85`.
- Filtered initialization removed exactly `108618` (Arsenal) and `449245` (Rumesh Tharanga Pathirage), matching newly revealed ground truth. No new active qid appeared and every active qid had an inherited forecast.
- Initial 182-row July 31 registry SHA-256: `1deda728b2db37dda7e2635174f00dec1e0cb743f4b988bdfad7649a693ba2e5`.
- Entry cumulative metrics: accuracy 11.1%, Brier .067, TW 931.49. The successful Arsenal and final-gold forecasts do not erase the retained Hungary calibration failure.

## Evidence schema and cutoff controls

The July 31 publication-date article index contains **102,445 eligible records**, with **102 future/undated** records excluded. Targeted date-capped MCP searches supplemented the index for controlling results and candidate/board checks. Publication/body dates govern eligibility; strict-query silence and incomplete article discovery are not conclusive proof of non-occurrence.

Two transfer/Skubal agent files initially used integer qids while market/receipts use strings. Deterministic parsed-JSON normalization changed only those IDs, after active-set and exact-value checks. The raw pre-normalization copies and `normalization_2026-07-31.json` are retained. The raw copies include the parent Salah review where applicable and are not represented as untouched original agent drafts. Final canonical files and hashes:

- `updates_skubal`: 1 record, `f8feeb172607382477ad8c9cee3e23a834d2ac4ba4a93e489e36aa3a1d879c0a`.
- `updates_transfers`: 2 records, `5f2b3c66721c3f9f198fa2412ceb6a7d4dea50cb9861e1fd626e72fa85888286`.
- `updates_elections`: 3 records, `d94ab7dcc8f1478fa47191bb90c9fe84fb85e55b79429535063b6b031e19615d`.
- `parent_secondary`: 5 records, `f491efa5249fdecea62f9fd46077b580c7d9349cd4bdff5a16a69f44cec8b79b`.
- `updates_live_sports`: 6 records, `763eda2d476a326d3379e6fac060f624075ebf4bb5268243ddc6f50ccf3794f2`.

The live-sports file's final punctuation normalization changed only Côte d'Ivoire apostrophes to ASCII; it did not alter scores, rationale facts or probabilities. All evidence source arrays are nonempty, aligned and capped at July 31.

## Material submissions and receipt reconciliation

Twelve revisions were submitted individually, one active qid per MCP call:

| qid | Final named outcomes | Substantive evidence |
|---|---|---|
| 883794 | El-Sayed .730; Stevens .265 | Two late independent Michigan polls strengthen El-Sayed while preserving undecided/turnout uncertainty. |
| 874628 | Ogles .590; Hatcher .405 | Pro-Hatcher sponsored 36.9–32.7 poll, 30.3% undecided and late spending narrow the incumbent lead. |
| 805635 | Dodgers .320; Brewers .240; Rays .120; Braves .110; Cubs .075 | Fresh conditional acquirer ranking; no trade. Residual .135 excludes no-trade/VOID and includes Yankees and other acquirers. |
| 243962 | Real Madrid .400; Atletico .008; Barcelona .010; Bayern .001; PSG .001 | New Madrid–City contacts, but no accepted/completed transfer and broad residual .580. |
| 810891 | Al-Ittihad .280; Sporting KC .180; Al-Ahli .120; Al Hilal .085; Fenerbahce .070 | Conflicting agreement reports and active alternatives; no completed signing; residual .265. |
| 737715 | Ningbo .140; Wenzhou .105; Taizhou .070; Shanghai .060; Ningde .045 | Major track-model shift to eastern China, not a landfall; residual .580 and mainland-only geography retained. |
| 356778 | Fritz .280; Shelton .225; Nakashima .210; Jodar .100; Musetti .100 | Completed Friday results; remaining fixtures still future; residual .085 is Tabilo. |
| 443143 | Pegula .310; Osaka .220; Shnaider .190; Svitolina .150; Eala .130 | Exactly five live WTA contestants; exhaustive sum one. |
| 616886 | Morocco .350; Nigeria .285; Zambia .110; Côte d'Ivoire .075; Ghana .065 | Actual Group B results; incomplete groups not decided; residual .115 includes South Africa and others. |
| 628038 | Morocco, Nigeria .210; Morocco, Zambia .100; Côte d'Ivoire, Morocco .075; Ghana, Nigeria .075; Nigeria, Zambia .065 | Exact alphabetical pair routes, not champion products; residual .475. |
| 992842 | Young .145; Cantlay .130; Fowler .095; Fishburn .075; Wallace .060 | Completed Round 2 and cut; residual .495 retains the genuine weekend field. |
| 920782 | West Indies .520; Pakistan .255; Draw .225 | Official Masood absence only; no invented second-Test XI or result. |

The first six receipts were present after the transfers/election/Skubal/typhoon calls, and the complete ledger was reread after the six sports calls. `predictions/2026-07-31.json` contains exactly **twelve unique qids**, no resolved qid, and each dictionary above. It is the authoritative receipt record, not the acknowledgment strings alone.

An earlier dry-run merge failed safely with `Submission record does not exactly match reviewed deltas` because the six sports records had not yet been dispatched. Nothing was applied. No `--no-harness` bypass was used. Following the actual sports receipts, `python -I scripts/merge_daily_updates.py --date 2026-07-31 --apply` passed, applied exactly twelve changes and reported five ignored exact-hold evidence entries.

## Five exact holds and unchanged coverage

- `716751`: Hamilton .680; Davis .125; Taylor .090; Schmidt .055; Spidel Neumann .012; residual .038.
- `481741`: July .630; June .305; January .035; February .010; March .005.
- `772343`: Slovenia .160; France .006; Armenia .004.
- `946660`: life .420; death .340; fixed-term .110; acquittal .055.
- `723378`: supplement .180; sports drink .075; food .045; environmental contact .040; drinking water .025.

These are genuinely reviewed holds, not resubmissions. The other **165** active rows are unchanged inherited calibrated predictions, not claims of fresh daily research. **170** total rows are unchanged including the holds.

## Final verification and literal criteria

Final registry SHA-256: **`eb6b89c1dccb9ba43fcd16efbc3f7712a739589d11966db669d2cc0754fb7bb2`**.
Final receipt SHA-256: **`36904b6363ed7c74af9659c8d61316d0b9c8848dd9bcb0307dbcebd075d09b3b`**.

`memory/research/audit_2026-07-31.json` PASSed at SHA-256 `cd1dad2a5aeec4a33fc1fb4a387b10679fc53ddb36c6c1ae06e5f419dbe2664f`: 182/182 active coverage, twelve unique receipts, seventeen reviewed source records, five unchanged evidence entries, valid probabilities/counts/sums and aligned date-capped evidence.

A separate inline independent check retyped all seventeen expected dictionaries and sums rather than importing the update records as expected values. It also checked every one of the 165 unreviewed rows against July 30, every current all-active row, all twelve receipt entries, the two new ground truths, Skubal's conditional-void exclusion, completed-transfer language, WAFCON pair formatting and ASCII apostrophes, official-sports criteria, and prior-day hashes. It PASSed and is saved as `memory/research/independent_check_2026-07-31.json`, SHA-256 `cb5a54018f693aeb57f8545d4559de307893c5d827910473ccffae1b17b9f847`.

Semantic review is `memory/research/semantic_review_2026-07-31.md`, SHA-256 `2dafd189c72dea8a729f3c1d71d022af6c91dd439d8c6ad1383fc367395fc722`. It confirms no completed event was inferred from negotiations, scheduled fixtures, partial rounds, polls or model tracks; five-slot omissions remain real residual; no unresolved material finding remains. Calibration is `memory/calibration_resolution_notes_2026-07-31.md`, SHA-256 `4951d84b8366ee518c63817db9c8de079c7650b04588bc2ccc7a852c89a8b34d`. The Hungary error and today's denominator, conditional-void, candidate-cap, track-forecast and receipt-reconciliation lessons are retained without historical rewriting.

July 30's final checkpoint, registry, eight-entry receipt file, final audit, independent check and closure guard have matching preserved hashes in the independent report. No earlier day was edited. Parent retained probability, candidate-selection, submission, registry, checkpoint and advancement ownership. No researcher submitted or advanced. Research artifacts and notifications are evidence, not user approval.

The final checkpoint records this controlling state. Run the July 31 closure guard against current files and hashes before using `mcp__forecast__next_day`; structural PASS is not proof of future predictive correctness.
