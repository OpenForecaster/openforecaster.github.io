# Parent execution log — July 13, 2026

## Preflight

Re-read market state: **252 total / 227 active / 25 resolved**, with q362674 = Brent Taylor removed. The initial July 13 registry was **227/227**, exactly equal to active IDs. There were no July 13 harness submissions before execution.

Read all three research sources:

- `updates_general_2026-07-13.json`: two exact-baseline records, q666563 and q803035.
- `updates_sports_2026-07-13.json`: three changes, q935518, q607314 and q524604; six exact-baseline checks.
- `parent_secondary_2026-07-13.json`: one change, q329053; one exact-baseline check, q149811.

`merge_daily_updates.py --date 2026-07-13 --no-harness` passed with **three sports updates + one parent update**, zero general changes and **nine unchanged entries ignored**. Detailed evidence and source URLs/dates remain in the corresponding research JSON/Markdown files.

## Harness submissions

Four independent calls each returned `Prediction recorded`:

| qid | Final outcomes |
|---|---|
| 329053 | Nvidia **0.90**, Apple **0.085**, Alphabet **0.014** |
| 524604 | Szymon Marciniak **0.25**, Maurizio Mariani **0.23**, Slavko Vinčić **0.08**, Espen Eskås **0.05**, Alireza Faghani **0.035** |
| 607314 | Yordan Alvarez **0.12**, Kyle Schwarber **0.115**, Junior Caminero **0.11**, Juan Soto **0.085**, Bobby Witt Jr. **0.065** |
| 935518 | France **0.59**, Spain **0.41** |

The referee and All-Star named sums are deliberately below one: 0.355 and 0.505 respectively remain for real omitted candidates and reporting uncertainty. No final appointment or All-Star MVP result was asserted.

## Reconciliation

`merge_daily_updates.py --date 2026-07-13 --apply` succeeded:

```text
active=227
covered=227
harness_records=4
qids=[329053, 524604, 607314, 935518]
registry_written=true
```

A separate audit verified:

1. `submissions_2026-07-13.json` has 227 unique qids, exactly matching the current active market set.
2. `predictions/2026-07-13.json` has exactly four unique records, identical to the four expected qids and exactly equal in outcome keys and probabilities to the merged registry.
3. Every active forecast has one to five real non-placeholder outcomes, finite positive probabilities and total mass at most one.
4. q362674, q742225 and q897546 are all absent from submission/registry.
5. Championship and third-place probabilities satisfy all required semifinal-branch bounds, including France/Spain's updated branches.
6. Tomorrow's four deadlines retain active forecasts, with the intended updates and residuals preserved.

### Snapshot handling

The first independent script additionally asserted that `market.csv.my_prediction` had already changed inside the same session. That isolated assertion failed. `market.csv` is the authoritative daily active-set/start-of-day prediction snapshot, not an intraday receipts ledger. The four accepted harness records and merged registry matched exactly; the merger's required harness agreement passed. The extra mid-session snapshot assertion was removed rather than treated as a failed submission.

July 13 is fully reconciled. Await `next_day()` to see refreshed predictions and newly resolved questions.
