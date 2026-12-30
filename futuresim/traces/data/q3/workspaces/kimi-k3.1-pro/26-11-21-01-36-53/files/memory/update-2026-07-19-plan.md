# July 19 desk plan

Evidence cutoff **2026-07-19 inclusive**. Simulation date controls; host OS/current date irrelevant, native web prohibited. `market.csv` and every prediction file remain read-only. Actual `next_day` result: 208 active, 44 resolved. Verified from current market and chronological latest-wins authoritative files: **208/208 active covered, 252 lineage, 25 dated files before first July19 write**.

## Newly resolved / never re-submit

- q201629 Kylian Mbappe: last forecast .95; final-day Brier about +.99, TW+38.94. Bronze brace/assist forecast held through official award.
- q241292 Spain: last .59; Brier about+.66, TW+29.36.
- q556116 Lewis Hamilton: last Hamilton .14 / Russell .86; Brier−.48, TW−1.40. Underdog occurred after qualifying-based revision; no hindsight rewriting of race uncertainty now.
- q581542 Rodri: last .05 behind Messi .87; Brier−.66,TW−23.49. Pre-final futures should have been cross-checked against joint final/champion candidate probabilities, not treated as nearly deciding a voted tournament award.
- q927657 Anas Khattab: final field included only .055, Brier about−.53,TW+47.01. Do not repeat successful portion as if final field correct. Unofficial/differing government-office reporting should not collapse an existing serious incumbent/alternative to .05 without required source confirmation. National Security Bureau vs General Intelligence remain distinct.

Cumulative TW reported **619.54**, mean Brier .043, accuracy .071 (44 resolved). These are performance diagnostics, not evidence for new probability edits or forecast-history modifications.

## Disjoint scopes

- Sports agent: 31 inherited sports plus q259249,q969395 = **33**. Owns its accepted-only manifest `/memory/accepted-2026-07-19-sports.json`. Excludes parent q605/q875/q918 and near q988 etc. Prior context update-2026-07-18-sports.md but actual lineage controls.
- Near agent: inherited 22 less resolved q927657 and parent-owned q605397 = **20**. Owns `/memory/accepted-2026-07-19-near.json`. No sports or parent submissions.
- Parent: q605397,q875467,q918398,q903529,q126882,q709570,q202511,q844962,q971524,q565579 plus unassigned top local leads/other event gates. Owns `/memory/accepted-2026-07-19-parent.json`.

No child calls next_day. Main alone reconciles exact successful writes and calls next_day once after completed review.

## Priorities

1. **q605397**, only July20 nominal gate: CURRENT literal France .49 / China .14 / India .075 / UK .055 / Turkey .045, not inherited Canada/Brazil shorthand. First actual Trump invocation Section338 (Tariff Act1930) targeting country announced by Aug18. Generic threats, Sections122/301 and analogues don't qualify. Date window does not justify manufacturing an invocation.
2. **q249565**, July21 gate: actual permanent top commander Drapatyi .27/Biletskyi .24/Budanov .19/Hnatov .075/Zaluzhnyi .025. Candidate proposals vs formal office difference.
3. **q875467** Monday Rogers medical/completion, £117m competed against incoming window fees. q617 actual Vozinha completed signing, q981 actual LeBron choice, q126 specific verified first destruction report, q988 coach formal appointment or genuinely changed race, q918 actual official venue announcement.
4. Today's actual Belgian GP informs exact separate future F1 events, not copied events; Sindhu's Japan Open win informs but is not Asian Games round; Ryan Fox Open win informs but is not St Jude winner. Completed India/England ODI doesn't answer future ZimbabweT20 or Pakistan third Test. Do not use keyword false matches as event outcomes.
5. Current local file indexed **1,884** eligible July19 articles; saved228 candidate hits to news-priority-2026-07-19.json. Structure includes multiple article leads per qid, not one unique count. Other new leads need actual criteria filtering. Venezuela/outbreak/floods/haze etc future windows remain distinct. q712 Gaza plan September1-7 and whole population not current settlement march. q339 future July22-29 window. q565 Singapore headline not Japan Q2. q540 Rohit hundred/photo not own public last-World-Cup declaration. q128 etc no artificial no-event answers.

## Close procedure

Combine actual accepted receipts only; no silent memory ledger substituted for API receipt. Merge disjoint sports/near/parent manifests; assert their merge equals expected and every actual July19 prediction row exactly, qids unique, active, outcomes real (max5), finite nonnegative, sums<=1. Confirm 208 active coverage and252 lineage. If first accepted write occurs expect prediction-file count26. Don't force one if no material evidence changed forecasts. `python -I .../scripts/validate_daily_close.py --today 2026-07-19 --expected .../memory/accepted-2026-07-19.json`. Empty-accept edge requires changed validator or explicit independent equality/coverage check, not a fabricated write. Never modify authoritative records. Update MEMORY after close, then exactly one next_day.
