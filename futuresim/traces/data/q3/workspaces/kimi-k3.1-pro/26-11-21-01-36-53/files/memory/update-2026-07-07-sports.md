# Sports update — evidence cutoff 2026-07-07

## Scope, status and result

- Reviewed the same 29 scoped qids only, using a **2026-07-07 evidence cutoff**, not the host's November date; q263626 and q754639 were not forecast or touched.
- Rechecked current `market.csv`: all 29 remain `is_resolved=False`, blank `ground_truth`, blank `options` (free-form named answers). Merged all prediction JSON files latest-per-qid, through `2026-07-06.json`, rather than relying on stale `market.csv.my_prediction`; read the completed July 6 sports ledger.
- **11 material revisions accepted: 457239, 935518, 439898, 201629, 241292, 581542, 562262, 985440, 742225, 846335, 897546. Eighteen distributions retained. Zero failed submissions.** Every submission was one active qid/distribution per call, with 1–5 real named outcomes, finite nonnegative values and sum `<=1`. All residuals are positive except the two now-exhaustive knockout-team fields explicitly noted below.
- Used **10/10** targeted `search_news` calls, all `max_results=10`, all capped `to_date=2026-07-07`; the tenth returned no matching articles. No Git, `next_day` or native web tool was used. No input records, prediction files, parent scope or other scope were edited.
- Used `news-priority-2026-07-07.json` as triage, not proof. Archive metadata alone was insufficient: visible July 8+ publication times were excluded as detailed below.

## July 7 archive audit

Read `/agent/workspace/articles/2026/07/07/articles.jsonl` null-safely using `python -I`; date-capped every reviewed item before analysis.

| Check | Count |
|---|---:|
| Total rows | 3,770 |
| Eligible through July 7 by metadata | 3,523 |
| Future metadata excluded | 247 |
| Null publication dates | 0 |
| Invalid rows | 0 |

Eligible date counts: July 1 = 5; July 2 = 9; July 3 = 6; July 4 = 6; July 5 = 9; July 6 = 469; July 7 = 3,019. Visible publication times were separately checked; several metadata-July-7 stories visible July 8 were not used.

## Completed evidence and event boundaries

### Wimbledon: separate completed R16 resumption and quarterfinals

- The AFP/Reuters roundup validly published July 7 separates three states: **Zverev resumed and completed an R16 match**, defeating Lehecka 6–4, 7–5, 3–6, 7–6(6), and next faces Fritz; **Sinner won a quarterfinal**, beating Struff 7–5, 7–6(4), 6–3; **Gauff and Muchova won women's quarterfinals**, respectively 4–6, 6–3, 6–3 over Pegula and 7–6(4), 6–4 over Osaka.
  - https://www.khaleejtimes.com/sports/tennis/gauff-and-zverev-break-new-ground-at-wimbledon-osaka-bows-out
  - Reuters, Sinner, July 7: https://www.straitstimes.com/sport/tennis/sinner-extinguishes-struffs-wimbledon-dream-to-reach-semi-finals
  - Reuters, Gauff, July 7: https://www.straitstimes.com/sport/tennis/gauff-beats-pegula-to-reach-wimbledon-semis-for-first-time
  - WTA, Muchova, July 7: https://www.wtatennis.com/news/4532083/muchova-outlasts-osaka-to-complete-grand-slam-semifinal-set-at-wimbledon
- Djokovic subsequently **completed** his quarterfinal against Auger-Aliassime in five hours 15 minutes, winning 7–6(12–10), 3–6, 6–3, 6–7(4), 7–6(10–4). The completed report at 18:54 July 7 in Globo and the 23:54 CEST Marca report confirm Sinner–Djokovic as the semifinal pairing. Bleacher Report's July 7 results report independently confirms it. FAA and Struff are eliminated; Sinner/Djokovic are not yet finalists.
  - Globo, visibly July 7, 18:54: https://ge.globo.com/tenis/noticia/2026/07/07/djokovic-supera-no-4-do-mundo-e-marca-duelo-com-sinner-na-semifinal-de-wimbledon.ghtml
  - Marca, visibly updated July 7, 23:54 CEST: https://www.marca.com/tenis/wimbledon/2026/07/07/djokovic-gana-semifinal-sinner-cinco-sets-super-tie-break-cinco-horas-15-minutos.html
  - July 7 results report: https://bleacherreport.com/articles/25452035-wimbledon-2026-results-day-9-bracket-winners-losers-highlights-and-day-10-schedule
