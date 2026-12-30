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

Canada is removed after elimination; Paraguay remains unnecessary as an eliminated field outcome. France +.02 and Morocco +.045 after both actually reached their head-to-head Boston QF, while Spain/Portugal retain prior values because their R16 has not occurred. Neither France nor Morocco is yet a semifinalist. Sources are the completed AP/Al Jazeera reports under q199448.

### q457239 — Kansas City July 11 quarterfinal winner

Criterion: winner of the specific Kansas City QF. Prior (July 3): `{"Argentina":0.496,"Colombia":0.179,"Switzerland":0.13,"Egypt":0.08,"Ghana":0.045}`, sum .93.

New exhaustive four-live-team payload:

```json
{"Argentina":0.55,"Colombia":0.21,"Switzerland":0.15,"Egypt":0.09}
```

Literal return: `Prediction recorded for question 457239: {'Argentina': 0.55, 'Colombia': 0.21, 'Switzerland': 0.15, 'Egypt': 0.09}`.

Argentina beat Cape Verde **3–2 after extra time** and meets Egypt in R16; Colombia beat Ghana **1–0** and meets Switzerland. Ghana and Cape Verde are eliminated, leaving exactly these four possible QF participants/winners, hence sum 1 without inventing a fifth alternative. Argentina's advancement lifts its absolute chance but the narrow struggle tempers it; Colombia's controlled unbeaten performance earns a relative gain. Neither R16 match is represented as completed. Reuters/Straits Times, **July 4**, https://www.straitstimes.com/sport/football/argentina-beat-cape-verde-3-2-in-extra-time-thriller and https://www.straitstimes.com/sport/football/colombia-beat-ghana-1-0-to-set-up-switzerland-showdown ; OFC tournament report, **July 4**, https://www.oceaniafootball.com/argentina-survive-major-scare-as-round-of-32-concludes/ .

### q201629 — FIFA Golden Boot

Criterion: official tournament-end Golden Boot, including FIFA tiebreakers. Prior from July 1 file: `{"Lionel Messi":0.35,"Kylian Mbappe":0.31,"Harry Kane":0.105,"Erling Haaland":0.085,"Mikel Oyarzabal":0.065}`, sum .915.

New payload, sum **.925**, retaining .075 for Dembele, Vinicius, Ronaldo and other live routes:

```json
{"Lionel Messi":0.34,"Kylian Mbappe":0.36,"Harry Kane":0.095,"Erling Haaland":0.08,"Mikel Oyarzabal":0.05}
```

Literal return: `Prediction recorded for question 201629: {'Lionel Messi': 0.34, 'Kylian Mbappe': 0.36, 'Harry Kane': 0.095, 'Erling Haaland': 0.08, 'Mikel Oyarzabal': 0.05}`.

Messi reached seven with his 20th career World Cup goal; **the later completed France result means Mbappe also has seven**, not a continuing one-goal Messi lead. France is already in the QF whereas Argentina still has an R16 match. Mbappe therefore +.05 and narrowly leads Messi, who is -.01 after the late France result rather than receiving the initially contemplated solo-lead increase. Kane/Haaland still have five and Oyarzabal four. No swap was made merely to include Dembele: he and Vinicius also have four and remain supported in unallocated mass. CBS, **July 4**, https://www.cbsnews.com/miami/news/messi-miami-golden-boot-7-4-2026/ ; AP/TSN, **July 4, 7:22 p.m. EDT**, https://www.tsn.ca/soccer/article/mbappe-guides-france-to-world-cup-quarterfinals-paraguay-eliminated-n1-49264137/ . The award is not yet decided.

### q241292 — World Cup champion

Criterion: official July 19 final winner. Prior from July 1: `{"France":0.23,"Argentina":0.163,"Spain":0.17,"England":0.102,"Brazil":0.081}`, sum .746.

New payload, sum **.758**, preserving .242 for all other live teams:

```json
{"France":0.245,"Argentina":0.16,"Spain":0.17,"England":0.102,"Brazil":0.081}
```

Literal return: `Prediction recorded for question 241292: {'France': 0.245, 'Argentina': 0.16, 'Spain': 0.17, 'England': 0.102, 'Brazil': 0.081}`.

France +.015 after confirmed QF advancement; Argentina -.003 because the benefit of surviving Cape Verde is offset by needing extra time/a deflected own goal against a huge underdog and continued dependence on Messi. Spain, England and Brazil are unchanged because their new results were not in the accepted completed evidence. Brazil remains a legitimate named contender rather than being crowded out just to insert Morocco/Portugal; those and Colombia remain in field mass. Sources: AP France–Paraguay and Reuters Argentina–Cape Verde above; Reuters/GMA, **July 4**, https://www.gmanetwork.com/news/sports/football/993739/fifa-world-cup-2026-argentina-vs-cape-verde-messi/story/ .

### q581542 — FIFA Golden Ball

Criterion: tournament-wide officially announced best player, distinct from goal-scoring Golden Boot and match awards. Prior (July 1): `{"Lionel Messi":0.34,"Kylian Mbappe":0.225,"Lamine Yamal":0.075,"Ousmane Dembele":0.13,"Harry Kane":0.07}`, sum .84.

