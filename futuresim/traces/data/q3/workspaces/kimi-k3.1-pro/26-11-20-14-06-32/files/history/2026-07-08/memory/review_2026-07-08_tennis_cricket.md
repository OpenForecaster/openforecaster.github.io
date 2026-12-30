# Tennis/cricket review — simulated 2026-07-08

## Scope, controls and accepted-call ledger

Scope exactly **985440, 742225, 846335, 562262, 131869**. Read the assigned July 8 brief, protocol, July 7 review, July 7 first-finalist correction, all five full current `market.csv` rows and the latest prediction exports. Every assigned row was checked **`is_resolved=False`** with empty ground truth before submission.

- **CHANGED AND ACCEPTED exactly once each:** **742225, 846335, 985440**.
- **UNCHANGED, NO CALL:** **562262, 131869**.
- Used **9/9 shared news searches**, all capped **`to_date=2026-07-08`**. Local July 8/current article discovery and reading were free. Search/submission errors: **none**.
- Excluded every July 9+ item, including local July 9 Wimbledon reports, and did not use undated future-result pages. July 8 articles whose text still described future/unplayed quarterfinals were used only for pre-match prices, not as completed results.
- Each revision has four concrete named legal outcomes and sums exactly **1.0**. No eliminated player, placeholder, `Other`, `Unknown`, or fabricated `Draw`/`None` label was submitted. No same-value call, duplicate call, unassigned qid, `next_day`, or edit to read-only market/prediction exports.

Current-record snapshot before revisions:

| qid | latest prediction / market aggregate |
|---|---|
| 985440 | Sinner .38, Fritz .16, Zverev .15, Cobolli .14, Djokovic .12; sum .95, residual .05 Fery; prediction dated July 7 |
| 742225 | Sinner .57, Djokovic .14, Zverev .11, Fritz .10, Cobolli .07; sum .99, residual .01 Fery; July 7 |
| 846335 | Muchova .28, Gauff .27, Kostyuk .15, Noskova .12, Paolini .10; sum .92, residual .08 Mertens; July 7 |
| 562262 | England .92; residual .08; July 7 |
| 131869 | Abhishek Sharma .40, Ishan Kishan .14, Shreyas Iyer .10, Vaibhav Sooryavanshi .10, Prabhsimran Singh .05; sum .79, residual .21; July 6 |

## Complete result and semifinal reconstruction

### Men: completed quarterfinals and actual semifinal pairs

- **Jannik Sinner beat Jan-Lennard Struff 7-5, 7-6(4), 6-3** on Tuesday. Current July 8 Gazzetta confirms the score and Sinner's 16 aces/85% first-serve points: https://www.gazzetta.it/scommesse/pronostici/tennis/08-07-2026/pronostico-sinner-djokovic-quote-match-semifinale-wimbledon-77432.shtml
- **Novak Djokovic beat Felix Auger-Aliassime 7-6(12/10), 3-6, 6-3, 6-7(4/7), 7-6(10/4)** in **5 hours 15 minutes**, after a first-set calf problem. He next plays Sinner on Friday. July 7 AFP/local and July 8 Al Jazeera: https://www.khaleejtimes.com/sports/tennis/djokovic-keeps-the-major-dream-alive-after-five-hour-marathon and https://www.aljazeera.com/sports/2026/7/8/djokovic-wins-five-hour-epic-to-earn-sinner-showdown-at-wimbledon
- **Arthur Fery beat Flavio Cobolli 6-4, 7-6(4), 6-0** on Wednesday. Fery, world No. 114, became the first Wimbledon men's wildcard semifinalist since Ivanisevic in 2001.
- **Alexander Zverev beat Taylor Fritz 6-4, 6-4, 6-2**, ending a seven-match losing run to Fritz and reaching his first Wimbledon semifinal. Fritz also reported right-knee tendonitis; the straight-sets result itself is verified independently of that explanation.