- **q985440 was not conflated with q742225.** Reaching/establishing a semifinal pairing is not winning the first semifinal actually completed. A targeted search for a published Friday semifinal order returned no articles. The forecast removes impossible FAA and reprices remaining conditional routes without declaring a first-finalist or inventing an order. Wednesday's Zverev–Fritz and Cobolli–Fery quarterfinals remain future fixtures, not results.
- Only Tuesday's two women's QFs were complete. The Noskova–Mertens and Kostyuk–Paolini fixtures were still forthcoming; neither winner nor second semifinal was invented. Osaka and Pegula are out of q846335. WTA records a 6–1 Gauff lead in her overall Muchova head-to-head but Muchova won their earlier-season Stuttgart meeting, supporting two genuine semifinal possibilities rather than a title handoff.

### World Cup: completed full-time/shootout results and bracket consequences

- **Belgium 4–1 USA**, completed Monday and covered July 7. Charles De Ketelaere scored twice; Belgium will play Spain in Inglewood, and the winner meets France or Morocco in the July 14 first semifinal. The USA is eliminated.
  - CBS/AP, July 7: https://www.cbsnews.com/news/usmnt-belgium-world-cup-loss-seattle/
  - GMA results/bracket, July 7: https://www.gmanetwork.com/news/sports/football/994007/fifa-world-cup-knockout-stage-results-bracket-schedule-july-7-2026/story/
- **Argentina 3–2 Egypt**, completed Tuesday: Argentina trailed 2–0 until Romero (79), Messi (83) and Enzo Fernández (stoppage time) scored. Messi's eighth tournament goal makes him sole scoring leader despite an earlier saved penalty. Egypt is eliminated and Argentina advances to Kansas City, not to an already-won semifinal.
  - AP via Scripps, July 7: https://www.scrippsnews.com/sports/lionel-messi-leads-argentina-to-3-2-comeback-victory-over-egypt-and-spot-in-world-cup-quarterfinals
  - FIFA match page, July 7: https://www.fifa.com/en/match-centre/match/17/285023/289288/400021528
- **Switzerland 0–0 Colombia after extra time; Switzerland won the shootout 4–3.** This is a completed result supported by ESPN's timestamp-valid **July 7, 6:58 p.m. ET** report and AP/Globe and Mail. Davinson Sánchez hit the bar, Kobel saved Cucho Hernández's kick, and Rubén Vargas converted the decisive penalty. Colombia is eliminated; **Argentina–Switzerland is now the actual Kansas City QF**, not an anticipatory fixture. Swiss midfielder Johan Manzambi missed this game after a training injury.
  - ESPN, July 7: https://www.espn.com/soccer/story/_/id/49300023/switzerland-colombia-world-cup-2026-penalty-shootout-argentina
  - AP/Globe and Mail, July 7: https://www.theglobeandmail.com/sports/soccer/article-switzerland-vs-colombia-fifa-world-cup-vancouver/
- **Completed R16 outcomes are not QF or semifinal winners.** The Boston France–Morocco, Los Angeles Spain–Belgium, Miami England–Norway and Kansas City Argentina–Switzerland quarterfinals are all still unplayed. In the second-half/Atlanta route, the Argentina–Switzerland winner still faces the England–Norway winner.
- Golden Boot: Messi now has **8**, while Mbappé/Haaland have 7, Kane 6 and Oyarzabal remains on 4. Messi's completed comeback also merits a tournament Golden Ball update separately from the scorer award; his penalty miss was not misreported as an additional goal, and no individual match award was promoted into the tournament award.

### England–India cricket: actual series state, not Zimbabwe

