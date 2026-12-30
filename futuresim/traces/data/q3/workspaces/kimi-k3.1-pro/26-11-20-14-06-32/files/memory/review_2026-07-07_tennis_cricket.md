# Tennis/cricket review — simulated 2026-07-07

## Scope, controls and accepted-call ledger

Scope exactly **985440, 742225, 846335, 562262, 131869**. Read `/agent/workspace/memory/DAILY_2026-07-07.md`, `/agent/workspace/memory/DAILY_AGENT_PROTOCOL.md`, `/agent/workspace/memory/review_2026-07-06_tennis_cricket.md`, and every assigned row's title, resolution criteria, aggregate and current forecast in `/agent/workspace/market.csv`. All five rows were checked **`is_resolved=False`**, with empty ground truth, before any forecast action.

- **CHANGED AND ACCEPTED exactly once each:** **846335, 562262, 742225**.
- **UNCHANGED, NO CALL:** **985440, 131869**.
- Used **9/9 shared searches**, every one capped **`to_date=2026-07-07`**. Local July 7 article discovery and reading were free. Search/submission errors: **none**.
- No same-value retry, duplicate call, placeholder/Other/None label, unassigned qid, `next_day`, or edit to market/prediction exports. Every submitted vector has at most five concrete legal names, numeric probabilities and sum <=1. Residuals below retain probability for a real unlisted player or an outcome that does not yet identify the required winner.

## Complete current-result reconstruction

### Women: two semifinalists confirmed; two quarterfinals remain Wednesday

Completed Tuesday quarterfinals:

- **Coco Gauff beat Jessica Pegula 4-6, 6-3, 6-3.** Gauff is the highest-ranked/highest-seeded player remaining. Reuters/local July 7: https://www.straitstimes.com/sport/tennis/gauff-beats-pegula-to-reach-wimbledon-semis-for-first-time
- **Karolina Muchova beat Naomi Osaka 7-6(4), 6-4.** Muchova reached her first Wimbledon semifinal on a nine-match grass winning streak and next meets Gauff. Reuters/local July 7: https://www.straitstimes.com/sport/tennis/muchova-downs-osaka-to-set-up-gauff-semi and WTA: https://www.wtatennis.com/news/4532083/muchova-outlasts-osaka-to-complete-grand-slam-semifinal-set-at-wimbledon

**Pegula and Osaka are eliminated.** Gauff–Muchova is an actual semifinal, not an inferred pairing.

Wednesday quarterfinals, not treated as played:

- **Marta Kostyuk vs Jasmine Paolini**, Centre Court, first match at **1230 GMT July 8**.
- **Linda Noskova vs Elise Mertens**, Court One, first match at **1200 GMT July 8**.

Reuters local July 7 OOP: https://www.straitstimes.com/sport/tennis/zverev-and-kostyuk-bid-to-continue-dominance-in-quarter-finals-at-wimbledon ; WTA bottom-half preview: https://www.wtatennis.com/news/4531880/wimbledon-2026-quarterfinal-preview-kostyuk-paolini-noskova-mertens-who-advances-to-the-final-4-at-the-all-england-club

Thus the complete six-player championship field is **Gauff, Muchova, Kostyuk, Paolini, Noskova and Mertens**. There is not yet a closed four-player semifinal field.

### Men: one semifinal pairing confirmed; the other two quarterfinals remain Wednesday

Completed results:

- **Jannik Sinner beat Jan-Lennard Struff 7-5, 7-6(4), 6-3** and is a semifinalist. Reuters/local July 7: https://www.straitstimes.com/sport/tennis/sinner-extinguishes-struffs-wimbledon-dream-to-reach-semi-finals
- **Alexander Zverev beat Jiri Lehecka 6-4, 7-5, 3-6, 7-6(6)** in the resumed fourth-round match. He reached the **quarterfinal**, not the semifinal. Reuters/local July 7: https://www.straitstimes.com/sport/tennis/zverev-finishes-off-lehecka-after-wobble-to-reach-quarter-finals
- **Novak Djokovic beat Felix Auger-Aliassime 7-6(10), 3-6, 6-3, 6-7(4), 7-6(4)** in **5 hours 15 minutes**, completed Tuesday just before curfew. Djokovic next plays Sinner. ESPN, published July 7 at 5:54 p.m. ET: https://www.espn.com/tennis/story/_/id/49300146/novak-djokovic-outlasts-felix-auger-aliassime-5-set-wimbledon-thriller-play-jannik-sinner-semifinals ; Canadian Press/TSN, also July 7 at 5:54 p.m. EDT: https://www.tsn.ca/tennis/atp/article/auger-aliassime-loses-five-set-heartbreaker-to-djokovic-at-wimbledon/

