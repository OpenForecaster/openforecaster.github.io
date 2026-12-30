# Sports update — evidence cutoff 2026-07-06

## Scope and result

- Reviewed the 29 assigned active qids only. Rechecked `market.csv`, the latest per-qid prediction records across the dated files, and `update-2026-07-05-sports.md`. Market/prediction files were not edited.
- **10 material revisions accepted; 19 distributions retained; 0 failed submissions.** Each submission was a separate one-qid call. All accepted payloads have 4–5 real named outcomes, finite nonnegative values, totals no greater than 1, and positive live-field residual.
- Used **6/10** targeted `search_news` calls, all capped `to_date=2026-07-06`; no `next_day`, Git, or native web calls. `news-priority-2026-07-06.json` was used as triage only, with publication times and facts checked against the articles.
- Retained forecasts were not refreshed merely because a day elapsed.

## Local July 6 archive audit

Read `/agent/workspace/articles/2026/07/06/articles.jsonl` null-safely with `python -I`, testing `date_publish` before using article content and excluding `date_publish[:10] > 2026-07-06`.

| Check | Count |
|---|---:|
| Total rows | 2,971 |
| Eligible through July 6 | 2,731 |
| Future-date excluded | 240 |
| Null publication dates | 0 |
| Invalid rows | 0 |

Eligible publication-date counts: July 1 = 10; July 2 = 11; July 3 = 54; July 4 = 14; July 5 = 282; July 6 = 2,360. Visible publication times were checked separately from archive metadata.

## Completed evidence used

### World Cup

- England defeated Mexico **3–2**. Bellingham scored at 36 and 38 minutes; Kane converted a 60th-minute penalty and also assisted Bellingham. Mexico scored through Quiñones and Jiménez. England next plays Norway in **Miami on July 11**; England is live, Mexico is out.
  - FIFA, July 6: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights
  - ESPN, July 6: https://www.espn.com/soccer/story/_/id/49280180/mexico-england-world-cup-2026-result-score-recap-jude-bellingham-harry-kane-jarell-quansah
- Spain defeated Portugal **1–0**, completed July 6, with Merino scoring at **90+1**. AP confirms the late goal and full-time result; Ferran Torres supplied the winner's service in Sofascore's completed-match report. Portugal is eliminated. Yamal did not score or assist that winner and Oyarzabal remained on four goals.
  - AP, July 6: https://apnews.com/article/world-cup-portugal-spain-score-38ab465c7d5734bb504d3e44292d5a6a
  - Sofascore, July 6: https://www.sofascore.com/news/spain-1-0-portugal-merino-seals-world-cup-win-in-stoppage-time
- Golden Boot table after the completed matches: Mbappé 7 goals/2 assists; Messi 7/0; Haaland 7/0; Kane 6/1; Dembélé 4/2; Oyarzabal 4/1. Tie-break is assists, then minutes. Kane was increased, but not made favorite over the three players on seven.
  - Al Jazeera, July 6: https://www.aljazeera.com/sports/2026/7/6/who-is-leading-the-race-for-the-fifa-world-cup-2026-golden-boot-award
- **USA–Belgium was pregame, not a result.** USA Today's timestamp-valid page was updated July 6 at 5:29 p.m. ET for an 8 p.m. ET kickoff; Sporting News likewise showed pregame updates. Both possible winners remain unnamed-field/live candidates in q935518, rather than an asserted quarterfinalist.
  - https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/06/usa-belgium-world-cup-live-score-usmnt-lineups-watch-highlights/90817355007/
  - https://www.sportingnews.com/us/soccer/news/usa-vs-belgium-world-cup-live-score-result-highlights/025e4e52bfdf8bb1180f0950
- Bellingham's completed two-goal R16 performance was considered separately for the tournament Golden Ball (q581542); this was not treated as proof he will win either the match or tournament award, nor as a Golden Boot leaderboard move.

### Wimbledon — completed Monday fourth-round matches