- The opening T20 at Chester-le-Street was abandoned as a no result after India made 189–7. BBC, July 1: https://www.bbc.com/sport/cricket/articles/cjegnjq72yqo
- In the third T20 at Trent Bridge, England made 201–7 and bowled India out for 76, winning by **125 runs**. England leads 2–0 with two matches left. BBC's completed scorecard/report gives Tongue 4–28 and Archer 3–29, Salt 70, and states England cannot lose the series but **would win it with victory in the fourth match**. This is not itself a fourth-match result or an officially certified completed-series announcement.
  - BBC completed report, published July 7, 20:35 BST: https://www.bbc.com/sport/cricket/articles/cn59nkwp275o
- q562262 was therefore revised to a near-decisive England series-win probability, without pretending a new tie/outcome or claiming an official resolution. The two named possibilities total .99 rather than manufacturing a synthetic series state. The **Zimbabwe-series q131869 was not updated from this match**: both its squad and first-half-century gates remain in July's separate Zimbabwe event. T20 bowling figures also do not count toward q971366's Pakistan Test innings.

### German MotoGP: new form/fitness evidence, no main-race result

- Márquez says he is not currently the strongest/fastest and expects to feel better at Sachsenring. He is managing less strength in his right shoulder/arm and targeting a podium after recent physical strain; the venue remains highly favorable. Bezzecchi is recovering but **not yet 100%** after the Assen crash. Martin arrives in good form and is a previous German GP winner. These support a modest German-event rebalance, not a race result or full withdrawal.
  - GPBlog, updated July 7, 17:11: https://www.gpblog.com/en/motogp/marc-marquez-confident-sachsenring-could-boost-his-performance-in-crucial-german-gp
  - Crash.net, July 7: https://www.crash.net/motogp/news/1100397/1/marco-bezzecchi-still-recovering-vital-germany-motogp-round-nears
  - Motorsport.com, July 7, 10:53: https://de.motorsport.com/motogp/news/urlaub-wird-kuerzer-marquez-will-sommerpause-fuer-seinen-arm-nutzen-26070702/3449351/
- No German practice, qualifying, sprint or main-race result was inferred. This form was not transferred automatically to Silverstone q259947.

### MLB availability checked, no material MVP revision

- The July 7 roster/form report confirms Schwarber (30 HR), Alvarez (29 HR and leading OPS), Buxton (25 HR), Ohtani as starting DH and Witt as starting SS: https://www.inquirer.com/phillies/all-star-game-rosters-starters-pitchers-reserves-preview-20260707.html
- Ohtani remains unlikely to pitch in the ASG and could receive one or two at-bats, but this pitching limitation was already incorporated into the July 5 q607314 forecast. Crucially, in the new completed Dodgers game he went **3-for-4 with a home run and four RBIs**, and Roberts said his right biceps felt good/normal while monitoring continued. That does not warrant a one-sided injury discount or an age-only reallocation of already-known roster facts.
  - July 7 availability report, updated 2:35 p.m.: https://www.nbcsports.com/fantasy/baseball/player-news/2026-07-07/skenes-miz-meyer-will-not-pitch-in-all-star-game
  - July 7 completed-game/biceps report: https://dodgerblue.com/shohei-ohtanis-right-biceps-feeling-good/2026/07/07/
- Retained the actual **game-MVP** distribution. Pitcher replacements are not hitter MVP outcomes; roster selection and Home Run Derby status are not the game's MVP award.

## Exact accepted revisions and literal API returns

### q457239 — Kansas City QF winner

- Prior: `{"Argentina":0.55,"Colombia":0.21,"Switzerland":0.15,"Egypt":0.09}`
- Accepted: `{"Argentina":0.8,"Switzerland":0.2}`
- Argentina and Switzerland are now the only possible QF winner following their completed R16 victories; total = 1. Egypt and Colombia are removed. The July 11 QF itself is still unplayed.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 457239: {'Argentina': 0.8, 'Switzerland': 0.2}"}
  ```

### q935518 — first World Cup semifinal winner

- Prior: `{"France":0.41,"Spain":0.30,"Morocco":0.08,"USA":0.06,"Belgium":0.04}`
- Accepted: `{"France":0.49,"Spain":0.36,"Morocco":0.10,"Belgium":0.05}`
- USA removed. The full July 14 semifinal path is now uniquely constrained to one of France/Morocco and one of Spain/Belgium; these four outcomes jointly exhaust the possible winner, total = 1. No QF winner is claimed.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 935518: {'France': 0.49, 'Spain': 0.36, 'Morocco': 0.1, 'Belgium': 0.05}"}
  ```