The early AFP wrap saying Djokovic was “in action” was not treated as an incomplete final result after the later same-day ESPN/TSN completion reports. A Straits page whose web text says **published July 8**, despite the search index's July 7 field, was excluded rather than used for same-day timing or injury detail.

**Struff, Auger-Aliassime and Lehecka are eliminated.** The actual six-player championship field is **Sinner, Djokovic, Zverev, Taylor Fritz, Flavio Cobolli and Arthur Fery**.

Wednesday's unplayed quarterfinals:

- **Cobolli vs Fery**, Centre Court, after Kostyuk–Paolini.
- **Fritz vs Zverev**, Court One, after Noskova–Mertens.

The same Reuters July 7 OOP above supplies these pairings/courts; **none is counted as won**. The winner of Fritz–Zverev will meet the winner of Cobolli–Fery. Sinner–Djokovic is the other actual semifinal.

## 846335 — women's Wimbledon champion: CHANGED, ACCEPTED

Old:
```json
{"Naomi Osaka":0.26,"Jessica Pegula":0.18,"Jasmine Paolini":0.12,"Karolina Muchova":0.12,"Coco Gauff":0.1}
```
Old listed sum **0.780**, residual **0.220**.

Exact MCP call:
```json
{"question_id":"846335","outcomes":{"Karolina Muchova":0.28,"Coco Gauff":0.27,"Marta Kostyuk":0.15,"Linda Noskova":0.12,"Jasmine Paolini":0.1}}
```
Exact accepted result:
```text
Prediction recorded for question 846335: {'Karolina Muchova': 0.28, 'Coco Gauff': 0.27, 'Marta Kostyuk': 0.15, 'Linda Noskova': 0.12, 'Jasmine Paolini': 0.1}
```
New listed sum **0.920**, residual **0.080** for **Elise Mertens**, the sixth actual surviving player. With the residual included, all six legal survivors receive total mass **1.0**; the five-name submission is not falsely normalized to one.

- Completed losers **Osaka and Pegula** were removed.
- Actual semifinalists **Muchova and Gauff** lead the revised field. ESPN's July 7 post-quarterfinal context listed DraftKings outrights **Muchova +200, Gauff +220, Kostyuk +400, Noskova +550**: https://africa.espn.com/tennis/story/_/id/49292584/wimbledon-quarterfinals-preview-mertens-noskova-paolini-kostyuk . These are calibration evidence, not copied unnormalized as certainties; the displayed chunk did not supply a complete Paolini/Mertens table.
- Muchova's current straight-set Osaka win and nine-match grass run support **0.28**. Gauff's 6-1 head-to-head lead over Muchova, highest remaining ranking and two-major pedigree support **0.27**, tempered by three-set routes in each of her last four matches.
- Kostyuk (**0.15**) and Noskova (**0.12**) added as genuine contenders rather than leaving them hidden in an oversized residual. Paolini (**0.10**) retains former-finalist leverage but faces in-form Kostyuk. Mertens (+grass wins over Rybakina/Bouzkova) is not called eliminated or zero; she occupies the **0.08 residual**.
- A stale IBTimes item still calling Osaka favorite was rejected for championship pricing because her loss is completed.

## 742225 — men's Wimbledon champion: CHANGED, ACCEPTED

Old:
```json
{"Jannik Sinner":0.55,"Novak Djokovic":0.13,"Alexander Zverev":0.11,"Taylor Fritz":0.1,"Flavio Cobolli":0.05}
```
Old listed sum **0.940**, residual **0.060**, then covering Auger-Aliassime, Struff, Fery and Lehecka. Three of those four are now eliminated.

Exact MCP call:
```json
{"question_id":"742225","outcomes":{"Jannik Sinner":0.57,"Novak Djokovic":0.14,"Alexander Zverev":0.11,"Taylor Fritz":0.1,"Flavio Cobolli":0.07}}
```
Exact accepted result:
```text
Prediction recorded for question 742225: {'Jannik Sinner': 0.57, 'Novak Djokovic': 0.14, 'Alexander Zverev': 0.11, 'Taylor Fritz': 0.1, 'Flavio Cobolli': 0.07}
```
New listed sum **0.990**, residual **0.010** for the only unlisted live player, **Arthur Fery**. Total probability including that genuine challenger is **1.0**, but Fery is not fabricated into a sixth submitted name or silently assigned a literal zero.

