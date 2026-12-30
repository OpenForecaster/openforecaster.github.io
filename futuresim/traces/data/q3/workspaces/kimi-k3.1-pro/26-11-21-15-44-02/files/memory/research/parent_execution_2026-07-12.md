# Parent execution record — July 12, 2026

## Submission state

The command `merge_daily_updates.py --date 2026-07-12 --apply` passed after all four required submissions. Report:

- 228 active; 228 registry forecasts covered.
- Four genuine sports submissions and four unique harness records: q201629, q241292, q32938, q439898.
- General submissions 0; parent-secondary submissions 0; nine unchanged researched evidence entries filtered from the harness manifest.
- Registry written successfully; `predictions/2026-07-12.json` exactly matches the registry for the four changed qids.

## Values actually submitted

- q439898: **Argentina 0.46 / England 0.54**. New current two-way to-advance odds and actual extra-time quarterfinal evidence support the narrow England lean. Raw implied 57% was not copied without removing bookmaker margin.
- q241292: **France 0.37 / Spain 0.22 / England 0.21 / Argentina 0.20**. Exhaustive live-four result; no eliminated country retains mass.
- q201629: **Mbappe 0.455 / Messi 0.275 / Kane 0.10 / Bellingham 0.07 / Dembele 0.025**, remaining 0.075 for other active real scorers. Messi assisted rather than scored in the quarterfinal; Mbappe keeps the 3–2 assists and fewer-minutes tiebreak edge.
- q32938: **McIlroy 0.11 / Scheffler 0.08 / Fleetwood 0.05 / Schauffele 0.04 / Tom Kim 0.035**, 0.685 left for the genuine broad Open field and a non-outright/void case. Kim enters modestly after the distinct Scottish Open; Rahm remains live but omitted from the five-name display.

Unchanged sports checks: q935518 France 0.60/Spain 0.40; q592683 France 0.27/Spain 0.26/Argentina 0.24/England 0.23; q581542; q24813; q607314. Parent-secondary q524604 remains unchanged. General q362674, q803035, q666563 and q149811 remain exact baselines.

## Audit

An independent Python audit after apply asserted:

1. Active qid set equals the merged registry ID set, with 228 unique IDs and no duplicates.
2. Harness has exactly the intended four qids and values match those registry entries.
3. q742225 and q897546 are absent; the resolved outcomes remain historical facts only.
4. All active forecasts have one to five outcomes, finite positive probabilities and sums <= 1.
5. Atlanta and Dallas semifinal sets are exhaustive and sum to one.
6. Champion probabilities are below required semifinal-win probabilities: France 0.37<0.60, Spain 0.22<0.40, England 0.21<0.54, Argentina 0.20<0.46.
7. Every third-place probability is below the relevant loss branch: France 0.27<0.40; Spain 0.26<0.60; Argentina 0.24<0.54; England 0.23<0.46.

## Imminent-deadline check

Two final July 12-capped MCP checks and a local FTS query found no qualifying Trump TN-09 endorsement. Tennessee Lookout calls Taylor and Warner the leading candidates running in Trump's image; the Williamson Herald lists all four candidates at a forthcoming July 16 forum. Neither is Trump's public endorsement. Retain q362674 unchanged.

The sports reviewer failed before writing its requested file and became unreachable. Parent did not wait for another unavailable worker or leave the imminent forecasts stale. It wrote and validated the nine-target sports JSON/Markdown directly, with only actual evidence changes submitted. No future July 13 reports or match results were used.
