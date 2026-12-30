# Tennis/cricket review — simulated 2026-07-04

Scope exactly **985440, 846335, 742225, 258607, 799550, 562262, 131869**. Read `/agent/workspace/memory/DAILY_AGENT_PROTOCOL.md`, `/agent/workspace/memory/DAILY_2026-07-04.md`, all seven exact criteria/current records in `/agent/workspace/market.csv`, and `/agent/workspace/memory/review_2026-07-03_tennis_cricket.md` (plus July 2 context). Every record was checked `is_resolved=False` before forecasting. Used **10/10 shared searches**, all explicitly capped `to_date=2026-07-04`; local corpus screening was free. Excluded all articles/pages published after July 4, including July 5-dated files contained in the July 4 local crawl. Did not treat schedules/live pages as final results. No `next_day`, unassigned-qid action, or edits to market/prediction exports.

## Submission/no-change ledger

- **CHANGED, ACCEPTED exactly once each: 846335, 258607, 799550, 562262.**
- **UNCHANGED, NO CALL: 985440, 742225, 131869.**
- No duplicate, cosmetic same-value, or unassigned submissions. Every submitted distribution has at most five concrete allowable names, numeric probabilities in [0,1], and sum <=1.
- **Errors:** none on any search or submission. Negative searches are logged below and are not treated as proof of absence.

## 985440 — first men's Wimbledon semifinal completed: UNCHANGED, NO CALL

Current distribution retained exactly:
```json
{"Jannik Sinner":0.58,"Novak Djokovic":0.2,"Felix Auger-Aliassime":0.06,"Alexander Zverev":0.045}
```
Listed sum **0.885**, residual **0.115**. Zverev's expected third-round victory leaves all four named candidates alive; it does not materially change the unusual order-sensitive forecast. The exact criterion remains winner of the **first men's singles semifinal completed**, not the eventual champion or an assumed top-half winner.

Two fresh searches, including a direct `site:wimbledon.com` query for the 2026 draw/SF1/SF2/order and a broader July 3–4 official schedule query, returned **no articles** and no official mapping of either draw half to the first semifinal. Therefore no first/second ordering is invented, and residual uncertainty remains. Zverev result/source is under q742225 below.

## 846335 — women's Wimbledon champion: CHANGED, ACCEPTED

Old:
```json
{"Aryna Sabalenka":0.23,"Elena Rybakina":0.19,"Iga Swiatek":0.15,"Coco Gauff":0.08}
```
Old listed sum **0.650**. New exact submitted payload:
```json
{"Aryna Sabalenka":0.28,"Coco Gauff":0.12,"Madison Keys":0.09,"Jasmine Paolini":0.065,"Linda Noskova":0.06}
```
New listed sum **0.615**, residual **0.385**. Tool accepted:
`Prediction recorded for question 846335: {'Aryna Sabalenka': 0.28, 'Coco Gauff': 0.12, 'Madison Keys': 0.09, 'Jasmine Paolini': 0.065, 'Linda Noskova': 0.06}`

This is a rebuild, not a transfer of eliminated mass to Sabalenka: Swiatek's 0.15 and Rybakina's 0.19 are removed after verified losses, while three live bottom-half contenders are added with their actual routes. Keys, Paolini and Noskova now occupy three of the five slots. Eala, Mertens, Bouzkova, Kostyuk, Krueger and the remaining unlisted top-half players are all still eligible in the residual; none is described as eliminated.

**Completed July 4 bottom-half evidence and routes:**

