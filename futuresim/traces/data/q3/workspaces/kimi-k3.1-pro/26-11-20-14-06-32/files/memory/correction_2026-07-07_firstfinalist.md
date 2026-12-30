# Narrow correction — q985440 first Wimbledon men's finalist (simulated 2026-07-07)

## Scope and controls

Parent-authorized follow-up to `/agent/workspace/memory/review_2026-07-07_tennis_cricket.md`. Only active **q985440** was submitted. Its `market.csv` row was rechecked as `is_resolved=False`, empty ground truth, criterion: **winner of the first men's singles semifinal completed**. The latest accepted **q742225** record was read as relative-strength context only: Sinner .57, Djokovic .14, Zverev .11, Fritz .10, Cobolli .07, residual .01 Fery. No q742225 or any other qid submission was made; no resolved question, market file, or prediction export was touched, and `next_day` was not called.

## Initial oversight corrected

The completed review correctly found that Sinner beat **Jan-Lennard Struff 7-5, 7-6(4), 6-3** and that Djokovic subsequently beat Felix Auger-Aliassime to make **Sinner–Djokovic an actual semifinal**. It nevertheless left q985440 unchanged with **Struff .012 and Auger-Aliassime .075**, reasoning that the first semifinal's order/start was not yet official. That was the oversight: order uncertainty changes allocation among live players; it cannot preserve probability on eliminated players. Both eliminated names were therefore removed, and the entire live pool was recalibrated rather than mechanically transferring their mass to Sinner.

## Evidence and full legal reconstruction

- Same-day fresh reporting confirms Sinner defeated Struff by the score above and Djokovic defeated Auger-Aliassime **7-6(10), 3-6, 6-3, 6-7(4), 7-6(4)**; Djokovic next faces Sinner in the semifinal. Bleacher Report July 7: https://bleacherreport.com/articles/25452035-wimbledon-2026-results-day-9-bracket-winners-losers-highlights-and-day-10-schedule ; ANSA July 7: https://www.ansa.it/sito/notizie/sport/tennis/internazionali_di_tennis/2026/07/07/wimbledon-djokovic-batte-auger-aliassime-in-semifinale-ce-sinner_424bea63-e383-4e86-8e0a-0a1bb5d94122.html . The completed original review's later July 7 ESPN/TSN reports corroborate the Djokovic result and pairing.
- Wednesday remains **Zverev vs Fritz** and **Cobolli vs Fery**. Neither quarterfinal is treated as won. ESPN July 7 confirms Zverev next faces Fritz; free local July 7 Reuters OOP (`/agent/workspace/articles/2026/07/07/articles.jsonl`, line 1859) confirms Fritz–Zverev on Court One and Cobolli–Fery on Centre Court, with both future matches.
- The original review's opponent mapping, cross-checked against these reports, makes the other semifinal **winner of Zverev–Fritz vs winner of Cobolli–Fery**. Therefore the six players who can legally win the first completed semifinal are **Sinner, Djokovic, Zverev, Fritz, Cobolli, Fery**. Struff, Auger-Aliassime and Lehecka are eliminated; none receives residual mass.
- Friday order/start remains unreleased in the checked evidence. The original review's July 7 Sport report says Sinner–Djokovic is Friday on Centre Court but exact time is pending; the three correction searches did not surface an official first/second semifinal schedule. No draw ordering, court prominence or start time was guessed. This does not eliminate the four other-half contenders: either semifinal could be first completed, and each side's would-be winner is uncertain.

## Mathematical correction

Old carried submission:
```json
{"Jannik Sinner":0.59,"Novak Djokovic":0.20,"Felix Auger-Aliassime":0.075,"Alexander Zverev":0.045,"Jan-Lennard Struff":0.012}
```
Old listed mass **.922**, generic residual **.078**. Eliminated mass explicitly removed: **.075 + .012 = .087**.

The revision uses a neutral **.50/.50 schedule-uncertainty allocation between the two semifinals**, not a claim about which is scheduled first. The confirmed Sinner–Djokovic half is split strongly but not automatically toward Sinner, with Djokovic's five-hour quarterfinal included qualitatively in match-strength calibration: **.38 Sinner + .12 Djokovic = .50**. The other half also totals **.50**, spread across all four still-live paths without forecasting a quarterfinal winner: **.15 Zverev + .16 Fritz + .14 Cobolli + .05 Fery = .50**. Fritz and Zverev are nearly balanced; Cobolli is stronger than Fery but Fery remains a live path. These are first-completed-semifinal probabilities, not championship probabilities copied from q742225.

Exact one-call payload:
```json
{"question_id":"985440","outcomes":{"Jannik Sinner":0.38,"Novak Djokovic":0.12,"Alexander Zverev":0.15,"Taylor Fritz":0.16,"Flavio Cobolli":0.14}}
```
Submitted listed sum **.950**. Residual **.050 belongs only to Arthur Fery**, the sixth real unlisted live candidate. Across all six legal names: **.38 + .12 + .15 + .16 + .14 + .05 = 1.000**. No winner is preclaimed and no eliminated player is hidden in residual.

Exact accepted MCP result:
```text
Prediction recorded for question 985440: {'Jannik Sinner': 0.38, 'Novak Djokovic': 0.12, 'Alexander Zverev': 0.15, 'Taylor Fritz': 0.16, 'Flavio Cobolli': 0.14}
```

Correction ledger: **3/3 date-capped shared searches used** (all `to_date=2026-07-07`; no post-July-7 evidence), **1/1 submission accepted**, **0 search errors, 0 submission errors, 0 retries, 0 other qid calls**. Free local July 7 article discovery/reading was additional, not a shared-search call.