New payload, sum **.86**:

```json
{"Lionel Messi":0.35,"Kylian Mbappe":0.245,"Ousmane Dembele":0.12,"Lamine Yamal":0.075,"Harry Kane":0.07}
```

Literal return: `Prediction recorded for question 581542: {'Lionel Messi': 0.35, 'Kylian Mbappe': 0.245, 'Ousmane Dembele': 0.12, 'Lamine Yamal': 0.075, 'Harry Kane': 0.07}`.

Messi +.01 after scoring, supplying both decisive corners and driving Argentina's survival; Mbappe +.02 after his winning penalty and France's QF advancement. Dembele -.01 reflects relative tournament impact while remaining a real candidate. This smaller/different update from Golden Boot preserves distinct award criteria, and neither man's official award is assumed. Sources under q201629/q199448.

### q985440 — first man to reach Wimbledon final

Criterion: winner of the first completed **men's semifinal**, not women's elimination or men's champion. Prior (July 3): `{"Jannik Sinner":0.63,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.07,"Alexander Zverev":0.02}`, sum .91.

New payload, sum **.92**, retaining .08 for other live men and eventual semifinal-order uncertainty:

```json
{"Jannik Sinner":0.63,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.07,"Alexander Zverev":0.03}
```

Literal return: `Prediction recorded for question 985440: {'Jannik Sinner': 0.63, 'Novak Djokovic': 0.19, 'Félix Auger-Aliassime': 0.07, 'Alexander Zverev': 0.03}`.

Only the men's result was used: Zverev beat Marcos Giron **6–2, 7–6(4), 6–4** and next faces Jiri Lehecka, warranting +.01. No Swiatek/Rybakina evidence was transferred to this men's draw, no semifinal order/result is assumed, and Sinner/Djokovic/Auger-Aliassime are unchanged without new matches today. BBC, **July 4**, https://www.bbc.com/sport/tennis/articles/clyep040vlmo .

### q742225 — Wimbledon men's champion

Criterion: official July 12 men's champion. Prior (July 3): `{"Jannik Sinner":0.585,"Novak Djokovic":0.14,"Alexander Zverev":0.135,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.035}`, sum .97.

New payload, sum **.98**, leaving .02 for all other live players:

```json
{"Jannik Sinner":0.585,"Novak Djokovic":0.14,"Alexander Zverev":0.145,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.035}
```

Literal return: `Prediction recorded for question 742225: {'Jannik Sinner': 0.585, 'Novak Djokovic': 0.14, 'Alexander Zverev': 0.145, 'Taylor Fritz': 0.075, 'Félix Auger-Aliassime': 0.035}`.

Zverev +.01 after his clean R3 win. Fritz stays .075: he did beat Sonego 4–6, 6–3, 6–4, 7–6(5), but losing the first set balances the advancement signal. The other three are not moved for age. BBC **July 4** source under q985440.

## Exact retained no-ops (15)

| qid / exact distinct criterion | Effective latest distribution retained | July 4 assessment |
|---|---|---|
| **439898 — Atlanta July 15 semifinal winner** | `{"Argentina":0.3,"England":0.185,"Brazil":0.155,"Colombia":0.08,"Norway":0.065}` | Argentina/Colombia completed R32 advancement is evaluated above, but neither is a semifinalist. Argentina's survival and poor defensive performance offset, and Colombia's gain is already material in q457239; no mechanical copy to this later match-winner route. All five named teams remain live. |
| **592683 — third-place playoff winner** | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | Both semifinal losers/playoff participants remain unknown. QF/R16 advancement does not identify this distinct match. |
| **258607 — Women's T20 World Cup country winner** | `{"Australia":0.58,"England":0.42}` | Both finalists remain unbeaten; no July 5 final result or material injury exists. Reuters **July 4** is a preview only: https://www.straitstimes.com/sport/australia-eye-seventh-womens-t20-world-cup-crown-as-england-seek-home-glory . |
| **799550 — Women's Player of the Tournament** | `{"Danni Wyatt-Hodge":0.32,"Ellyse Perry":0.2,"Beth Mooney":0.09,"Ashleigh Gardner":0.16,"Nat Sciver-Brunt":0.08}` | Preview confirms Wyatt-Hodge leads runs and Perry has three POTM awards, already reflected in late July 2 effective values. Sciver-Brunt's calf injury was overcome previously; no new medical bulletin/final performance/official award. .15 field mass retained. |
| **131869 — India's first fifty in later Zimbabwe T20 series** | `{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}` | Old Trafford was England, not Zimbabwe. Actual scores Sharma 43/Kishan 49/Iyer 37/Sooryavanshi 14 do not resolve this separate July series. |
| **897546 — German MotoGP main race** | `{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.13,"Fabio Di Giannantonio":0.05}` | No completed German race/new entry-medical trigger. Silverstone F1 is a different series. |
| **259947 — British MotoGP main race** | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | August 9 MotoGP main race, not this weekend's F1 sprint/main qualifying. No event-specific trigger. |
| **988210 — permanent successor to McCullum** | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | No formal ECB permanent Test-head-coach appointment. T20 reports are not the required announcement. |
| **971366 — most England wickets in Pakistan's first innings of third Test** | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No September third-Test first-innings scorecard/new official XI. Archer/Tongue T20 overs do not answer this Test-innings market. |
| **668636 — Italian GP main-race winner** | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No automatic transfer of Silverstone Saturday evidence to September 6 Monza. |
| **447470 — Azerbaijan GP main-race winner** | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | September 26 Baku is a distinct venue/event; no revision. |
| **594916 — Hungarian GP main-race winner** | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | July 26 Hungaroring is not Silverstone; no automatic venue transfer. |
| **48458 — Spanish GP main-race winner** | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | September 13 Spanish race is distinct; retained. |
| **475441 — Hungarian final-practice fastest** | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Criterion is July 25 Hungarian final practice, not British sprint or main qualifying. |
| **669987 — Dutch GP main-race winner** | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | August 23 Dutch main race retained; no Silverstone venue transfer. |

