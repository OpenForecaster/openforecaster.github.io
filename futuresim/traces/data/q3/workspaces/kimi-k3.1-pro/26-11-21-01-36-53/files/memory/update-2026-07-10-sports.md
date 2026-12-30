# Sports update — evidence cutoff 2026-07-10 inclusive

## Scope, lineage and outcome

- Read current `market.csv` criteria, July 9 sports ledger and July 10 main-desk note. Merged every `/agent/predictions/*.json` latest-per-qid rather than using `market.csv.my_prediction` as lineage. All **32 scoped qids** were active/open with blank truth/options; resolved **q985440=Alexander Zverev** and **q446236=Zhejiang** were excluded from submissions.
- Parent's later July 9 q653425 record supersedes the sports ledger: retained latest is **Lyles .35/Tebogo .31/Bednarek .215/Levell .09, sum .965**, not `.36/.32/.225/.095`.
- **8 material revisions accepted:** q742225, q935518, q241292, q897546, q24813, q32938, q891014, q277746. **24 retained.** One initial identifier-format rejection for `q742225` created no prediction; retry used active ID `742225`. Eight successful calls used one active qid each, with unique qids and genuine 2–5 outcome payloads.
- Used **12/14** targeted `search_news` calls, each `max_results=10`, `to_date=2026-07-10`; all returned results. No `next_day`, native web, Git, direct prediction/accepted-file edits or authoritative-market edits.

## Local archive first and cutoff audit

Parsed `/agent/workspace/articles/2026/07/10/articles.jsonl` null-safely with `python -I` before any news search.

| Check | Count |
|---|---:|
| Total rows | 2,750 |
| Eligible by `date_publish <= 2026-07-10` | 2,661 |
| Future metadata excluded | 89 |
| Invalid JSON rows | 0 |
| Null publication dates | 0 |

Eligible July 10=2,183; July 9=392; earlier=86. Future-date rows were not used, including July 11 duplicates of Spain/Wimbledon reports even when their event described July 10; independently eligible AP/AFP/Reuters/local reports supplied the evidence instead. A visible-publication scan of priority eligible reports found no July 11 publication/update stamps. July 11/12/14/15 references below are scheduled fixture dates, not later evidence. Local scans found no July 10 MotoGP/Tour articles and no completed remaining World Cup QFs.

## Verified evidence and implications

- **Wimbledon men:** ATP/AP/Reuters/local July 10 reports verify **Zverev def. Fery 7-6(0), 6-2, 6-4** and **Sinner def. Djokovic 6-4, 6-4, 6-4**. Final is Sinner–Zverev Sunday July 12. Sinner has won nine straight meetings/14 straight sets; reporting lists him as a firm to overwhelming favorite, including FanDuel **-465**. q742225 is therefore finalist-only and calibrated near a no-vig conversion of that line, but does **not** infer the title.
- **Wimbledon women:** WTA/Sportstar timestamp-valid previews put Muchova–Noskova on **Saturday July 11**. There is no timestamp-valid completed final/champion; q846335 retained.
- **World Cup:** AP/Reuters/Irish Times verify **Spain 2-1 Belgium**: Fabian Ruiz 30', Charles De Ketelaere 41', Mikel Merino 88'. Spain meets France July 14. Golden Boot table remains Mbappe/Messi 8, Haaland 7, Kane 6, Dembele 5, Oyarzabal 4; neither Merino/Ruiz nor Lamine Yamal changed that leading group. France-Spain forecasting balanced France's perfect tournament and opening **-144** price against a separate Gato Mestre near-50/50 simulation; `.56/.44` is not a claimed semifinal result. Argentina–Switzerland and England–Norway remain July 11 fixtures, so no other QF winner is invented. England suspension/training doubts and Norway hotel reports are pre-match information, not a completed-QF trigger requiring another title redistribution.
- **German MotoGP:** Friday official-session reporting gives Practice **Marc Márquez P1 1:19.394, Raul Fernandez P2 +.166, Ogura P6, Bezzecchi P7, Jorge Martín P8**, all direct Q2. Raul also led FP1. This supports own-weekend form changes only; q897546 still resolves to Sunday's **main race**, not practice/Q2/qualifying/sprint. Nothing was transferred to Silverstone q259947.
- **Tour de France:** BBC/AP and contemporaneous reports verify stage-7 sprint form on July 10: **Merlier 1st, Wærenskjold 2nd, Girmay 3rd, Kanter 4th, Philipsen 5th, Pedersen 9th**; Kooij was blocked and did not contest the win. This follows Kooij's stage-5 win/Kanter-Merlier podium. Stage 11 is Vichy–Nevers on July 15, not yet run; revision preserves a larger residual for other sprinters.
- **Golf:** PGA Tour/AP/Irish Times verify McIlroy 65-66, nine under and a three-way Scottish Open midway lead with Jordan Smith/Tom Kim; Scheffler 68-72 missed his first cut in 78 starts/four years. Royal Birkdale's Open is a different event: q32938 receives only a modest form move, with Scheffler's own history of playing The Open well after Scottish struggles limiting the downgrade.
- **Hard courts:** Sportsnet/TNT/Punto de Break/Gazzetta/Marca establish Alcaraz's Montreal withdrawal, very gradual wrist rehabilitation and a conditional Cincinnati comeback target before the US Open. This is direct North-American hard-court/Cincinnati evidence, not a Wimbledon-form transfer. The Cincinnati plan is not medical clearance or a confirmed match result, so both q891014 and q277746 retain substantial match-rust/availability discount and open-field residuals.