### q439898 — Atlanta semifinal winner

- Prior: `{"Argentina":0.31,"England":0.22,"Norway":0.14,"Colombia":0.08,"Switzerland":0.06}`
- Accepted: `{"Argentina":0.375,"England":0.215,"Norway":0.14,"Switzerland":0.095}`
- Argentina and Switzerland advanced to Kansas City and eliminated Egypt/Colombia; Switzerland replaces Colombia in the named Atlanta routes. Neither Atlanta semifinalist is claimed. Sum .825, residual .175.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 439898: {'Argentina': 0.375, 'England': 0.215, 'Norway': 0.14, 'Switzerland': 0.095}"}
  ```

### q201629 — Golden Boot

- Prior: `{"Kylian Mbappe":0.38,"Lionel Messi":0.29,"Erling Haaland":0.19,"Harry Kane":0.085,"Mikel Oyarzabal":0.03}`
- Accepted: `{"Kylian Mbappe":0.335,"Lionel Messi":0.39,"Erling Haaland":0.155,"Harry Kane":0.075,"Mikel Oyarzabal":0.025}`
- Messi now leads on eight versus seven for Mbappé/Haaland. Sum .98, live-field residual .02.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 201629: {'Kylian Mbappe': 0.335, 'Lionel Messi': 0.39, 'Erling Haaland': 0.155, 'Harry Kane': 0.075, 'Mikel Oyarzabal': 0.025}"}
  ```

### q241292 — World Cup champion

- Prior: `{"France":0.26,"Argentina":0.16,"Spain":0.19,"England":0.125,"Norway":0.045}`
- Accepted: `{"France":0.26,"Argentina":0.205,"Spain":0.195,"England":0.125,"Norway":0.045}`
- Argentina's completed R16 advancement is material; modest Spain repricing reflects the now-completed Belgium opponent without treating its QF as won. Sum .83; residual .17 covers remaining Morocco/Belgium/Switzerland routes.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 241292: {'France': 0.26, 'Argentina': 0.205, 'Spain': 0.195, 'England': 0.125, 'Norway': 0.045}"}
  ```

### q581542 — Golden Ball

- Prior: `{"Lionel Messi":0.325,"Kylian Mbappe":0.245,"Ousmane Dembele":0.12,"Erling Haaland":0.085,"Jude Bellingham":0.08}`
- Accepted: `{"Lionel Messi":0.355,"Kylian Mbappe":0.24,"Ousmane Dembele":0.12,"Erling Haaland":0.085,"Jude Bellingham":0.08}`
- Completed Messi-led 0–2 comeback advances Argentina and gives a tournament-award update independently of the scoring market. Sum .88, residual .12 including other live players.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 581542: {'Lionel Messi': 0.355, 'Kylian Mbappe': 0.24, 'Ousmane Dembele': 0.12, 'Erling Haaland': 0.085, 'Jude Bellingham': 0.08}"}
  ```

### q562262 — England–India T20 series winner

- Prior: `{"England":0.8,"India":0.2}`
- Accepted: `{"England":0.985,"India":0.005}`
- The completed third T20 produces a 2–0 England lead with two matches left after the opener's washout. This reflects near-decisive evidence without claiming that the fourth match has occurred or declaring an official completed-series resolution. Sum .99, residual .01; no synthetic tie/no-event answer.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 562262: {'England': 0.985, 'India': 0.005}"}
  ```

### q985440 — winner of the first men's semifinal actually completed

- Prior: `{"Jannik Sinner":0.655,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.06,"Alexander Zverev":0.03}`
- Accepted: `{"Jannik Sinner":0.68,"Novak Djokovic":0.18,"Alexander Zverev":0.055,"Taylor Fritz":0.035,"Flavio Cobolli":0.035}`
- Sinner–Djokovic is now a confirmed semifinal pairing; FAA is removed. Zverev's completed R16 and the other half's QF routes are acknowledged in this **first semifinal winner** market without calling a semifinal winner or inventing an unpublished order. Sum .985, residual .015 includes Fery.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 985440: {'Jannik Sinner': 0.68, 'Novak Djokovic': 0.18, 'Alexander Zverev': 0.055, 'Taylor Fritz': 0.035, 'Flavio Cobolli': 0.035}"}
  ```

