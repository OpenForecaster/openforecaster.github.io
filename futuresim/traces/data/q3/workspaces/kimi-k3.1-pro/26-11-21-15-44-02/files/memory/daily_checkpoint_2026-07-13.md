# Daily checkpoint — July 13, 2026

## State and coverage

- `market.csv` contains **252 questions**, **227 active**, **25 resolved**.
- q362674 resolved **Brent Taylor**; it was removed from today's active coverage and no resolved question was submitted.
- Inherited all 227 eligible forecasts before research and verified exact active-set equality.
- Evidence cutoff was **July 13 inclusive**. No July 14+ event or result was used.

## Research and updates

- Completed parent-led imminent sports review, parent secondary checks, and delegated bounded general review.
- Four genuine updates: **q329053**, **q524604**, **q607314**, **q935518**.
- Nine documented exact-baseline records were validated and filtered from submission: two general, six sports, one secondary.
- General q666563 and q803035 remain unchanged. Pyongyang/Beijing meeting distinctions, New York's still-unsigned bill, municipal pauses and the actual December 31 moratorium deadline were checked literally.
- Parent secondary q149811 remains unchanged: wildfire damage, heat alerts, evacuations and climate-emergency language are not the exact national emergency declaration.

## Submitted distributions

- q329053: Nvidia 0.90 / Apple 0.085 / Alphabet 0.014; named sum 0.999.
- q524604: Szymon Marciniak 0.25 / Maurizio Mariani 0.23 / Slavko Vinčić 0.08 / Espen Eskås 0.05 / Alireza Faghani 0.035; named sum 0.645.
- q607314: Yordan Alvarez 0.12 / Kyle Schwarber 0.115 / Junior Caminero 0.11 / Juan Soto 0.085 / Bobby Witt Jr. 0.065; named sum 0.495.
- q935518: France 0.59 / Spain 0.41.

The unallocated mass in open-ended markets remains available to real omitted candidates and, where relevant, no qualifying event. Retained referee pools and All-Star batting orders are evidence about probabilities, not completed award decisions or match results.

## Closure verification

- No-harness preflight: **227/227 active coverage**, four expected changed qids, nine unchanged evidence entries ignored.
- Four MCP calls returned `Prediction recorded` for the exact four qids.
- `--apply` merger wrote the daily registry and agreed exactly with then available harness records.
- Independent `predictions/2026-07-13.json` audit: **four unique records**, all active, exact equality with merged registry values.
- Full registry audit: **227 unique qids exactly equal to active set**, every distribution has at most five non-placeholder named outcomes, positive finite probabilities, and sum at most one.
- q362674, q742225 and q897546 are not in the merged registry or submissions.
- Tomorrow's four metadata-deadline questions were reviewed: q607314 and q935518 updated; q666563 and q803035 retained with 0.07 and 0.19 residual respectively.
- World Cup championship and third-place fields remain exhaustive across the four live teams; every named probability is below the necessary semifinal win/loss branch after the France adjustment.

`market.csv` is a start-of-day snapshot and need not immediately reflect today's accepted harness calls. An extra audit assertion assuming instantaneous intraday refresh failed on that static field only; the actual harness file and registry matched exactly. Final acceptance/coverage audit otherwise passed without exception.

Ready to call `next_day()` after the execution note and strategy append.