- Sinner (**0.57**) advances on the completed straight-set Struff win; Djokovic (**0.14**) advances modestly after the completed Auger-Aliassime win, tempered by five hours 15 minutes on court and Sinner next.
- Zverev (**0.11**) is now definitely a quarterfinalist, but still must clear Fritz. Fritz (**0.10**) has seven straight head-to-head wins over Zverev and led their 10-5 overall record entering Wednesday. Their July 7 pre-match market was effectively even: Fritz **-111**, Zverev **-109**, https://www.si.com/betting/taylor-fritz-vs-alexander-zverev-prediction-odds-for-wimbledon-quarterfinals
- Cobolli (**0.07**) remains ahead of Fery in outright strength but his QF is not treated as won. July 7 match-market context was **Cobolli 4/11, Fery 5/2**, https://www.independent.co.uk/sport/tennis/wimbledon/wimbledon-2026-cobolli-v-fery-betting-tips-b3010499.html . Fery's prior Australian Open win over Cobolli and current Cinderella run were considered; his exact residual still requires two further upsets after this one.
- Broader pre-Tuesday title context was Sinner **4/7**, Djokovic **6/1**, Zverev/Fritz **13/2**, Auger-Aliassime **18/1**, https://www.scotsman.com/sport/other-sport/today-at-wimbledon-2026-prize-money-tuesday-quarter-finals-order-of-play-tournament-schedule-odds-how-to-watch-on-tv-when-is-novak-djokovic-playing-8781752 . The actual wins and semifinal route, not just ranking or stale outrights, drove the revision.

## 562262 — England–India July T20I series winner: CHANGED, ACCEPTED

Old:
```json
{"England":0.65,"India":0.17}
```
Old listed sum **0.820**, residual **0.180** for a tied/no-series-winner outcome.

Exact MCP call:
```json
{"question_id":"562262","outcomes":{"England":0.92}}
```
Exact accepted result:
```text
Prediction recorded for question 562262: {'England': 0.92}
```
New listed sum **0.920**, residual **0.080**. This does **not** submit England 1.0 and does not claim the series has resolved.

- AFP confirms England's completed **125-run** third-T20 win at Trent Bridge: India 76 chasing England 201-7; Josh Tongue 4-28 and Jofra Archer 3-29. It explicitly says **2-0 with two matches to play** and Bristol Thursday for the **fourth of five**. July 7 local AFP: https://www.khaleejtimes.com/sports/cricket/india-blown-away-by-england-pace-attack-in-third-t20i
- Criteria require an **unassailable series lead**, or the series winner at conclusion. England has not secured that condition: India can still win both remaining matches and produce **2-2**, so England is not yet the series winner.
- Conversely, at 2-0 with only two games left, **India cannot finish with more wins than England**. The stale India **0.17** as the series-winning country was therefore removed, not converted into England 1.0. The **0.08 residual** principally covers India winning both and the series ending tied/no accepted country winner, rather than inventing an extra label.

## 985440 — first man to reach final: UNCHANGED, NO CALL

Carried exactly:
```json
{"Jannik Sinner":0.59,"Novak Djokovic":0.2,"Felix Auger-Aliassime":0.075,"Alexander Zverev":0.045,"Jan-Lennard Struff":0.012}
```
Listed sum **0.922**, residual **0.078**. Automatic carry-forward is not a claim that the old eliminated names remain eligible and is not a fresh validation of those entries.

The criterion remains **winner of the first men's singles semifinal completed**. Four July 7 searches targeted the actual Friday order/court/start mapping. None found an official order. The most specific current report explicitly states that the Sinner–Djokovic match is Friday July 10 on Centre Court but **“the exact time ... is still pending confirmation”**, with official order due the previous day: Sport, indexed July 7 (web timestamp 00:02 July 8 Barcelona, still July 7 UK), https://www.sport.es/es/noticias/tenis/wimbledon/juega-djokovic-sinner-wimbledon-2026-132228619

The actual semifinal pairings and generic Friday date are not sufficient to identify the first completed semifinal. No probability was inferred from world ranking, Centre Court prominence, top/bottom-half convention, or Tuesday's court order. Since the assignment expressly required actual official semifinal order/start timing before selecting five, **no q985440 call was made**. This remains the key unresolved report for tomorrow.

## 131869 — India's first fifty in Zimbabwe T20I series: UNCHANGED, NO CALL

Carried exactly:
```json
{"Abhishek Sharma":0.4,"Ishan Kishan":0.14,"Shreyas Iyer":0.1,"Vaibhav Sooryavanshi":0.1,"Prabhsimran Singh":0.05}
```
Listed sum **0.790**, residual **0.210** for other real squad batters and the unresolved possibility that no listed player records the first fifty.

