# Sports update — evidence cutoff 2026-07-08

## Scope and result

- Independently reviewed only the 29 scoped qids. Rechecked current `/agent/workspace/market.csv`: all 29 were `is_resolved=False`, had blank `ground_truth` and blank `options`, and required named answers. Merged every `/agent/predictions/*.json` file through `2026-07-08.json`, latest per qid; did not use `market.csv.my_prediction` as the prior. Read the July 7 sports ledger first.
- **4 material submissions accepted: q985440, q742225, q846335, q607314. Retained 25: q457239, q935518, q439898, q201629, q241292, q581542, q562262, q897546, q199448, q592683, q131869, q556116, q259947, q988210, q971366, q668636, q447470, q594916, q48458, q475441, q669987, q354508, q805635, q920782, q179451.** Submission failures: **0**.
- Used **6/12** permitted `search_news` calls, all `max_results=10`, all capped `to_date=2026-07-08`; every call returned results. Used the priority file only as triage. No `next_day`, Git, native web search, or edits to authoritative market/prediction files. Did not touch q263626, q754639, q213487, or q76066.

## Archive and date audit

Read `/agent/workspace/articles/2026/07/08/articles.jsonl` null-safely with `python -I`, passing the file as data rather than executing anything from the archive.

| Check | Count |
|---|---:|
| Total JSONL rows | 3,012 |
| Eligible by metadata through July 8 | 2,751 |
| Future metadata excluded | 261 |
| Null publication dates | 0 |
| Invalid JSON rows | 0 |

Eligible date counts: July 1 = 10; July 2 = 7; July 3 = 7; July 4 = 10; July 5 = 12; July 6 = 10; July 7 = 299; July 8 = 2,396. A sports-term index retained 777 broad candidate records, then event/title filters were applied rather than treating keyword overlap as proof.

- All `date_publish > 2026-07-08` records were excluded before reading evidence. This included July 9 Straits Times follow-ups on Fery, Zverev/Fritz, the women's semifinals and World Cup previews; eligible July 8 versions and other July 8 sources were used instead.
- A separate visible-publication-timestamp scan of metadata-eligible rows found **0** July 9+ publication/update matches in publication context. Fixture dates such as “Thursday, July 9” were not mistaken for publication dates. Unknown-date search chunks were not used as sole support for a submission.
- Prediction-file duplicate audit: before submission `2026-07-08.json` existed with **0 scoped records**; after submission it contained **4 records across 4 unique scoped qids**, exactly the four accepted updates below. Pre/post duplicate count: **0/0**.

## Completed evidence and non-results

### Wimbledon: Wednesday QFs completed; Friday route distinct from title

- Eligible July 8 AFP/Al Jazeera and Reuters reports establish **Arthur Fery def. Flavio Cobolli 6-4, 7-6(4), 6-0**, and **Alexander Zverev def. Taylor Fritz 6-4, 6-4, 6-2**. Thus the second semifinal is Zverev–Fery, not either eliminated quarterfinalist.
  - https://www.aljazeera.com/sports/2026/7/8/wildcard-fery-faces-zverev-in-wimbledon-semis-as-kostyuk-meets-noskova
  - https://www.khaleejtimes.com/sports/tennis/fery-keeps-britain-believing-ahead-of-zverev-showdown-at-wimbledon
  - BBC Zverev report, July 8, 17:45 BST: https://www.bbc.com/sport/tennis/articles/cn4dneky1lgo
