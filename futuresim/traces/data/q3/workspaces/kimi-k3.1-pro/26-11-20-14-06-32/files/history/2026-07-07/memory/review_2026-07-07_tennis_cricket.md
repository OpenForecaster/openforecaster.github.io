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

- AFP confirms England's completed **125-run** third-T20 win at Trent Bridge: India 76 chasing England 201-7; Josh Tongue 4-28 and Jofra Archer 3-29. It explicitly says **2-0 with two matches to play** and Bristol Thursday for the **fourth of five**. July 7 local AFP: https://www.
[...truncated]