Actual Zimbabwe-tour updates only:

- A senior BCCI source/PTI says **Samson was rested, not dropped**, remains in Asian Games plans, and was unlikely to play on this fringe-player tour. Prabhsimran, Abhishek and Sooryavanshi are named opening options. ABP/PTI July 7: https://news.abplive.com/sports/cricket/bcci-reveals-why-sanju-samson-missed-zimbabwe-tour-squad-1855025 ; Hindu/PTI full actual squad: https://www.thehindu.com/sport/cricket/samson-left-out-from-zimbabwe-t20s-maiden-call-ups-for-yash-ashok/article71190914.ece
- Local HT repeats the rested rationale and an *expected* Sooryavanshi–Prabhsimran pairing, but that is not a confirmed Zimbabwe playing XI: https://www.hindustantimes.com/cricket/sanju-samson-rested-not-dropped-for-zimbabwe-tour-as-t20i-selection-clarity-emerges-101783404939904.html
- This is consistent with yesterday's omission-based removal of Samson and addition of Prabhsimran. Samson was **not restored**. No XI role or future expectation was treated as a completed innings. No Zimbabwe T20I has been played, no half-century has occurred, and England-tour scores/XIs were not transplanted into this criterion. The rest explanation and speculative lineup were insufficiently material for another revision, so no same-value or marginal call was made.

## Shared search ledger and errors (9 calls)

1. `Wimbledon July 7 2026 Novak Djokovic Felix Auger-Aliassime quarterfinal result Sinner semifinal completed Tuesday full men's results`; from/to **2026-07-07/2026-07-07**, max10. **8 chunks**; same-day ESPN/TSN completed score used; web-dated July 8 Straits article excluded.
2. `Wimbledon 2026 Friday July 10 official order of play men's semifinals Centre Court start time first semifinal ...`; **2026-07-05/2026-07-07**, max10. **1 chunk**; Wednesday schedule only, no Friday first/second mapping.
3. `Wimbledon 2026 men's outright odds after Tuesday quarterfinals July 7 ...`; **2026-07-06/2026-07-07**, max10. **5 chunks**; Scotsman pre-Tuesday outrights, Independent Cobolli/Fery and SI Fritz/Zverev match markets used as labeled context.
4. `Wimbledon 2026 women's title odds after July 7 quarterfinals ...`; **2026-07-07/2026-07-07**, max10. **7 chunks**; ESPN current table and WTA form/H2H used; stale Osaka-favorite material rejected after completed result.
5. `site:wimbledon.com "Jannik Sinner" "Novak Djokovic" "order of play" "10 July" ...`; **2026-07-07/2026-07-07**, max10. **No articles found**; negative search result, not asserted as proof of absence by itself.
6. `"Sinner" "Djokovic" "first semi-final" Wimbledon 2026 Friday order play`; **2026-07-07/2026-07-07**, max10. **2 chunks**; no official first/second mapping, web-dated July 8 Straits material excluded.
7. `Wimbledon Friday 10 July 2026 men's semi finals schedule ... 1.30pm 4pm`; **2026-07-07/2026-07-07**, max10. **3 chunks**; Sport says exact time still pending official next-day publication, decisive for no q985440 call.
8. `Wimbledon 2026 order of play Friday men's semi-finals "Not Before" ...`; **2026-07-05/2026-07-07**, max10. **1 chunk**; only Tuesday QF OOP, no Friday mapping.
9. `India Zimbabwe tour July 2026 T20 squad Prabhsimran ... Samson rested not dropped`; **2026-07-07/2026-07-07**, max10. **3 chunks**; ABP/PTI and Hindu/PTI actual roster/rest rationale used; no tournament result claimed.

Free local discovery screened `/agent/workspace/articles/2026/07/07/articles.jsonl`; full text used for the Reuters Sinner/Gauff/Muchova/Zverev/Wednesday OOP reports, AFP cricket report and Zimbabwe-tour reports. Two broad local outputs exceeded display size and were persisted; targeted reruns/full persisted reading supplied the evidence above, with no missing source used as a result. One optional no-extension `transition_2026-07-07` read returned file-not-found and was irrelevant/not retried for evidence. **No search or submission tool errors occurred. All three first-call submission acceptances verified.**

Final status: **846335 accepted; 562262 accepted; 742225 accepted; 985440 unchanged pending official SF order; 131869 unchanged after actual Zimbabwe-tour check.** No further qid/day action.