- July 8 Infobae and Yahoo schedule reports put **Sinner–Djokovic first at 13:30 BST Friday**, then Zverev–Fery. Infobae: https://www.infobae.com/peru/deportes/2026/07/08/semifinales-de-wimbledon-2026-programacion-horarios-y-canales-tv-para-ver-los-partidos-en-peru/ . This updates q985440's route but **does not claim a semifinal winner or first finalist yet**. ABC explicitly cautioned that formal tournament times were due Thursday; no actual completion was inferred.
- Women: **Marta Kostyuk def. Jasmine Paolini 6-3, 6-2** and **Linda Noskova def. Elise Mertens 6-3, 7-5**, establishing Kostyuk–Noskova. Gauff–Muchova remains the other semifinal; no women's semifinal/final winner is claimed.
  - Reuters/Noskova: https://www.straitstimes.com/sport/tennis/noskova-downs-mertens-to-reach-first-grand-slam-semi-final
  - Reuters/Kostyuk: https://www.straitstimes.com/sport/tennis/kostyuk-makes-quick-work-of-paolini-to-take-wimbledon-semi-final-slot
- The four-outcome title forecasts are exhaustive after the QF eliminations. No semifinal-completion order was invented for the women's title market.

### World Cup and England–India: futures remain futures

- The complete QF schedule published July 8 confirms **France–Morocco Thursday July 9 at Boston**, Spain–Belgium Friday July 10 in Los Angeles, Norway–England Saturday July 11 in Miami, and Argentina–Switzerland Saturday July 11 in Kansas City (01:00 GMT Sunday). No QF final result exists by cutoff: https://www.aljazeera.com/sports/2026/7/8/world-cup-which-teams-made-the-quarterfinals-and-whats-the-schedule
- A targeted France–Morocco result search returned FIFA/Fox/Reuters prematch pages and a **July 9, 20:00** Boston fixture, not a final score. q199448 therefore retains France/Morocco rather than inventing a winner. Preview injuries/cards and the 2022 France–Morocco final score are not this 2026 match's result.
- The fourth England–India T20 is explicitly **scheduled for July 9 at Bristol, 18:30 local**, and the first was washed out. England leads 2-0 after the completed third match but has not yet clinched the series. q562262 retains its near-decisive but unresolved distribution; no fourth-match or actual-series-winner result was invented.
- July 8 Golden Boot audit still has Messi 8 goals/1 assist, Mbappe 7/2, Haaland 7/0, Kane 6/1, Dembele 4/2 and Oyarzabal 4/1: https://www.aljazeera.com/sports/2026/7/8/fifa-world-cup-golden-boot-race-messi-leads-mbappe-haaland-before-quarterfinals . This confirms the prior rather than adding a result. Golden Ball remains a distinct tournament award.

### MLB availability and German MotoGP

- MLB's July 7 report explicitly says **Byron Buxton was placed on the 10-day IL with a right hip strain and will miss the All-Star Game**. This removes his MVP possibility; it is not merely reduced playing time: https://www.mlb.com/news/byron-buxton-injured-list-hip-injury . His 0.075 was removed and redistributed mainly among other live hitters and the open field. No synthetic no-MVP option was added.
- German-event-only search found Márquez saying he will struggle physically but that Sachsenring requires less energy and can put Ducati near the fastest riders; he remains highly successful at the venue. No German practice, qualifying, sprint or main-race result existed. The balanced new quote does not warrant another age-only tweak after July 7: https://www.crash.net/motogp/news/1100415/1/marc-marquez-will-certainly-struggle-warns-german-motogp-different-assen . q897546 is retained and no German evidence is transferred to Silverstone q259947.

## Exact accepted distributions, priors and literal API returns

### q985440 — winner of first completed Wimbledon men's semifinal

- Prior: `{"Jannik Sinner":0.68,"Novak Djokovic":0.18,"Alexander Zverev":0.055,"Taylor Fritz":0.035,"Flavio Cobolli":0.035}`
- Accepted: `{"Jannik Sinner":0.79,"Novak Djokovic":0.21}`; sum 1.0. The reported Friday order makes Sinner–Djokovic the first route; both losers from Wednesday's second-route QFs and that route's semifinalists are removed. Conditional Sinner/Djokovic pricing follows the prior top-route matchup. Next trigger: actual first-semifinal completion/winner.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 985440: {'Jannik Sinner': 0.79, 'Novak Djokovic': 0.21}"}
  ```

### q742225 — Wimbledon men's champion

- Prior: `{"Jannik Sinner":0.585,"Novak Djokovic":0.125,"Alexander Zverev":0.13,"Taylor Fritz":0.1,"Flavio Cobolli":0.045}`
- Accepted: `{"Jannik Sinner":0.58,"Novak Djokovic":0.12,"Alexander Zverev":0.28,"Arthur Fery":0.02}`; sum 1.0. Removes Fritz/Cobolli, adds actual semifinalist Fery, and raises Zverev after his dominant completed QF while retaining the Sinner/Djokovic live top-route states. No finalist/champion is asserted. Next trigger: completed semifinals and then official final.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 742225: {'Jannik Sinner': 0.58, 'Novak Djokovic': 0.12, 'Alexander Zverev': 0.28, 'Arthur Fery': 0.02}"}
  ```