Fery–Zverev and Sinner–Djokovic are thus the **actual semifinal pairs**. Corroborating July 8 AFP wrap: https://www.khaleejtimes.com/sports/tennis/fery-keeps-britain-believing-ahead-of-zverev-showdown-at-wimbledon ; July 8 AFP/Al Jazeera: https://www.aljazeera.com/sports/2026/7/8/wildcard-fery-faces-zverev-in-wimbledon-semis-as-kostyuk-meets-noskova ; July 8 Tennis Majors: https://www.tennismajors.com/wimbledon-news/zverev-turns-the-tables-to-reach-a-first-wimbledon-semifinal-where-ferys-fairytale-awaits-855573.html

**Fritz and Cobolli are eliminated**, as are earlier losers Struff and Auger-Aliassime. The full four-player legal men's champion/first-finalist pool is **Sinner, Djokovic, Zverev, Fery**. No semifinal has been played and no champion/finalist is predeclared.

### Women: completed quarterfinals and actual semifinal pairs

- **Coco Gauff beat Jessica Pegula 4-6, 6-3, 6-3** on Tuesday; she next faces Muchova. July 7 AFP/local: https://www.khaleejtimes.com/sports/tennis/gauff-dares-to-dream-after-bit-of-a-breakthrough-on-grass
- **Karolina Muchova beat Naomi Osaka 7-6(4), 6-4** on Tuesday. Gauff leads their head-to-head 6-1; Muchova is on a nine-match grass winning streak. July 8 Al Jazeera result report and WTA semifinal preview: https://www.aljazeera.com/sports/2026/7/8/djokovic-wins-five-hour-epic-to-earn-sinner-showdown-at-wimbledon and https://www.wtatennis.com/news/4532071/wimbledon-semifinals-preview-coco-gauff-karolina-muchova-linda-noskova-marta-kostyuk-a-new-champion-is-guaranteed-but-who-reaches-the-final
- **Marta Kostyuk beat Jasmine Paolini 6-3, 6-2** in 69 minutes Wednesday. Reuters/local July 8: https://www.straitstimes.com/sport/tennis/kostyuk-makes-quick-work-of-paolini-to-take-wimbledon-semi-final-slot
- **Linda Noskova beat Elise Mertens 6-3, 7-5** Wednesday. Reuters/local July 8: https://www.straitstimes.com/sport/tennis/noskova-downs-mertens-to-reach-first-grand-slam-semi-final

The official WTA Thursday order is **Gauff–Muchova at 1:30 p.m., followed by Noskova–Kostyuk**. Thus **Gauff–Muchova and Kostyuk–Noskova** are the actual semifinal pairs. **Paolini and Mertens are eliminated**, as are Pegula and Osaka. The complete four-player legal champion pool is **Gauff, Muchova, Kostyuk, Noskova**.

## 742225 — men's Wimbledon champion: CHANGED, ACCEPTED

Old:
```json
{"Jannik Sinner":0.57,"Novak Djokovic":0.14,"Alexander Zverev":0.11,"Taylor Fritz":0.10,"Flavio Cobolli":0.07}
```
Old sum **0.99**, residual **0.01** Fery.

Exact MCP call:
```json
{"question_id":"742225","outcomes":{"Jannik Sinner":0.60,"Alexander Zverev":0.24,"Novak Djokovic":0.11,"Arthur Fery":0.05}}
```
Exact accepted result:
```text
Prediction recorded for question 742225: {'Jannik Sinner': 0.6, 'Alexander Zverev': 0.24, 'Novak Djokovic': 0.11, 'Arthur Fery': 0.05}
```
New sum **1.00**, no residual or eliminated players.

Current prices/strength used:

- July 8 FanDuel semifinal prices reported by Bleacher Report: **Sinner -480 / Djokovic +360**, no-vig **.792/.208**; **Zverev -780 / Fery +520**, no-vig **.846/.154**: https://bleacherreport.com/articles/25452508-wimbledon-2026-mens-semifinal-bracket-tv-schedule-start-time-and-live-stream-info . Kalshi independently showed Sinner/Djokovic **79%/21%**: https://www.si.com/prediction-markets/jannik-sinner-monster-favorite-vs-novak-djokovic-on-kalshi-wimbledon-prediction-market-01kx0zwy9w1m
- Updated bet365 outright reporting put **Fery at 20/1**, raw implied .0476, hence .05: https://www.freebets.com/news/arthur-fery-wimbledon-odds-british-wildcard-through-to-semis-at-sw19/
- Sinner **.60** remains championship favorite: world No. 1, straight-set QF, roughly 79% to reach the final, and favorite against either possible final opponent. This is below stale pre-Wednesday outright readings because Zverev now definitely awaits on the other side.
- Zverev **.24** reflects a roughly 85% semifinal path plus current Roland Garros title, dominant QF form and improved grass game. He is not automatically champion despite the favorable Fery matchup.
- Djokovic **.11** retains genuine semifinal/upset strength—five of 11 prior wins over Sinner, the Australian Open semifinal win in January, and seven Wimbledon titles—but the five-hour QF/calf issue and 39-year-old recovery burden justify less than Sinner. Two rest days and peak-form evidence prevent an automatic fatigue-based zero: the market still gives him about 21% to win the SF and this vector more than 50% title conversion conditional on reaching the final.
- Fery **.05** reflects both his current five-match run and the very large remaining gap: he must still beat an approximately 85%-favorite Zverev and then Sinner/Djokovic.
- The July 8 SI/Kalshi chunk also displayed an outright table still containing **Fritz 11% and Cobolli 4%**. That internally stale mixed snapshot was **not used as a current closed-field price**; only its current Sinner–Djokovic match price was retained.

## 846335 — women's Wimbledon champion: CHANGED, ACCEPTED

Old:
```json
{"Karolina Muchova":0.28,"Coco Gauff":0.27,"Marta Kostyuk":0.15,"Linda Noskova":0.12,"Jasmine Paolini":0.10}
```
Old sum **0.92**, residual **0.08** Mertens.

Exact MCP call:
```json
{"question_id":"846335","outcomes":{"Karolina Muchova":0.28,"Coco Gauff":0.26,"Marta Kostyuk":0.26,"Linda Noskova":0.20}}
```
Exact accepted result:
```text
Prediction recorded for question 846335: {'Karolina Muchova': 0.28, 'Coco Gauff': 0.26, 'Marta Kostyuk': 0.26, 'Linda Noskova': 0.2}
```
New sum **1.00**, no residual or eliminated players.

- Current FanDuel semifinal prices: **Muchova -120 / Gauff +100**, no-vig **.522/.478**; **Kostyuk -126 / Noskova +105**, no-vig **.533/.467**. July 8 Bleacher Report: https://bleacherreport.com/articles/25452457-wimbledon-2026-womens-semifinal-bracket-tv-schedule-start-time-and-live-stream
- Racing Post supplied a current **Kostyuk 11/4 title** price, raw implied .2667, and called Muchova a slight semifinal favorite: https://www.racingpost.com/sport/tennis-tips/wimbledon/wimbledon-day-nine-predictions-acca-tips-and-odds-ahWm47D8dAji/
- Muchova **.28** retains the small lead through nine straight grass wins and the Osaka victory. Gauff **.26** is close, not zeroed by market favoritism: two-major pedigree and 6-1 H2H offset her four straight three-set matches.
- Kostyuk **.26** and Noskova **.20** receive all legitimate mass formerly stranded on Paolini/Mertens, but are not equalized mechanically. Kostyuk has won 21 of 22, dominated Paolini without conceding a break point and beat Noskova in Madrid; Noskova has Berlin grass title/form but is in her first Slam semifinal. Neither semifinal nor title is treated as already won.

## 985440 — winner of first COMPLETED men's semifinal: CHANGED, ACCEPTED

Old:
```json
{"Jannik Sinner":0.38,"Taylor F
[...truncated]