- Women: Paolini beat Eala 6–4, 4–6, 6–3; Kostyuk beat Krueger 6–4, 6–4; Mertens beat Bouzkova 6–4, 6–4; Noskova beat Keys 6–4, 7–6(2). The lower-quarterfinal pairs are **Paolini–Kostyuk** and **Noskova–Mertens**, joining **Osaka–Muchova** and **Pegula–Gauff**. Keys is out; Noskova and Kostyuk are not merely future generic-field candidates.
- Men: Cobolli beat De Minaur 7–5, 7–6(4), 6–3; Fery beat Dimitrov 7–5, 3–6, 4–6, 6–4, 7–6(10–7); Fritz beat Bublik 7–6(1), 6–4, 6–4. Cobolli–Fery is a quarterfinal. Fritz has 23 aces/47 winners in his 1h39 win and a reported 10–5 head-to-head against Zverev.
- **Zverev–Lehecka was suspended unfinished**, with Zverev leading 6–4, 7–5, 3–3. It was not treated as a Zverev quarterfinal advancement or a retirement.
  - AP results, July 6: https://wtop.com/sports/2026/07/wimbledon-results-8/
  - Reuters via CNA, July 6: https://www.channelnewsasia.com/sport/cobolli-and-paolini-keep-bubbling-wimbledon-quarter-finals-britains-fery-stays-afloat-6236241
  - Reuters via Khaleej Times, July 6: https://www.khaleejtimes.com/sports/tennis/cobolli-and-paolini-keep-bubbling-into-wimbledon-quarterfinals
  - AFP/France24 on Fritz, July 6: https://www.france24.com/en/live-news/20260706-fritz-powers-past-bublik-into-wimbledon-last-eight-again
  - AFP/O Globo on the curfew suspension, visibly July 6, 20:15: https://oglobo.globo.com/esportes/noticia/2026/07/06/jogo-de-zverev-pelas-oitavas-de-wimbledon-e-interrompido-por-toque-de-recolher-entenda.ghtml
  - Sport.de, July 6, 23:56, independently confirms the same 6–4, 7–5, 3–3 suspension: https://www.sport.de/news/ne16951663/wimbledon--bis-zur-sperrstunde-zverev-gegen-lehecka-voll-auf-kurs/
- Cobolli's recent French Open runner-up finish and return to a second successive Wimbledon quarterfinal were source-confirmed; they justify naming him in q742225 without doing so in q985440, whose target is the first semifinal actually completed.
  - Reuters via Straits Times, July 6: https://www.straitstimes.com/sport/tennis/cobolli-dismantles-de-minaur-for-return-to-wimbledon-quarter-finals

### India–Zimbabwe squad

- ICC's official July 6 squad of 15 is: Shreyas Iyer (captain), Tilak Varma, Vaibhav Sooryavanshi, Abhishek Sharma, Ishan Kishan, Shivam Dube, Suryansh Shedge, Rinku Singh, Harsh Dubey, Varun Chakaravarthy, Prince Yadav, Yash Thakur, Ashok Sharma, Mayank Yadav and Prabhsimran Singh.
- **Sanju Samson is not selected** and was removed from q131869. Vaibhav Sooryavanshi is selected; Indian Express reports him as a possible first-choice opener beside Abhishek. Prabhsimran is a maiden call-up/alternative top-order option, while Ishan remains a primary wicketkeeper option. Playing XIs are not known and no series fifty has occurred. Matches are July 23/25/26 in Harare.
  - ICC, July 6: https://www.icc-cricket.com/news/india-hand-multiple-maiden-t20i-call-ups-for-zimbabwe-tour
  - Indian Express, July 6: https://indianexpress.com/article/sports/cricket/india-zimbabwe-tour-t20-series-squad-sanju-samson-dropped-10774227/

### German MotoGP — preview only

- Official MotoGP describes Marc Márquez as favorite at his strongest venue, seeking a tenth German GP win. Ogura arrives after his Assen main-race win; Raul Fernandez won the Assen sprint and was second in its GP, making him a material live-field candidate. Bezzecchi will race but is battered after the Assen crash. Martin leads Bezzecchi by seven points.
- Fermín Aldeguer remains out and unreplaced; Álex Márquez is recovering. Crutchlow continues replacing Zarco. These are entry/form facts, **not a German qualifying, sprint or main-race result**.
  - Official form preview, July 6: https://www.motogp.com/en/news/2026/07/06/hot-headlines-motogps-unpredictable-title-fight-hits-halfway-mark-in-germany/1075934
  - Official Aldeguer entry update, July 6: https://www.motogp.com/en/news/2026/07/06/no-replacement-for-aldeguer-in-germany/1076527
  - Official schedule, July 6: https://www.motogp.com/en/news/2026/07/06/time-schedule-liqui-moly-grand-prix-of-germany/1075564
