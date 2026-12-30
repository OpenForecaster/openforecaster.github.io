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
{"Jannik Sinner":0.38,"Taylor Fritz":0.16,"Alexander Zverev":0.15,"Flavio Cobolli":0.14,"Novak Djokovic":0.12}
```
Old sum **0.95**, residual **0.05** Fery.

### Official-order finding

The criterion is the winner of the first men's semifinal **completed**, so an official first/second mapping matters; ranking, seed, draw order or Centre Court prominence are not substitutes.

- July 8 Infobae reports Sinner–Djokovic first around 7:30 a.m. Peru and Zverev–Fery second not before 10:30 a.m.: https://www.infobae.com/peru/deportes/2026/07/08/semifinales-de-wimbledon-2026-programacion-horarios-y-canales-tv-para-ver-los-partidos-en-peru/
- However, same-day ABC explicitly says the tournament organization **will not officially confirm the times until noon Thursday**, and its anticipated first match is justified by Sinner/Djokovic having qualified first rather than by a released OOP: https://www.abc.es/deportes/tenis/sinner-djokovic-dia-hora-juega-semifinal-wimbledon-20260707235410-nt.html
- A targeted official-domain search returned no Wimbledon OOP article. This negative result alone is not proof, but together with ABC's explicit statement establishes that the checked evidence does **not** provide an official Friday first/second order. Gazzetta/Bleacher Report general match previews likewise do not supply an official OOP.

Therefore the revision retains **all four legal players**, uses a neutral **.50/.50 schedule allocation between the two semifinals**, and applies the no-vig FanDuel semifinal strengths above. It does not treat the unofficial anticipated order as resolved fact.

Calculation and allocation:

- Sinner-Djokovic block: .50; Sinner .50 × .791966 = **.396**, Djokovic .50 × .208034 = **.104**.
- Zverev-Fery block: .50; Zverev .50 × .846046 = **.423**, Fery .50 × .153954 = **.077**.
- Zverev can lead this first-finalist market despite Sinner leading the championship market: he has the easier semifinal, while Sinner must clear Djokovic. No semifinal completion or winner is asserted.

Exact MCP call:
```json
{"question_id":"985440","outcomes":{"Jannik Sinner":0.396,"Novak Djokovic":0.104,"Alexander Zverev":0.423,"Arthur Fery":0.077}}
```
Exact accepted result:
```text
Prediction recorded for question 985440: {'Jannik Sinner': 0.396, 'Novak Djokovic': 0.104, 'Alexander Zverev': 0.423, 'Arthur Fery': 0.077}
```
New sum **1.000** across all four names. Once the actual official order is released, the block not scheduled first can be removed and the appropriate two-name field normalized; that was not done prematurely today.

## 562262 — England–India July T20I series winner: UNCHANGED, NO CALL

Carried exactly:
```json
{"England":0.92}
```
Listed sum **0.92**, residual **0.08**.

- July 7 AFP match report, carried in the July 7 review, verifies England **201-7**, India **76 all out**, a completed **125-run** England win at Trent Bridge; Tongue 4-28, Archer 3-29. It explicitly called the series **2-0 with two to play** and Bristol Thursday the fourth of five: https://www.khaleejtimes.com/sports/cricket/india-blown-away-by-england-pace-attack-in-third-t20i
- July 8 HT current reports independently confirm the first match was rained out after India 189-7 at Chester-le-Street, India lost the second at Manchester, and third by 125 runs at Trent Bridge: https://www.hindustantimes.com/cricket/under-pressure-india-s-belligerent-batters-need-to-evolve-101783521222636.html and https://www.hindustantimes.com/cricket/anil-kumble-hits-out-at-indias-t20i-chopping-and-changing-after-abject-surrender-vs-england-needs-to-stop-101783512584134.html
- The literal criterion resolves to the **country** with an unassailable series lead, or the series winner at conclusion. England needs **three wins** for an unassailable lead; its current two are not enough. Thursday's match has not been played, and q562262 was not treated as resolved on its nominal July 9 resolution date.
- Conversely, with only two matches remaining, **India cannot finish with more wins than England**. The best India can achieve is 2-2. Thus the old India probability remains correctly absent, not because India is generically “winning,” but because it is mathematically eliminated as the series-winning country.
- The residual **.08** principally represents the conditional case India wins both remaining matches, producing a drawn 2-2 series with no valid series-winning-country response (including criterion-appropriate void treatment). It is not an India-win bid or a placeholder draw outcome. No material new result changed England .92, so no same-value call was made.

## 131869 — India's first fifty in the Zimbabwe T20I series: UNCHANGED, NO CALL

Carried exactly:
```json
{"Abhishek Sharma":0.40,"Ishan Kishan":0.14,"Shreyas Iyer":0.10,"Vaibhav Sooryavanshi":0.10,"Prabhsimran Singh":0.05}
```
Listed sum **0.79**, residual **0.21**.

- Official ICC July 6 confirms a **15-player Zimbabwe tour squad** and the series schedule **July 23, July 25, July 26, all Harare**: https://www.icc-cricket.com/news/india-hand-multiple-maiden-t20i-call-ups-for-zimbabwe-tour
- Actual squad: Shreyas Iyer (c), Tilak Varma, Vaibhav Sooryavanshi, Abhishek Sharma, Ishan Kishan, Shivam Dube, Suryansh Shedge, Rinku Singh, Harsh Dubey, Varun Chakaravarthy, Prince Yadav, Yash Thakur, Ashok Sharma, Mayank Yadav, Prabhsimran Singh. The first T20I is **July 23**, not a July 8/next-day match; no Zimbabwe-series innings has occurred.
- The Indian Express reports **Samson was rested, not dropped**, remains in Asian Games plans, and is not in this squad; Ishan Kishan is first-choice keeper for this tour. Hence Samson was not restored to the five candidate names: https://indianexpress.com/article/sports/cricket/sanju-samson-rested-not-dropped-india-squad-zimbabwe-series-10774537/
- Prabhsimran is a maiden call-up, not proven to open or play. Separate reports variously project Sooryavanshi–Abhishek or Sooryavanshi–Prabhsimran; these are expectations, not a confirmed Zimbabwe playing XI.
- July 8 HT material about Sanju's England-series omission and India/England innings applies to the **England tour**, not a completed Zimbabwe innings, and did not change the tour squad: https://www.hindustantimes.com/cricket/that-conversation-is-between-a-head-coach-and-a-player-gautam-gambhir-says-sanju-samson-has-been-given-clarity-101783509185671.html
- The .79 allocation remains a reasonable coverage of the expected top-five batting pool; **.21 residual remains for other real eligible batters such as Tilak Varma/Rinku Singh and an unlisted first-fifty scorer**. No new XI, innings, injury or tour result justified another purported precision update.

## Shared search ledger and errors (9 calls)

All used max_results 10 and end date **2026-07-08**.

1. `Wimbledon 2026 Friday July 10 official order of play men's semifinals Sinner Djokovic Zverev Fery Centre Court first second semifinal start time`; July 8–8. **5 chunks**; Infobae anticipated order vs ABC explicit official-release caveat.
2. `Wimbledon 2026 men's title odds semifinals Sinner Djokovic Zverev Fery July 8 2026 outright odds prices betting`; July 8–8. **5 chunks**; FanDuel semis, Fery 20/1, Kalshi 79/21, stale mixed outright table identified.
3. `Wimbledon 2026 women's title odds semifinals Gauff Muchova Kostyuk Noskova July 8 2026 outright odds betting`; July 8–8. **4 chunks**; FanDuel semis, Kostyuk 11/4, WTA pairings/OOP.
4. `India Zimbabwe T20I July 2026 first match schedule squad Abhishek Ishan Kishan Shreyas Iyer Vaibhav Sooryavanshi Prabhsimran Samson rested`; July 6–8. **9 chunks**; ICC roster/schedule and rested-not-dropped source.
5. `site:wimbledon.com July 10 2026 order of play Friday Sinner Djokovic Fery Zverev semifinal`; July 8–8. **No articles found**.
6. `Wimbledon 2026 men's outright title odds after semifinals set Sinner Zverev Djokovic Fery July 8 20/1 betting odds champion`; July 8–8. **6 chunks**; corroborated current match prices, results and Fery outright; no falsely clean full outright table inferred.
7. `Wimbledon 2026 women's outright winner odds July 8 Muchova Gauff Kostyuk Noskova 11/4 title market semifinal`; July 8–8. **6 chunks**; current prices and WTA/Reuters/AFP form/pairings.
8. `Wimbledon Friday men's semifinals Sinner Djokovic 1:30 pm Zverev Fery not before 4:30 July 10 2026 official order play`; July 8–8. **2 chunks**; no official OOP located; ABC caveat recurred.
9. `Wimbledon winner odds semifinal 2026 July 8 Sinner Djokovic Zverev Fery Gauff Muchova Kostyuk Noskova championship latest betting market outright prices`; July 8–8. **5 chunks**; rechecked prices/pairings and detected no additional clean full-field outright market.

Free local discovery used `/agent/workspace/articles/2026/07/08/articles.jsonl`, including lines 275, 288, 298, 588, 641, 1044, 1091, 1165 and date-safe HT cricket lines. Local July 9 articles (including subsequent Fery/Zverev match writeups) were excluded and no undated future result was used. **No search errors, no submission errors, no retries. All three first-call submission acceptances verified.**

Final status: **742225 accepted; 846335 accepted; 985440 accepted; 562262 unchanged; 131869 unchanged.** Remaining unknowns: the official Friday men's SF order, all four actual semifinal winners, both champions, the two unplayed England–India T20Is, and the future Zimbabwe playing XI/first fifty. No further qid/day action.