### q846335 — Wimbledon women's champion

- Prior: `{"Coco Gauff":0.285,"Karolina Muchova":0.2,"Linda Noskova":0.145,"Marta Kostyuk":0.12}`
- Accepted: `{"Coco Gauff":0.29,"Karolina Muchova":0.205,"Linda Noskova":0.25,"Marta Kostyuk":0.255}`; sum 1.0. Paolini/Mertens leave the residual field; Noskova and Kostyuk are semifinalists, with a modest Kostyuk relative uplift for her 69-minute win and in-form head-to-head evidence. Next trigger: actual semifinal results, then official final.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 846335: {'Coco Gauff': 0.29, 'Karolina Muchova': 0.205, 'Linda Noskova': 0.25, 'Marta Kostyuk': 0.255}"}
  ```

### q607314 — MLB All-Star Game MVP

- Prior: `{"Kyle Schwarber":0.14,"Shohei Ohtani":0.13,"Yordan Alvarez":0.12,"Byron Buxton":0.075,"Bobby Witt Jr.":0.065}`
- Accepted: `{"Kyle Schwarber":0.16,"Shohei Ohtani":0.14,"Yordan Alvarez":0.15,"Bobby Witt Jr.":0.075}`; sum 0.525, residual **0.475** for all other eligible players. Confirmed IL/All-Star absence eliminates Buxton; his probability is redistributed without inventing a replacement's MVP credentials. Next trigger: additional material roster/availability changes or official postgame MVP.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 607314: {'Kyle Schwarber': 0.16, 'Shohei Ohtani': 0.14, 'Yordan Alvarez': 0.15, 'Bobby Witt Jr.': 0.075}"}
  ```

## Exact retained distributions and next material triggers

These are unchanged latest per-qid predictions, **not new submissions**. Sums below 1 leave their residual to open real outcomes; no no-event outcome was manufactured.