## Accepted priors, exact payloads and literal API outputs

### q742225 — Wimbledon men's champion
- Prior: `{"Jannik Sinner":0.58,"Novak Djokovic":0.12,"Alexander Zverev":0.28,"Arthur Fery":0.02}`
- Accepted: `{"Jannik Sinner":0.79,"Alexander Zverev":0.21}`; sum 1.0 across the only two possible champions. Eliminated Djokovic/Fery removed. Next trigger: official final result.
```json
{"result":"Prediction recorded for question 742225: {'Alexander Zverev': 0.21, 'Jannik Sinner': 0.79}"}
```

### q935518 — first World Cup semifinal winner
- Prior: `{"France":0.65,"Spain":0.3,"Belgium":0.05}`
- Accepted: `{"France":0.56,"Spain":0.44}`; sum 1.0 across the only two possible winners. Belgium removed; France/Spain remain future semifinalists, not resolved winner. Next trigger: official July 14 result.
```json
{"result":"Prediction recorded for question 935518: {'France': 0.56, 'Spain': 0.44}"}
```

### q241292 — World Cup champion
- Prior: `{"France":0.35,"Argentina":0.205,"Spain":0.195,"England":0.125,"Norway":0.045}`
- Accepted: `{"France":0.3,"Argentina":0.205,"Spain":0.29,"England":0.125,"Norway":0.045}`; sum .965, residual **.035** for Switzerland/open real outcomes after Belgium elimination. Other QF teams unchanged. Next triggers: completed QFs/SFs/final.
```json
{"result":"Prediction recorded for question 241292: {'Argentina': 0.205, 'England': 0.125, 'France': 0.3, 'Norway': 0.045, 'Spain': 0.29}"}
```

### q897546 — German MotoGP main-race winner
- Prior: `{"Marc Márquez":0.5,"Jorge Martín":0.18,"Ai Ogura":0.11,"Raul Fernandez":0.06,"Marco Bezzecchi":0.055}`
- Accepted: `{"Marc Márquez":0.52,"Jorge Martín":0.15,"Ai Ogura":0.1,"Raul Fernandez":0.095,"Marco Bezzecchi":0.04}`; sum .905, residual .095. Raul gains for FP1/P2; Marc gains modestly for Practice P1; no session treated as race result. Next triggers: qualifying/sprint and official Sunday main-race classification only.
```json
{"result":"Prediction recorded for question 897546: {'Ai Ogura': 0.1, 'Jorge Martín': 0.15, 'Marc Márquez': 0.52, 'Marco Bezzecchi': 0.04, 'Raul Fernandez': 0.095}"}
```

### q24813 — Tour stage-11 winner
- Prior: `{"Olav Kooij":0.26,"Tim Merlier":0.19,"Jasper Philipsen":0.16,"Mads Pedersen":0.105,"Max Kanter":0.075}`
- Accepted: `{"Olav Kooij":0.2,"Tim Merlier":0.26,"Jasper Philipsen":0.14,"Mads Pedersen":0.09,"Max Kanter":0.085}`; sum .775, residual **.225** for Girmay, Wærenskjold and other real sprinters. Next triggers: further sprint form/withdrawals, then official stage-11 classification.
```json
{"result":"Prediction recorded for question 24813: {'Jasper Philipsen': 0.14, 'Mads Pedersen': 0.09, 'Max Kanter': 0.085, 'Olav Kooij': 0.2, 'Tim Merlier': 0.26}"}
```

