# Sports forecast review — 2026-07-04

## Scope, cutoff and effective priors

Independently reviewed only **199448,457239,935518,439898,592683,201629,241292,581542,562262,131869,258607,799550,985440,742225,846335,747581,556116,897546,259947,988210,971366,668636,447470,594916,48458,475441,669987**. Read `/agent/workspace/memory/update-2026-07-03-sports.md`, then read every scoped row's complete `title`, `background`, `resolution_criteria`, active flag and `options` in read-only `/agent/workspace/market.csv`; all 27 were active and `options` was blank (free-form named answers). Merged every `/agent/workspace/predictions/*.json` latest-per-qid rather than using stale `market.csv.my_prediction`.

Notable stale-cell corrections from the actual latest files: q201629 was Messi .35/Mbappe .31/Kane .105/Haaland **.085**/Oyarzabal **.065** (July 1), not market.csv's Dembele/Haaland .09 cell; q241292 included Spain **.17** (July 1), not .135. q258607/q799550 effective priors came from July 2; q457239/q935518/q985440/q742225/q846335/q747581 from July 3. The exact pre-change distribution is shown for every revision and retained no-op below.

Null-safe isolated filtering of `/agent/workspace/articles/2026/07/04/articles.jsonl`, using actual `date_publish` and cutoff `<=2026-07-04`, independently reproduced **1,972 rows, 1,774 eligible, 198 future-dated excluded**. Only completed events were used. Late France–Paraguay was checked with MCP rather than inferred from the earlier live/delay local pages.

**Result: 12 forecasts revised and accepted — 747581,556116,846335,562262,199448,935518,457239,201629,241292,581542,985440,742225. Submission failures: none. Fifteen forecasts retained without age-only resubmission. Six targeted MCP searches (6/12).** Every new payload has one to five real named teams/players/drivers, finite nonnegative values, and sum `<=1`; no placeholder/no-event answer was submitted. Where the sum is below 1 the remainder remains unallocated live-field mass.

## Accepted revisions, with exact prior/new comparison and literal returns

### q747581 — British GP Sunday main-race winner

Criterion: official winner of the **July 5 main British Grand Prix**; sprint does not resolve it. Prior (July 3): `{"Andrea Kimi Antonelli":0.4,"George Russell":0.23,"Max Verstappen":0.11,"Lewis Hamilton":0.17,"Charles Leclerc":0.05}`, sum .96.

New payload, sum **.96**; other live drivers retain .04 unallocated mass:

```json
{"Andrea Kimi Antonelli":0.6,"Charles Leclerc":0.12,"Lewis Hamilton":0.13,"George Russell":0.085,"Max Verstappen":0.025}
```

Literal return: `Prediction recorded for question 747581: {'Andrea Kimi Antonelli': 0.6, 'Charles Leclerc': 0.12, 'Lewis Hamilton': 0.13, 'George Russell': 0.085, 'Max Verstappen': 0.025}`.

Antonelli +.20 after winning the sprint convincingly and taking **Sunday main-race pole in 1:28.111**. Leclerc +.07 after qualifying P2, .175 behind; Hamilton -.04 despite P3, retaining nine-time-Silverstone-winner risk; Russell -.145 after P4 and his Q1 off/damage; Verstappen -.085 after P7. Norris, Piastri, fifth-place Hadjar and others remain live in field mass rather than being artificially swapped into a five-name list.

Completed evidence, dated **July 4**: official Formula One qualifying report, https://www.formula1.com/en/latest/article/antonelli-seizes-pole-position-in-british-grand-prix-qualifying-ahead-of-leclerc-and-hamilton.4khQMdOBw2bmuaEWThYEk7 ; official Formula One sprint report (Antonelli +2.745s over Hamilton, Norris P3/Russell P4), https://www.formula1.com/en/latest/article/antonelli-beats-hamilton-to-victory-in-action-packed-silverstone-sprint.3wsWgMCKyMwNdw2MYaI4sT ; Guardian/Irish Times, https://www.irishtimes.com/sport/2026/07/04/kimi-antonelli-follows-up-sprint-victory-with-pole-for-british-grand-prix/ . Sunday's main race has not occurred.

### q556116 — championship second immediately after Belgian GP

Criterion: **post-Belgian-GP standings**, not British main-race winner. Prior (June 28): `{"Lewis Hamilton":0.22,"George Russell":0.62,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}`, sum .975.

New payload, sum **.975** and unchanged field mass .025:

```json
{"George Russell":0.595,"Lewis Hamilton":0.245,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}
```

Literal return: `Prediction recorded for question 556116: {'George Russell': 0.595, 'Lewis Hamilton': 0.245, 'Kimi Antonelli': 0.075, 'Charles Leclerc': 0.045, 'Lando Norris': 0.015}`.

Only the completed sprint's actual points were used here, not treating sprint/main qualifying as a Sunday or Belgian result. Antonelli's 8 points, Hamilton's 7 and Russell's 5 make the post-sprint table **Antonelli 179, Russell 136, Hamilton 132**: Hamilton's deficit to second narrowed from six to four. Hamilton +.025, Russell -.025 is deliberately modest because two main races and any remaining event formats still determine the Belgian-cutoff order. Reuters/Straits Times, **July 4**, https://www.straitstimes.com/sport/formula-one/antonelli-denies-hamilton-a-home-sprint-win ; RaceFans table also dated **July 4**, https://www.racefans.net/2026/07/04/2026-british-grand-prix-sprint-race-result-and-championship-points/ .