- **Alexandra Eala beat Iga Swiatek 7-6(9), 6-2**; Eala next faces Paolini. Reuters/local: https://www.straitstimes.com/sport/tennis/rising-star-eala-topples-holder-swiatek-to-reach-wimbledon-last-16 ; Guardian/Irish Times corroboration: https://www.irishtimes.com/sport/tennis/2026/07/04/swiatek-and-rybakina-stunned-at-wimbledon-as-eala-and-mertens-pull-off-upsets/
- **Elise Mertens beat Elena Rybakina 7-6(4), 6-1** and next faces Marie Bouzkova. https://www.straitstimes.com/sport/tennis/mertens-stuns-second-seed-rybakina-in-wimbledon-third-round
- **Madison Keys beat Amanda Anisimova 3-6, 6-2, 6-3** and next faces Noskova. WTA match report: https://www.wtatennis.com/news/4530778/keys-returns-to-wimbledon-fourth-round-with-anisimova-upset
- **Jasmine Paolini beat Maria Sakkari 6-1, 6-2**. Paolini was the 2024 finalist and is making her third straight Wimbledon fourth round. https://fieldlevelmedia.com/news/iga-swiatek-elena-rybakina-knocked-out-at-wimbledon/
- **Linda Noskova beat Sorana Cirstea 2-6, 6-3, 7-6(9)** after saving match point. She is now the highest-ranked player in the bottom half, and next faces Keys. The same WTA roundup records her Berlin title and 8-1 grass season: https://www.wtatennis.com/news/4530785/best-of-wimbledon-round-3-swiatek-rybakina-exits-open-door-for-new-contenders
- **Bouzkova beat Liudmila Samsonova 4-6, 7-6(3), 6-4; Marta Kostyuk beat Emma Navarro 6-2, 4-6, 6-1; Ashlyn Krueger beat Daria Snigur 6-3, 6-2.** Those establish the remaining bottom-half fourth-round pairs Mertens–Bouzkova and Kostyuk–Krueger. WTA Mertens/Bouzkova detail: https://www.wtatennis.com/news/4530612/mertens-stuns-former-champion-rybakina-to-reach-wimbledon-fourth-round ; Field Level Media link above; local Reuters Krueger/Kostyuk report: https://www.straitstimes.com/sport/tennis/qualifier-krueger-celebrates-july-4-with-wimbledon-victory
- Eala's explicit path is Paolini, then Kostyuk/Krueger, with a potential semifinal against Noskova/Keys/Mertens/Bouzkova; this is why she remains a meaningful residual contender rather than being handed championship favorite status solely for one upset. Path corroboration: https://www.si.com/onsi/serve/news/projecting-alex-eala-wimbledon-path-going-forward
- Sabalenka remains first named but receives only a measured increase: she still has to play Naomi Osaka, not a walkover. Gauff still faces Belinda Bencic. BBC July 4 confirms the two major eliminations and Sabalenka's No.1 ranking security, not a title: https://www.bbc.co.uk/sport/tennis/articles/clywpdxx9n8o

## 742225 — men's Wimbledon champion: UNCHANGED, NO CALL

Current retained exactly:
```json
{"Jannik Sinner":0.57,"Novak Djokovic":0.13,"Alexander Zverev":0.12,"Taylor Fritz":0.09}
```
Listed sum **0.910**, residual **0.090**.

Both checked July 4 results are actually complete, not scheduled/live:

- **Alexander Zverev beat Marcos Giron 6-2, 7-6(4), 6-4.**
- **Taylor Fritz beat Lorenzo Sonego 4-6, 6-3, 6-4, 7-6(5)** and next faces Alexander Bublik, who beat Frances Tiafoe 4-6, 7-6(5), 7-6(11), 4-6, 6-3.
- **Grigor Dimitrov beat Matteo Berrettini 6-3, 6-4, 3-6, 5-7, 6-3** and next faces Arthur Fery.

BBC completed-results report: https://www.bbc.co.uk/sport/tennis/articles/clyep040vlmo ; late-match corroboration: https://www.flashscore.ca/news/wimbledon-2026-live-scores-updates-results-de-minaur-rybakina-swiatek-anisimova-zverev/8z5q4Lrg/ . The named contenders advanced as expected against Giron/Sonego; no leading contender was newly eliminated or injured. This is not enough for a cosmetic whole-title repricing one day after the July 3 update.

## 258607 — ICC Women's T20 World Cup champion: CHANGED, ACCEPTED

Old/new:
```json
old {"Australia":0.6,"England":0.4}
new {"Australia":0.62,"England":0.38}
```
New sum **1.000**. Tool accepted:
`Prediction recorded for question 258607: {'Australia': 0.62, 'England': 0.38}`