### q32938 — Open Championship second-round leader
- Prior: `{"Scottie Scheffler":0.105,"Rory McIlroy":0.07,"Jon Rahm":0.06,"Tommy Fleetwood":0.045,"Viktor Hovland":0.04}`
- Accepted: `{"Rory McIlroy":0.09,"Scottie Scheffler":0.09,"Jon Rahm":0.06,"Tommy Fleetwood":0.045,"Viktor Hovland":0.04}`; sum .325, residual .675. Small form revision only, not Scottish leaderboard substitution. Next triggers: own-event draw/form and official R&A second-round leaderboard.
```json
{"result":"Prediction recorded for question 32938: {'Jon Rahm': 0.06, 'Rory McIlroy': 0.09, 'Scottie Scheffler': 0.09, 'Tommy Fleetwood': 0.045, 'Viktor Hovland': 0.04}"}
```

### q891014 — US Open men's champion
- Prior: `{"Jannik Sinner":0.53,"Carlos Alcaraz":0.3,"Alexander Zverev":0.09,"Ben Shelton":0.04,"Novak Djokovic":0.04}`
- Accepted: `{"Jannik Sinner":0.555,"Carlos Alcaraz":0.23,"Alexander Zverev":0.09,"Ben Shelton":0.04,"Novak Djokovic":0.04}`; sum .955, residual **.045**. Net effect of delayed/uncertain Alcaraz return; no grass result mechanically transferred. Next triggers: medical clearance, actual hard-court entries/results or official US Open result.
```json
{"result":"Prediction recorded for question 891014: {'Alexander Zverev': 0.09, 'Ben Shelton': 0.04, 'Carlos Alcaraz': 0.23, 'Jannik Sinner': 0.555, 'Novak Djokovic': 0.04}"}
```

### q277746 — player who defeats Djokovic at Cincinnati, conditional on a loss
- Prior: `{"Jannik Sinner":0.22,"Carlos Alcaraz":0.08,"Alexander Zverev":0.12,"João Fonseca":0.09,"Ben Shelton":0.07}`
- Accepted: `{"Jannik Sinner":0.22,"Carlos Alcaraz":0.05,"Alexander Zverev":0.12,"João Fonseca":0.09,"Ben Shelton":0.07}`; sum .55, residual .45. Direct availability/rust update only; no Cincinnati draw, opponent, loss or synthetic void outcome invented.
```json
{"result":"Prediction recorded for question 277746: {'Alexander Zverev': 0.12, 'Ben Shelton': 0.07, 'Carlos Alcaraz': 0.05, 'Jannik Sinner': 0.22, 'João Fonseca': 0.09}"}
```

Rejected preflight-format call (no stored duplicate/forecast): `{"result":"Error: question_id 'q742225' is not an active question in market.csv."}`

## Retained distributions and next material triggers

These are unchanged latest-per-qid forecasts, not new submissions. Sub-unit sums retain their real residuals.