- Only German main-race q897546 was revised. This venue-specific form was not automatically transferred to British main-race q259947.

## Exact accepted revisions and literal API returns

### q935518 — winner of the first World Cup semifinal

- Prior: `{"France":0.4,"Spain":0.25,"Portugal":0.09,"Morocco":0.08}`
- Accepted: `{"France":0.41,"Spain":0.30,"Morocco":0.08,"USA":0.06,"Belgium":0.04}`
- Reason: Spain advanced; Portugal is out. France/Morocco are not declared Boston winner. USA and Belgium denote the genuine pregame alternatives, not a fabricated result. Positive residual = 0.11.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 935518: {'France': 0.41, 'Spain': 0.3, 'Morocco': 0.08, 'USA': 0.06, 'Belgium': 0.04}"}
  ```

### q439898 — Atlanta semifinal winner

- Prior: `{"Argentina":0.31,"England":0.185,"Norway":0.15,"Colombia":0.08,"Switzerland":0.06}`
- Accepted: `{"Argentina":0.31,"England":0.22,"Norway":0.14,"Colombia":0.08,"Switzerland":0.06}`
- Reason: England is confirmed through to face Norway in Miami, the feeder for Atlanta; no Atlanta semifinalist or winner is asserted. Positive residual = 0.19.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 439898: {'Argentina': 0.31, 'England': 0.22, 'Norway': 0.14, 'Colombia': 0.08, 'Switzerland': 0.06}"}
  ```

### q592683 — World Cup third-place playoff winner

- Prior: `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}`
- Accepted: `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}`
- Reason: eliminated Portugal removed; neither semifinal nor its losers has been played, so no third-place participant is invented. Positive residual = 0.705.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 592683: {'Argentina': 0.09, 'France': 0.08, 'Spain': 0.07, 'England': 0.055}"}
  ```

### q201629 — official Golden Boot winner

- Prior: `{"Kylian Mbappe":0.38,"Lionel Messi":0.29,"Erling Haaland":0.19,"Harry Kane":0.065,"Mikel Oyarzabal":0.03}`
- Accepted: `{"Kylian Mbappe":0.38,"Lionel Messi":0.29,"Erling Haaland":0.19,"Harry Kane":0.085,"Mikel Oyarzabal":0.03}`
- Reason: Kane reaches six, still trailing three players on seven. Oyarzabal did not add a goal in Spain's win. Positive residual = 0.025.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 201629: {'Kylian Mbappe': 0.38, 'Lionel Messi': 0.29, 'Erling Haaland': 0.19, 'Harry Kane': 0.085, 'Mikel Oyarzabal': 0.03}"}
  ```

### q241292 — World Cup champion

- Prior: `{"France":0.255,"Argentina":0.16,"Spain":0.17,"England":0.1,"Norway":0.045}`
- Accepted: `{"France":0.26,"Argentina":0.16,"Spain":0.19,"England":0.125,"Norway":0.045}`
- Reason: modest advancement updates for Spain and England; no quarterfinal or later winner inferred. Portugal and Mexico remained outside this live shortlist. Positive residual = 0.22.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 241292: {'France': 0.26, 'Argentina': 0.16, 'Spain': 0.19, 'England': 0.125, 'Norway': 0.045}"}
  ```

### q581542 — official tournament Golden Ball winner

- Prior: `{"Lionel Messi":0.33,"Kylian Mbappe":0.245,"Ousmane Dembele":0.12,"Lamine Yamal":0.075,"Erling Haaland":0.09}`
- Accepted: `{"Lionel Messi":0.325,"Kylian Mbappe":0.245,"Ousmane Dembele":0.12,"Erling Haaland":0.085,"Jude Bellingham":0.08}`
- Reason: Bellingham earns a genuine tournament-award candidate slot from the completed Mexico win; Yamal remains within positive residual rather than being made an impossible outcome. Positive residual = 0.145.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 581542: {'Lionel Messi': 0.325, 'Kylian Mbappe': 0.245, 'Ousmane Dembele': 0.12, 'Erling Haaland': 0.085, 'Jude Bellingham': 0.08}"}
  ```

### q131869 — first Indian fifty in the July Zimbabwe T20 series