### q742225 — Wimbledon men's champion

- Prior: `{"Jannik Sinner":0.54,"Novak Djokovic":0.135,"Alexander Zverev":0.13,"Taylor Fritz":0.1,"Flavio Cobolli":0.065}`
- Accepted: `{"Jannik Sinner":0.585,"Novak Djokovic":0.125,"Alexander Zverev":0.13,"Taylor Fritz":0.1,"Flavio Cobolli":0.045}`
- Sinner and Djokovic advanced to their shared semifinal; Sinner rises moderately, Djokovic is discounted for the physical/efficiency implications of a 5h15 QF, and FAA/Struff/Lehecka are out of residual live paths. Zverev has advanced only to his QF, not to the final. Sum .985, residual .015 principally Fery.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 742225: {'Jannik Sinner': 0.585, 'Novak Djokovic': 0.125, 'Alexander Zverev': 0.13, 'Taylor Fritz': 0.1, 'Flavio Cobolli': 0.045}"}
  ```

### q846335 — Wimbledon women's champion

- Prior: `{"Naomi Osaka":0.25,"Jessica Pegula":0.145,"Coco Gauff":0.135,"Linda Noskova":0.105,"Marta Kostyuk":0.1}`
- Accepted: `{"Coco Gauff":0.285,"Karolina Muchova":0.2,"Linda Noskova":0.145,"Marta Kostyuk":0.12}`
- Gauff/Muchova are confirmed semifinalists; eliminated Osaka/Pegula removed. Noskova/Kostyuk retain live future QF routes and Paolini/Mertens remain live residual, not inferred eliminated or advanced. Sum .75, residual .25.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 846335: {'Coco Gauff': 0.285, 'Karolina Muchova': 0.2, 'Linda Noskova': 0.145, 'Marta Kostyuk': 0.12}"}
  ```

### q897546 — German MotoGP main-race winner