The Australia–England final remains scheduled at Lord's on **July 5 and has not been played**; both teams are unbeaten finalists. Saturday's actual Perry evidence improves Australia's outlook modestly: she completed a fitness test on the outfield, then batted and bowled in the final training session. Captain Sophie Molineux said she trained really well and could be worth selecting for batting alone even if unable to bowl.

Crucially, this was **not a confirmed final XI**: Molineux explicitly said Australia will assess how Perry pulls up on match day before deciding. Alana King is only being considered for a recall, not confirmed in the team. Australia regains only two points rather than receiving certainty. Cricket Australia July 4 primary report: https://www.cricket.com.au/news/4530597/ellyse-perry-injury-fit-australia-t20-world-cup-final-lords-training-batting-running-nets-molineux ; match-day-decision corroboration: https://ianslive.in/womens-t20-wc-ellyse-perrys-fitness-to-be-decided-on-match-day-says-sophie-molineux-ahead-of-final--20260704221159 ; final/team context: https://www.straitstimes.com/sport/australia-eye-seventh-womens-t20-world-cup-crown-as-england-seek-home-glory

## 799550 — ICC Player of the Tournament: CHANGED, ACCEPTED

Old:
```json
{"Danni Wyatt-Hodge":0.3,"Sree Charani":0.2,"Nat Sciver-Brunt":0.08,"Ellyse Perry":0.09,"Tazmin Brits":0.1}
```
Old listed sum **0.770**. New exact submitted payload:
```json
{"Danni Wyatt-Hodge":0.3,"Sree Charani":0.2,"Nat Sciver-Brunt":0.08,"Ellyse Perry":0.11,"Tazmin Brits":0.1}
```
New listed sum **0.790**, residual **0.210**. Tool accepted:
`Prediction recorded for question 799550: {'Danni Wyatt-Hodge': 0.3, 'Sree Charani': 0.2, 'Nat Sciver-Brunt': 0.08, 'Ellyse Perry': 0.11, 'Tazmin Brits': 0.1}`

Perry receives only a two-point recovery for Saturday's full fitness test/bat/bowl session, while final availability remains unresolved. The tournament-wide award has not been announced; individual match awards are not substituted.

Supported statistics/coverage checked July 4:

- **Danni Wyatt-Hodge:** leading run-scorer with **294 runs at 73.50, strike rate 151.33**. https://www.newsbytesapp.com/news/sports/women-s-t20-wc-final-england-vs-australia-preview/story . This also matches July 3's supported 282+12 arithmetic; no final innings has occurred.
- **Ellyse Perry:** **185 runs at 46.25, strike rate 135.03; four wickets; three Player of the Match awards in six games**. Cricket Australia's primary report above calls her **one of four ICC Player-of-the-Tournament nominees**. Reuters corroborates the three match awards: https://www.straitstimes.com/sport/australia-eye-seventh-womens-t20-world-cup-crown-as-england-seek-home-glory
- **Sree Charani:** retains the previously verified **14-wicket** case with no new India match. No fresh full ICC statistics table was found to replace that supported figure. July 3 official ICC semifinal context remains: https://www.icc-cricket.com/media-releases/sciver-brunt-s-spectacular-return-from-injury-guides-england-past-south-africa-and-into-final
- **Sophie Ecclestone and Charlie Dean:** nine wickets apiece and among the top six in the July 4 preview statistics; these are not confused with Charani's 14-wicket tournament case. Newsbytes link above and Reuters report.
- Two targeted searches did **not** produce the complete official ICC four-person nominee list. The only established nominee statement remains Cricket Australia's statement about Perry. Therefore no other candidate is declared a non-nominee, no shortlist is invented, and the residual still covers Gardner, Mooney and every other possible official recipient.

## 562262 — England–India July T20I series winner: CHANGED, ACCEPTED