- Prior: `{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}`
- Accepted: `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}`
- Reason: official squad removes Samson and introduces potential opener Vaibhav; this does not borrow any fifty from the separate England series. Positive residual = 0.07 for Rinku/Prabhsimran/other selected players.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 131869: {'Abhishek Sharma': 0.27, 'Tilak Varma': 0.21, 'Vaibhav Sooryavanshi': 0.18, 'Ishan Kishan': 0.15, 'Shreyas Iyer': 0.12}"}
  ```

### q742225 — official Wimbledon men's champion

- Prior: `{"Jannik Sinner":0.6,"Novak Djokovic":0.14,"Alexander Zverev":0.145,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.025}`
- Accepted: `{"Jannik Sinner":0.54,"Novak Djokovic":0.135,"Alexander Zverev":0.13,"Taylor Fritz":0.1,"Flavio Cobolli":0.065}`
- Reason: completed Fritz/Cobolli wins and Cobolli's Fery quarterfinal route are material; Keys-style elimination logic is not applied to unfinished Zverev. FAA/Fery/Struff/Lehecka remain in the positive residual. Positive residual = 0.03.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 742225: {'Jannik Sinner': 0.54, 'Novak Djokovic': 0.135, 'Alexander Zverev': 0.13, 'Taylor Fritz': 0.1, 'Flavio Cobolli': 0.065}"}
  ```

### q846335 — official Wimbledon women's champion

- Prior: `{"Naomi Osaka":0.225,"Jessica Pegula":0.13,"Coco Gauff":0.12,"Madison Keys":0.085,"Jasmine Paolini":0.07}`
- Accepted: `{"Naomi Osaka":0.25,"Jessica Pegula":0.145,"Coco Gauff":0.135,"Linda Noskova":0.105,"Marta Kostyuk":0.1}`
- Reason: Keys is out, all eight QF players are re-weighted by the completed routes, and the two newly confirmed lower-half winners enter. Paolini/Muchova/Mertens remain live residual, not eliminated names. Positive residual = 0.265.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 846335: {'Naomi Osaka': 0.25, 'Jessica Pegula': 0.145, 'Coco Gauff': 0.135, 'Linda Noskova': 0.105, 'Marta Kostyuk': 0.1}"}
  ```

### q897546 — German MotoGP main-race winner

- Prior: `{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.13,"Fabio Di Giannantonio":0.05}`
- Accepted: `{"Marc Márquez":0.46,"Jorge Martín":0.15,"Ai Ogura":0.13,"Raul Fernandez":0.065,"Marco Bezzecchi":0.12}`
- Reason: official venue-favorite/form evidence and Assen form justify a modest Márquez/Ogura/Fernandez revision and a Bezzecchi fitness discount. Di Giannantonio and other riders remain field candidates. Positive residual = 0.075.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 897546: {'Marc Márquez': 0.46, 'Jorge Martín': 0.15, 'Ai Ogura': 0.13, 'Raul Fernandez': 0.065, 'Marco Bezzecchi': 0.12}"}
  ```

## Retained forecasts and no-op triggers

The following are the unchanged latest distributions, not new submissions. Each next trigger requires evidence within the market's own event/series/venue rather than a calendar inference.