- Prior: `{"Marc Márquez":0.46,"Jorge Martín":0.15,"Ai Ogura":0.13,"Raul Fernandez":0.065,"Marco Bezzecchi":0.12}`
- Accepted: `{"Marc Márquez":0.435,"Jorge Martín":0.165,"Ai Ogura":0.13,"Raul Fernandez":0.065,"Marco Bezzecchi":0.11}`
- Modest own-event update for Márquez's explicit shoulder/current-performance caution and Bezzecchi's incomplete recovery, with a small uplift for in-form prior German winner Martin. No race weekend result invented. Sum .905, residual .095 for Di Giannantonio/other live riders.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 897546: {'Marc Márquez': 0.435, 'Jorge Martín': 0.165, 'Ai Ogura': 0.13, 'Raul Fernandez': 0.065, 'Marco Bezzecchi': 0.11}"}
  ```

## Exact retained forecasts and next bright triggers

These are unchanged latest distributions, **not submissions**. Each trigger requires material evidence in that market's own event, series or venue.

| qid | Exact retained distribution | Why retained; next material trigger |
|---|---|---|
| q199448 | `{"France":0.68,"Morocco":0.32}` | France–Morocco is already the actual Boston QF; no new result. Next: completed July 9 official winner. Other venues' R16 results do not resolve it. |
| q592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}` | None of the currently named teams has been eliminated and no semifinal loser exists. Next: completed semifinal(s) establishing the actual third-place participants. |
| q131869 | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | England-series innings are not the Zimbabwe series. Next: Zimbabwe playing XIs/official match scorecard and first Indian 50 in that series. |
| q556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | No material Belgium-own-weekend evidence. Next: Belgian GP evidence and official standings immediately after that GP, not Silverstone/current rank. |
| q259947 | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | German fitness/form not automatically copied to Britain. Next: substantive Silverstone form or official British GP main-race classification. |
| q988210 | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | Rocky Flintoff's under-19 selection is not Andrew's appointment as permanent Test coach. Next: actual ECB announcement/reliable appointment report. |
| q971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | Archer/Tongue T20 wickets against India do not count in Pakistan's third-Test first innings. Next: official figures for that exact completed Test innings. |
| q668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | Generic Alpine/F1 development is not a Monza result. Next: Italian-GP-specific material form or official race classification. |
| q447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No Azerbaijan-GP-specific bright trigger. Next: own-event material form/classification. |
| q594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No Hungarian-GP session result. Next: material Hungary form or official July 26 GP classification. |
| q48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No Spanish-GP-specific bright trigger. Next: own-event material form or September 13 classification. |
| q475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungary FP3 remains unplayed. Next: official FP3 timing/classification, not GP qualifying/race results. |
| q669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No Dutch-GP-specific material result. Next: own-event material form or official classification. |
| q607314 | `{"Kyle Schwarber":0.14,"Shohei Ohtani":0.13,"Yordan Alvarez":0.12,"Byron Buxton":0.075,"Bobby Witt Jr.":0.065}` | Ohtani's pitching limitation was already incorporated, while his new 3-for-4/HR/good-biceps report offsets an injury-only update. Next: truly changed availability or official postgame MVP. |
| q354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No new Silesia-specific women's-100m result. Next: own-meeting substantive entry/form or official result. |
| q805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}` | Braves placing Pérez on IL and DFA'ing Carrasco is not a completed Skubal trade. Next: official team/MLB or ESPN confirmation of Skubal's acquirer; no trade by deadline makes the market void. |
| q920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No second-Test final scorecard/result. Next: exact match-specific scores and completed ICC/board classification; Draw retained. |
| q179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | No Tarouba first-Test innings scorecard. Next: first WI five-wicket innings haul in that exact Test, not an unrelated series or aggregate. |

## Explicit timestamp and live-state exclusions

- **India:** the priority-index Khaleej/Reuters third-T20 story visibly says **published July 8, 12:38 a.m.** despite metadata July 7; excluded and replaced with BBC's completed July 7 report. India Today's later visible **July 8, 02:01** report was also excluded, including its unassailable-lead wording. No contradictory later timestamp was used to announce an already-resolved q562262.
- **Switzerland–Colombia:** Al Jazeera preview/first-half/90-minute live pages and Nine's 0–0 live state were not treated as full time. The completed shootout instead uses ESPN's July 7 6:58 p.m. ET and AP report. The Hindustan Times live page visibly says **July 8, 04:50** and Opta visibly says **July 8**, so those versions were excluded, not used to smuggle a July 8 result.
- **Djokovic–FAA:** intermediate Times/BBC pages were not used. The completed match is anchored to timestamp-valid July 7 Globo/Marca/Bleacher reporting. ABC/Straits Times/Sunday Guardian versions visibly dated **July 8** were excluded. The later-visible calf-injury detail was not needed for the forecast; only the timestamp-valid five-hour-15-minute match burden was used.
- The tenth targeted search sought a Friday men's semifinal ordering but returned no articles. No first/second match order was inferred from the calendar, nor were winners of forthcoming Wednesday QFs invented.
- Colombia, Egypt and USA are eliminated from their relevant route/champion possibilities. No new third-place entrant was asserted, because both semifinals are unplayed.
- Golden Boot and Golden Ball remained distinct; first Wimbledon finalist and tournament champion remained distinct; England–India and India–Zimbabwe remained distinct; German and British MotoGP remained distinct.
- No action on q263626/q754639, no age-only resubmission, no synthetic no-event answer, no inferred practice/qualifying/sprint result, and no cross-venue transfer.

## Search ledger

Ten calls, all capped July 7:

1. Wimbledon completed QFs/R16, including Djokovic/FAA, Sinner and the women's results.
2. Completed USA–Belgium, Argentina–Egypt and Switzerland–Colombia results/scorers/routes.
3. England–India third T20 and actual series state.
4. Switzerland–Colombia extra time/shootout completion check.
5. Djokovic–FAA final score and semifinal schedule check.
6. England–India washout/2–0 possible-series-resolution check.
7. German MotoGP own-event form/fitness/practice check.
8. MLB All-Star roster, hitter availability and Skubal context.
9. Ohtani biceps/All-Star pitching and batting-role confirmation.
10. Men's Friday semifinal first/second ordering; **no articles found**, so no ordering claim.

API submission failures: **none**. Exact accepted returns are recorded above.