| qid | Exact retained distribution | Reason / next trigger |
|---|---|---|
| q457239 | `{"Argentina":0.8,"Switzerland":0.2}` | July 11 Kansas City QF only; no result. Trigger: completed winner including shootout. |
| q439898 | `{"Argentina":0.375,"England":0.215,"Norway":0.14,"Switzerland":0.095}` | Atlanta-feeding QFs remain future; injury/hotel reports do not supply results. Trigger: those official QFs then Atlanta SF. Residual .175. |
| q201629 | `{"Kylian Mbappe":0.395,"Lionel Messi":0.34,"Erling Haaland":0.15,"Harry Kane":0.06,"Ousmane Dembele":0.035}` | Spain scorers did not alter 8/8/7/6/5 leading table. Trigger: new goals/assists/eliminations or official Boot. Residual .02. |
| q581542 | `{"Kylian Mbappe":0.32,"Lionel Messi":0.305,"Ousmane Dembele":0.125,"Erling Haaland":0.065,"Jude Bellingham":0.065}` | Merino/Ruiz goals and quiet-end-product Yamal match do not materially reorder award favorites. Trigger: SF/final performances or official Golden Ball. Residual .12. |
| q846335 | `{"Karolina Muchova":0.54,"Linda Noskova":0.46}` | Final remains July 11; no champion inferred. Trigger: timestamp-valid official final. |
| q592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}` | Spain/France still must lose SF and win playoff; wait for actual semifinal losers. Residual .695. |
| q131869 | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | No Zimbabwe-series scorecard. Trigger: first Indian 50 in exact July series. Residual .07. |
| q556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | No post-Belgian-GP standings. Trigger: official table only. Residual .005. |
| q259947 | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | German Friday evidence not transferred to Silverstone. Trigger: British-own-weekend evidence/main race. Residual .16. |
| q988210 | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | No ECB permanent appointment. Trigger: official/reliably confirmed appointment. |
| q971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | Exact Pakistan third-Test first innings not completed. Trigger: official scorecard. Residual .055. |
| q668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No Monza-own-event trigger. |
| q447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No Baku-own-event trigger. |
| q594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No Hungarian main-race result. |
| q48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No Spanish-GP-specific trigger. Residual .05. |
| q475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungarian FP3 still future; use official fastest lap, not qualifying/race. |
| q669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No Dutch-GP-specific trigger. Residual .05. |
| q607314 | `{"Kyle Schwarber":0.16,"Yordan Alvarez":0.15,"Shohei Ohtani":0.14,"Bobby Witt Jr.":0.075}` | No new material candidate-availability move; trigger roster news/postgame MVP. Residual .475. |
| q354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No Silesia-own-race development. Residual .04. |
| q805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12,"New York Yankees":0.1}` | No official/ESPN-confirmed Skubal trade. Completed acquirer only; no-trade remains void. Residual .07. |
| q920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No second-Test final classification. |
| q179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Jomel Warrican":0.14,"Kemar Roach":0.12}` | No Tarouba first single-innings five-for; await exact scorecard. |
| q524604 | `{"Szymon Marciniak":0.17,"Michael Oliver":0.1,"Danny Makkelie":0.075,"Clement Turpin":0.055,"Francois Letexier":0.04}` | No official final appointment/new slate. QF duty is not final appointment. Residual .56. |
| q653425 | `{"Noah Lyles":0.35,"Letsile Tebogo":0.31,"Kenneth Bednarek":0.215,"Bryan Levell":0.09}` | Parent's same-day final forecast retained; Gout remains removed after season-ending injury. Trigger: material entry/news or final. Residual .035. |

## Exact search log and exclusions

All 12 calls returned results and used July 10 cutoff:
1. Wimbledon men's semifinals/final H2H: verified exact scores and Sinner's nine-match streak.
2. Spain–Belgium result/Golden Boot: verified 2-1, scorers and unchanged leading goal table.
3. German Friday MotoGP/direct Q2: verified full order and session times.
4. Tour stage 7/stage-11 route and sprint form: verified Merlier stage-7 win and July 15 target.
5. Scottish Open/Open form: verified McIlroy co-lead and Scheffler missed cut.
6. Women's final status: timestamp-valid July 11 previews only, no result.
7. France–Spain semifinal preview: fixture, team form, Mbappe minor ankle reassurance and opening price.
8. Golden Ball/current award race: no Spain-driven top-candidate reorder; Yamal/Rodri remain longer shots.
9. Cincinnati/US Open hard-court news: Montreal withdrawal and conditional Alcaraz return plan identified.
10. Post-quarterfinal title calibration: Opta was pre-Spain–Belgium; Gato Mestre postmatch model and market checks used without pretending Opta had updated.
11. Alcaraz rehabilitation corroboration: cautious mini-preseason/no-string or light training, not full clearance.
12. Sinner–Zverev final calibration: -465 line, expert/form evidence, no champion inferred.

**Exclusions:** visibly/metadata July 11+ articles were not used; schedule mentions were not mistaken for reports. Resolved q985440/q446236, out-of-scope qids, other-desk July 10 records and all authoritative files were untouched. No Wimbledon semifinalist was confused with champion, no MotoGP Friday session with Sunday main race, no Tour stage 7 with stage 11, no Scottish Open with The Open, and no Cincinnati conditional-return report with an actual match.

## Post-call reconciliation

- Independently re-read `/agent/predictions/2026-07-10.json`: **13 records/13 unique qids total**, comprising exactly **8 new scoped sports records** and 5 other-desk records; no duplicate sports qids. Every one of the eight stored sports payloads matched its accepted payload byte-for-value; all eight latest-per-qid merged distributions also matched.
- Fresh complete merged lineage covered **32/32** scoped active qids. Every current scoped payload has 2–5 genuine outcomes, finite nonnegative probabilities and sum <=1. No synthetic no-event/void answer was added.
- Literal accepted API responses above are all eight unique successful calls; failure count **1 identifier-format rejection, 0 failed record writes**, duplicate sports submissions **0**. Parent-owned `/agent/workspace/memory/accepted-2026-07-10.json` was read independently, not edited or treated as sports lineage.

**Final counts: 32 reviewed; 8 accepted revisions; 24 retained; 12 searches; 9 submission attempts = 8 accepted + 1 format rejection; 0 duplicate sports submissions.**