| qid | Exact retained distribution | Why no July 6 revision; next material trigger |
|---|---|---|
| q199448 | `{"France":0.68,"Morocco":0.32}` | Boston France–Morocco QF is still future. Next: completed July 9 official result; Spain/Portugal is a separate bracket match. |
| q457239 | `{"Argentina":0.55,"Colombia":0.21,"Switzerland":0.15,"Egypt":0.09}` | Kansas City QF remains unplayed. Next: completed July 11 official result, not a Miami/other-venue score. |
| q562262 | `{"England":0.8,"India":0.2}` | No completed England–India series result; Zimbabwe tour squad is a different series. Next: unassailable series lead or final completed result. |
| q985440 | `{"Jannik Sinner":0.655,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.06,"Alexander Zverev":0.03}` | No men's semifinal has occurred; Monday's other-half R16 results are not a new first-finalist. Next: QFs establishing semifinalists and then the first semifinal actually completed; do not infer semifinal order. |
| q556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | Mercedes/Ferrari commentary is not new Belgium-specific performance/standings evidence. Next: Belgian weekend evidence, then official standings immediately after that GP only. |
| q259947 | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | German form is not automatically Silverstone evidence. Next: genuinely material British-GP form or its official main-race classification. |
| q988210 | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | Archive headline scan found no formal ECB appointment. Next: ECB announcement/reliable reporting of the permanent men's Test successor. |
| q971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No third-Test Pakistan-first-innings scorecard. Next: that innings' bowling figures, with the eventual most-wickets bowler as resolution gate. |
| q668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No Italian-GP-specific new session result. Next: material Monza evidence, ultimately official September classification. |
| q447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No Azerbaijan-GP-specific material development. Next: that event's official classification/material own-session evidence. |
| q594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No Hungarian-GP-specific evidence from generic Ferrari/Mercedes analysis. Next: Hungary-session evidence or official July 26 race result. |
| q48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No Spanish-GP-specific material update. Next: own-event evidence or official September 13 classification. |
| q475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungarian final practice has not occurred. Next: genuine Hungary FP3 evidence and official fastest-lap result, not a race/qualifying result. |
| q669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No Dutch-GP-specific material update. Next: own-event evidence or official Zandvoort classification. |
| q607314 | `{"Kyle Schwarber":0.14,"Shohei Ohtani":0.13,"Yordan Alvarez":0.12,"Byron Buxton":0.075,"Bobby Witt Jr.":0.065}` | Ranger Suárez injury is not a named-hitter game-MVP result and roster selection is not the award. Next: material player availability/form for the actual ASG or official postgame MVP announcement. |
| q354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No new Silesia-specific women's 100m result/evidence. Next: own-meeting entry/form evidence or official race classification. |
| q805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}` | No confirmed new Skubal acquiring-team transaction. Next: official team/MLB or ESPN confirmation of a completed trade; if no trade by deadline the market is void, not a fifth-team update. |
| q920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No second-Test final scorecard. Next: actual match-specific material scores and completed ICC/board result, with Draw retained. |
| q179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | No Tarouba opening-Test bowling scorecard. Next: first confirmed WI five-wicket **single-innings** haul in that exact Test; not another series or match aggregate. |

## Explicit exclusions and scope guards

- Excluded the Fox Sports Australia Wimbledon page despite `date_publish=2026-07-06`: its visible time is **July 7, 2026, 7:12 a.m.** It was not used. L'Équipe's suspension page also visibly says published July 7, so the completeness/suspension fact instead uses timestamp-valid O Globo and Sport.de above.
- Did not promote BBC or other intermediate/live Wimbledon states into completed Keys/Dimitrov/Fery results. Completed scores rely on AP/Reuters/AFP reports within the cutoff.
- No names were kept as possible champions merely because they were yesterday's plausible candidates: Portugal, Mexico and Keys are eliminated; Samson is not in the Zimbabwe squad. R16 losers were not imported into any third-place list.
- No World Cup quarterfinal, semifinal, final or third-place result was inferred from its scheduled date. England–Norway is an upcoming Miami QF, not an Atlanta semifinal result. USA–Belgium remained pregame in accepted evidence.
- Wimbledon **men's champion** q742225 and **first player to reach the final** q985440 were handled separately. q742225's Cobolli/Fritz route revision was not copied as q985440 age-only churn.
- Golden Boot and Golden Ball were assessed separately; Bellingham's performance is a Golden Ball case, not a new tie atop the scoring table. No game-MVP honor was promoted to tournament MVP.
- No German MotoGP practice, qualifying, sprint or main result was invented; q897546 is a form-based pre-event update only. Its German/Sachsenring form was not automatically transferred to Britain/Silverstone.
- No resampling based on July 7+ content, no cross-series India fifty, no cross-venue F1/MotoGP transfer, and no added synthetic no-event outcome.

## Search ledger

Six targeted searches used: (1) completed Wimbledon Monday R16 results; (2) completed England–Mexico and Portugal–Spain results/scorers; (3) official India–Zimbabwe squad/Samson omission; (4) German MotoGP form/entries/schedule; (5) USA–Belgium completed-result check, which returned pregame live pages; (6) Zverev–Lehecka result/suspension check, which returned the curfew suspension plus later-visible sources excluded above.

All six had `to_date=2026-07-06`. No more searches are needed for the retained no-op questions: no new material result was established for their own resolution gates, and age-only refreshes are intentionally avoided.