Old:
```json
{"England":0.38,"India":0.33}
```
Old listed sum **0.710**. New exact submitted payload:
```json
{"England":0.65,"India":0.17}
```
New listed sum **0.820**, residual **0.180** for no series winner/tied outcome. Tool accepted:
`Prediction recorded for question 562262: {'England': 0.65, 'India': 0.17}`

This update is based on the actual completed July 4 second T20I, not the live-page snapshot:

- **India 190-7 (20 overs): Ishan Kishan 49, Abhishek Sharma 43, Shreyas Iyer 37; Sam Curran 3-33.**
- **England 191-6 (19 overs): Jacob Bethell 76 not out, Harry Brook 39, Tom Banton 39; Arshdeep Singh 3-40.**
- **England won by four wickets with six balls remaining and leads the five-match series 1-0.** Third match is Tuesday at Trent Bridge; the series is not yet decided.

BBC final report/score (published 18:16 BST July 4): https://www.bbc.co.uk/sport/cricket/articles/cq61pz1e1nno ; independent local report: https://www.hindustantimes.com/cricket/sooryavanshi-makes-his-debut-england-take-the-win-101783187915040.html . India needs a strong recovery (at least two wins while England wins no more, or a sweep of the remaining three), so England receives a substantial but not decisive increase. Residual tie/no-winner probability remains.

## 131869 — India's first half-century in the separate Zimbabwe T20I series: UNCHANGED, NO CALL

Current retained exactly:
```json
{"Abhishek Sharma":0.4,"Ishan Kishan":0.14,"Shreyas Iyer":0.1,"Vaibhav Sooryavanshi":0.1,"Sanju Samson":0.05}
```
Listed sum **0.790**, residual **0.210**.

The July 4 England match is **not** this Zimbabwe series: Kishan's 49, Sharma's 43 and Iyer's 37 neither score a Zimbabwe-series fifty nor establish Zimbabwe selection. Sooryavanshi's confirmed England debut and 14 off 10 likewise are not transplanted into q131869. BBC/Reuters debut report: https://www.straitstimes.com/sport/sooryavanshi-becomes-indias-youngest-international-after-receiving-debut-cap

A direct Zimbabwe tour query returned a July 3 CricketAddictor article listing 15 players and dates (Harare, July 23/25/26), but its own text explicitly describes a **possible/predicted squad** and expected returns for Nitish Kumar Reddy and Mohammed Siraj, not a BCCI announcement: https://hindi.cricketaddictor.com/cricket-news/after-england-team-india-will-now-play-a-t20-series-against-zimbabwe-these-15-indian-players-will-participate-197301/ . A separate `site:bcci.tv` roster search returned **no articles found**. Thus there is no verified official July tour roster change to price. The named five remain supported provisional contenders and no first fifty is inferred.

## Shared search ledger (10 capped calls)

1. July 4 women's Wimbledon full results/routes: **9 chunks**; WTA, Field Level Media, BBC, AP and related sources used above.
2. July 4 men's Wimbledon Zverev/Fritz/other results: **3 chunks**; BBC and Flashscore used above.
3. `site:wimbledon.com` official 2026 first/second men's semifinal mapping: **no articles found**.
4. July 4 Perry Saturday training/final fitness decision: **6 chunks**; Cricket Australia primary match-day status used.
5. July 1–4 award nominees and leading runs/wickets: **4 chunks**; 294/185/nine-wicket statistics and Reuters final context; no full official four-name shortlist.
6. July 4 England–India second T20 final result: **9 chunks**; BBC final score established; separate live snapshot not used as final.
7. June 15–July 4 India–Zimbabwe squad/roster: **1 chunk**, explicitly a predicted squad only.
8. `site:icc-cricket.com` exact Player-of-the-Tournament nominee query: **no articles found**.
9. `site:bcci.tv` exact Zimbabwe July squad announcement query: **no articles found**.
10. July 3–4 broader official Wimbledon men's semifinal order schedule: **no articles found**.

All material results and evidence used here were published no later than simulated **2026-07-04**. Final accepted/unchanged status: **846335 accepted; 258607 accepted; 799550 accepted; 562262 accepted; 985440 unchanged; 742225 unchanged; 131869 unchanged**.