| qid | Exact retained distribution | Reason retained / next bright trigger |
|---|---|---|
| q199448 | `{"France":0.68,"Morocco":0.32}` | Boston QF remains scheduled July 9. Next: official completed score, with shootout winner counting. |
| q562262 | `{"England":0.985,"India":0.005}` | England leads 2-0; fourth T20 remains July 9. Next: official fourth/fifth result or contemporaneous confirmation of an unassailable series winner. Residual .01. |
| q457239 | `{"Argentina":0.8,"Switzerland":0.2}` | Actual Kansas City pairing is set but QF remains July 11. Next: official completed QF winner. |
| q935518 | `{"France":0.49,"Spain":0.36,"Morocco":0.1,"Belgium":0.05}` | First-semifinal route remains four possible teams because both feeding QFs are unplayed. Next: France–Morocco and Spain–Belgium results, then July 14 SF. |
| q439898 | `{"Argentina":0.375,"England":0.215,"Norway":0.14,"Switzerland":0.095}` | Atlanta feeding QFs remain future. Next: Argentina–Switzerland and England–Norway results, then Atlanta SF. Residual .175. |
| q201629 | `{"Kylian Mbappe":0.335,"Lionel Messi":0.39,"Erling Haaland":0.155,"Harry Kane":0.075,"Mikel Oyarzabal":0.025}` | No new QF goals; July 8 table confirms prior 8/7/7/6/4 state. Next: new goals/eliminations or official award. Residual .02. |
| q241292 | `{"France":0.26,"Argentina":0.205,"Spain":0.195,"England":0.125,"Norway":0.045}` | All eight QF teams remain and no QF has begun by cutoff. Next: completed QF results. Residual .17. |
| q581542 | `{"Lionel Messi":0.355,"Kylian Mbappe":0.24,"Ousmane Dembele":0.12,"Erling Haaland":0.085,"Jude Bellingham":0.08}` | No new tournament performance since priced R16 matches; Golden Boot table is not Golden Ball. Next: QF performances or official tournament award. Residual .12. |
| q592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}` | No semifinal loser or third-place participant exists. Next: completed semifinals establishing both teams, then playoff result. Residual .695. |
| q897546 | `{"Marc Márquez":0.435,"Jorge Martín":0.165,"Ai Ogura":0.13,"Raul Fernandez":0.065,"Marco Bezzecchi":0.11}` | New physical caution is balanced by lower-energy own-track fit; no on-track result. Next: German Friday practice/direct-Q2 evidence or official Sunday main-race classification. Residual .095. |
| q131869 | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | England series is not the separate Zimbabwe event. Next: Zimbabwe playing XIs/scorecards and first Indian 50 in that exact series. Residual .07. |
| q556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | No Belgian-GP standings trigger. Next: official standings immediately after Belgian GP only. Residual .005. |
| q259947 | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | German-event form is not transferred to Silverstone. Next: British-own-weekend material evidence or main-race classification. Residual .16. |
| q988210 | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | No permanent England men's Test coach appointment. Next: ECB announcement/reliable report; interim or limited-overs roles do not count. |
| q971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | T20 wickets are not Pakistan's third-Test first innings. Next: official wickets for that completed exact Test innings. Residual .055. |
| q668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No Italian-GP-specific bright trigger. Next: own-event material form or official Monza classification. |
| q447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No Azerbaijan-GP-specific bright trigger. Next: own-event material form/classification. |
| q594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No Hungarian-GP result. Next: own-event material form or official July 26 main-race classification. |
| q48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No Spanish-GP-specific bright trigger. Next: own-event material form or September 13 classification. Residual .05. |
| q475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungary final practice remains unplayed. Next: official FP3 fastest lap, not qualifying/race order. |
| q669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No Dutch-GP-specific material result. Next: own-event material form or official classification. Residual .05. |
| q354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No Silesia women's-100m own-meeting result. Next: substantive meeting entry/form or official race result. Residual .04. |
| q805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}` | Skubal pitching a completed Tigers game is not a trade. Next: official MLB/team or ESPN confirmation of acquirer; no trade by deadline makes market void. Residual .07. |
| q920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No second-Test final scorecard. Next: exact match-specific official result/classification; unrelated West Indies–Sri Lanka draw excluded. |
| q179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | No Tarouba opening-Test innings scorecard. Next: first WI five-wicket single-innings haul in that exact Test, not series aggregate. |

## Search log and final counts

Six targeted calls, all with `to_date=2026-07-08`, `max_results=10`; none failed or returned empty:

1. Completed Wednesday Wimbledon QFs and Friday route; found Zverev/Fery results and semifinal schedule.
2. France–Morocco Boston QF final result; established July 9 prematch state only.
3. Fourth England–India T20/actual series winner; established July 9 prematch state and 2-0 England lead.
4. Exact Friday men's order/start time; corroborated Sinner–Djokovic first and Zverev–Fery second.
5. Buxton IL and other All-Star replacements; MLB confirmed Buxton will miss game.
6. German MotoGP own-event fitness/form; balanced Márquez evidence, no sessions or race result.

**Search failures/no-result calls: 0/0. API submission failures: 0. Duplicate submissions: 0. Accepted: 4. Retained: 25. Forbidden/resolved qids touched: 0. Age-only resubmissions: 0. Cross-venue/cross-series submissions: 0.**