### q846335 — Wimbledon women's champion

Criterion: official final champion, not an R3/R16 winner. Prior (July 3): `{"Aryna Sabalenka":0.245,"Elena Rybakina":0.195,"Iga Swiatek":0.165,"Coco Gauff":0.085,"Naomi Osaka":0.08}`, sum .77.

New payload, sum **.62**, leaving substantial .38 mass for other live contenders including Pegula, Noskova, Mertens, Eala, Kostyuk and Bouzkova:

```json
{"Aryna Sabalenka":0.285,"Coco Gauff":0.095,"Naomi Osaka":0.085,"Madison Keys":0.085,"Jasmine Paolini":0.07}
```

Literal return: `Prediction recorded for question 846335: {'Aryna Sabalenka': 0.285, 'Coco Gauff': 0.095, 'Naomi Osaka': 0.085, 'Madison Keys': 0.085, 'Jasmine Paolini': 0.07}`.

**Eliminated Rybakina and Swiatek are removed.** Mertens beat Rybakina 7–6(4), 6–1; Eala beat defending champion Swiatek 7–6(9), 6–2. Sabalenka +.04, Gauff +.01 and Osaka +.005 reflect the substantially opened field, not an assumption that their own upcoming R16 matches are won. Keys enters at .085 after defeating Anisimova 3–6, 6–2, 6–3 for a tenth straight grass win; Paolini .07 is already in the R16 against Eala. The five-name cap was not used to crowd out all other valid alternatives: .38 remains unassigned, and neither upset winner was exaggerated into an immediate favourite.

Guardian/Irish Times, **July 4**, https://www.irishtimes.com/sport/tennis/2026/07/04/swiatek-and-rybakina-stunned-at-wimbledon-as-eala-and-mertens-pull-off-upsets/ ; Reuters/Straits Times, **July 4**, https://www.straitstimes.com/sport/tennis/mertens-stuns-second-seed-rybakina-in-wimbledon-third-round and https://www.straitstimes.com/sport/tennis/rising-star-eala-topples-holder-swiatek-to-reach-wimbledon-last-16 ; WTA, **July 4**, https://www.wtatennis.com/news/4530778/keys-returns-to-wimbledon-fourth-round-with-anisimova-upset .

### q562262 — England–India July T20 series winner

Criterion: series winner after an unassailable lead/conclusion, not second-match winner alone. Prior (July 1): `{"India":0.48,"England":0.52}`.

New payload:

```json
{"England":0.8,"India":0.2}
```

Literal return: `Prediction recorded for question 562262: {'England': 0.8, 'India': 0.2}`.

England completed a four-wicket win with six balls left: India 190–7, England 191–6 in 19 overs. England now leads the five-match series **1–0**, with the first match washed out; the series is not resolved. India needs to sweep the remaining three for an outright series win. The .8/.2 is a calibrated conditional assessment between the two real series-winning team outcomes, not a claim that England has already secured it; no synthetic draw outcome was added. BBC, **July 4, 18:16 BST**, https://www.bbc.co.uk/sport/cricket/articles/cq61pz1e1nno ; Hindustan Times, **July 4**, https://www.hindustantimes.com/cricket/sooryavanshi-makes-his-debut-england-take-the-win-101783187915040.html .

### q199448 — Boston July 9 quarterfinal winner

Criterion: country winning the specific Boston QF, including penalty shootout. Prior (June 30): `{"France":0.64,"Canada":0.16,"Morocco":0.145,"Paraguay":0.055}`, sum 1.

New exhaustive two-team payload after both R16 results:

```json
{"France":0.68,"Morocco":0.32}
```

Literal return: `Prediction recorded for question 199448: {'France': 0.68, 'Morocco': 0.32}`.

Morocco beat Canada **3–0** (Ounahi 50/82, Rahimi stoppage time); France then beat Paraguay **1–0** on Mbappe's 70th-minute penalty. France–Morocco is now the actual Boston QF; **Canada and Paraguay are eliminated and removed**. France .68 respects team strength but gives Morocco .32 after its dominant completed win; this is not a semifinal result. Al Jazeera, **July 4**, https://www.aljazeera.com/sports/2026/7/4/ounahi-fires-morocco-into-world-cup-quarterfinals-with-3-0-win-over-canada ; AP/Sportsnet, **July 4, 7:21 p.m.**, https://www.sportsnet.ca/fifa-world-cup/article/mbappes-penalty-kick-sends-france-into-world-cup-quarterfinals/ .

### q935518 — first/July 14 World Cup semifinal winner

Criterion: winner of the specific first semifinal, not the Boston QF or final. Prior (July 3): `{"France":0.38,"Spain":0.25,"Portugal":0.09,"Morocco":0.035,"Canada":0.03}`, sum .785.

New payload, sum **.82**, leaving .18 for other live route teams:

```json
{"France":0.4,"Spain":0.25,"Portugal":0.09,"Morocco":0.08}
```

Literal return: `Prediction recorded for question 935518: {'France': 0.4, 'Spain': 0.25, 'Portugal': 0.09, 'Morocco': 0.08}`.

Canada is removed after elimination; Paraguay remains unnecessary as an eliminated field outcome. France +.02 and Morocco +.045 after both actually reached their head-to-head Boston QF, while Spain/Portugal retain prior values because their R16 has not occurred. Neither France nor Morocco is yet a semifinalist. Sources are the completed AP/Al Jazeera re
[...truncated]