## Explicit schedules, live/intermediate and visible-future exclusions

- The local **France–Paraguay liveblog and weather-delay reports were not used as results**. Only later completed AP/Reuters July 4 reports of the 1–0 final score were accepted. France24's live page with visible **modified July 5** was excluded.
- The local Reuters `Wimbledon day six` row was a **10:07 GMT schedule/order of play**, not evidence of all listed matches. Only separately reported completed matches were used. Eala/Mertens/Keys/Zverev/Fritz results were not extrapolated to their upcoming R16 or semifinal matches.
- The local Reuters India report captured the toss and Sooryavanshi's early innings, not the final result; the completed BBC/Hindustan reports supplied the actual four-wicket outcome.
- Reuters/Straits Times main-qualifying article returned by MCP with visible **Published July 5, 12:51 a.m.** was excluded despite tool metadata July 4. Official F1's visibly July 4 qualifying report and the July 4 Guardian/Irish Times report were sufficient.
- MCP result [1] from CNA for Keys had visible **Updated July 5**, so it was not used; WTA/BBC July 4 reports supplied the result. Opta Analyst visibly **Jul 5** and Sportstar visibly **Updated Jul 05** were also excluded from Golden Boot evidence despite MCP metadata July 4. France24 modified July 5 was excluded as above.
- ESPN's Argentina recap still saying Colombia–Ghana “coming up” was treated as intermediate and not used for Colombia; Reuters/AP/OFC completed reports were used instead.
- All 198 local `date_publish >2026-07-04` rows were removed before event assessment. No women's final, Sunday British GP, upcoming R16/QF/SF, later MotoGP/F1 venue, Zimbabwe series or September Test was treated as played.
- No broad optional long-dated sports searches were run; those markets retained their supported latest distributions.

## Six targeted MCP searches (6/12)

Every request visibly specified `to_date=2026-07-04`; all six also used `from_date=2026-07-04`.

1. `Wimbledon July 4 2026 completed third round results Anisimova Keys Navarro Kostyuk Zverev Fritz Dimitrov Berrettini`, max 10 — returned BBC men's completed results and WTA women's results; visibly future-updated CNA excluded.
2. `British Grand Prix July 4 2026 Antonelli main race pole sprint result championship standings 179 136 132`, max 8 — returned official F1 main qualifying and sprint reports plus points tables; visible-July-5 Straits Times qualifying article excluded.
3. `France Paraguay World Cup July 4 2026 completed final score weather delayed match latest`, max 8 — decisive late AP/Sportsnet 1–0 completion and Mbappe seventh goal; this superseded only the earlier local live/delay status, not with a future article.
4. `Argentina Cape Verde 3-2 extra time Messi seven goals Colombia Ghana 1-0 July 4 2026 Reuters completed results`, max 8 — returned OFC completed 3–2 AET/1–0, Reuters/GMA and AP; intermediate ESPN excluded for Colombia.
5. `England India second T20 Old Trafford July 4 2026 England win four wickets 190 191 series 1-0`, max 8 — BBC scorecard/report confirmed India 190–7, England 191–6, four wickets and 1–0 not series resolution.
6. `World Cup Golden Boot July 4 2026 Messi Mbappe both seven goals assists tiebreaker France Paraguay`, max 8 — AP/TSN confirmed both on seven; visible-July-5 Opta and updated-July-5 Sportstar excluded. No unverified current assist total was invented or used as decisive evidence.

## Reconciliation and final controls

All ten persisted prediction files were latest-wins merged before calculation. Accepted revisions above now supersede those exact priors; no unchanged forecast was resubmitted. `market.csv` and prediction JSON files remained read-only, so their static cells/files still represent pre-submission snapshots rather than today's accepted API responses. Literal accepted returns are the authoritative post-review reconciliation, with sums explicitly recorded. No `next_day`, native web, Git, `market.csv` edits or prediction-file edits were made.
