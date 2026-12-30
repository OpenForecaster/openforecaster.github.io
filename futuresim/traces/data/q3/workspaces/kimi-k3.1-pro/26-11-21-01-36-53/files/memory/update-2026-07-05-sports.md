# Independent sports review — evidence cutoff 2026-07-05

## Scope, priors and reconciliation

Reviewed only the 29 assigned qids: **199448,457239,935518,439898,592683,201629,241292,581542,562262,131869,985440,742225,846335,556116,897546,259947,988210,971366,668636,447470,594916,48458,475441,669987,607314,354508,805635,920782,179451**. Read `/agent/workspace/market.csv` row by row for full titles, backgrounds, criteria, resolution status and options: all 29 were unresolved (`is_resolved=False`) and had blank options (free-form named answers). Merged all 11 dated files `/agent/workspace/predictions/2026-06-24.json` through `2026-07-04.json`, latest per qid; did not rely on stale `market.csv.my_prediction`. Also read the completed July 4 sports handoff. Inputs, prediction records and scripts were not edited; no Git or `next_day` call.

**Final result: 11 forecasts revised and accepted — 556116,201629,581542,241292,439898,846335,985440,742225,607314,354508,805635. Submission failures: none. Eighteen forecasts retained without age-only resubmission.** Every accepted distribution has 1–5 genuine, finite, nonnegative named outcomes and total `<=1`. Residual mass is unallocated among other live outcomes; no synthetic “no trade” or “no event” answer was introduced. Explicitly **resolved and excluded q258607/q747581/q799550 were not submitted**. No parent-owned Michigan Senate/near-July questions were touched.

Null-safe isolated filtering of `/agent/workspace/articles/2026/07/05/articles.jsonl` using actual `date_publish <= 2026-07-05` independently reproduced **2,042 rows; 1,856 eligible; 186 future-dated excluded; 0 null publication dates**. Candidate ranking in `news-priority-2026-07-05.json` was triage only, never proof of completion.

**MCP usage: 10/10 narrowly targeted `search_news` calls**, each `max_results=10`, all `to_date=2026-07-05`: British GP/standings; Wimbledon completed R16; Golden Boot tiebreak; World Cup results/fixtures; MLB rosters/Ohtani; German MotoGP; England–India and Zimbabwe schedules; Eugene/Silesia; FIFA assists/own-goal clarification; Skubal trade destinations. No forecast search or submission used evidence after the cutoff.

## Accepted revisions: exact prior/new payloads and literal returns

### q556116 — second in F1 championship immediately after Belgian GP

Prior, sum **.975**: `{"George Russell":0.595,"Lewis Hamilton":0.245,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}`.

Accepted payload, sum **.995**, retaining only .005 for extraordinary unlisted standings changes:

```json
{"George Russell":0.77,"Lewis Hamilton":0.225}
```

Literal API return:

```json
{"result":"Prediction recorded for question 556116: {'George Russell': 0.77, 'Lewis Hamilton': 0.225}"}
```

Completed British GP classification: **Leclerc 1st/25, Russell 2nd/18, Hamilton 3rd/15, Norris 4th/12**. Antonelli was 16th after the wheel-shield problem/penalty and scored zero; his 1:31.777 fastest lap on lap 37 earned **no additional fastest-lap point**. Actual table after nine rounds: **Antonelli 179, Russell 154, Hamilton 147, Leclerc 108, Norris 97, Piastri 82, Verstappen 76**. Russell therefore leads Hamilton by seven rather than the four after the sprint. Repricing used the real cumulative points and remaining Belgian scoring scope, not a copy of Leclerc's Silverstone win. Ordinary remaining scoring cannot put Leclerc or Norris second, and Russell can at most tie Antonelli's 179 with a zero-score Antonelli; the old small Antonelli/Leclerc/Norris named routes were removed rather than mechanically preserving stale hierarchy. This is still the post-Belgium second-place question, not the completed British winner market.

Completed evidence, **July 5**: official Formula One report https://www.formula1.com/en/latest/article/leclerc-wins-dramatic-british-grand-prix-from-russell-and-hamilton-as-antonelli-suffers-issue.3bGl6laB38GIr1PfxJTNmY ; RaceFans full result/points table https://www.racefans.net/2026/07/05/2026-british-grand-prix-race-result-and-championship-points/ ; Reuters/Khaleej Times table and Antonelli no-score account https://www.khaleejtimes.com/sports/f1/leclerc-wins-british-gp-as-f1-leader-antonelli-fails-to-score ; Guardian/Irish Times completed podium https://www.irishtimes.com/sport/2026/07/05/leclerc-holds-off-russell-and-hamilton-to-win-chaotic-british-grand-prix-at-silverstone/ . The earlier July 4 sprint table was superseded, not blended with main-race points.

### q201629 — FIFA Golden Boot

Prior, sum **.925**: `{"Lionel Messi":0.34,"Kylian Mbappe":0.36,"Harry Kane":0.095,"Erling Haaland":0.08,"Mikel Oyarzabal":0.05}`.

Accepted payload, sum **.955**, residual **.045** for other live scorers:

```json
{"Kylian Mbappe":0.38,"Lionel Messi":0.29,"Erling Haaland":0.19,"Harry Kane":0.065,"Mikel Oyarzabal":0.03}
```

Literal API return:

```json
{"result":"Prediction recorded for question 201629: {'Kylian Mbappe': 0.38, 'Lionel Messi': 0.29, 'Erling Haaland': 0.19, 'Harry Kane': 0.065, 'Mikel Oyarzabal': 0.03}"}
```

Haaland's completed brace at **79 and 90 minutes** in Norway's 2–1 R16 win lifts him to seven goals. Current order supported by goal and FIFA Technical Study Group assist reporting is **Mbappe 7 goals/2 assists, Haaland 7/1, Messi 7/0**. FIFA's next discriminator is fewer minutes only if goals and assists remain equal; no minutes table was invented. Messi's apparent assist on Argentina's extra-time winner was removed when FIFA ruled it a Borges own goal. Mbappe receives the current tiebreak edge, Haaland is promoted materially as a genuine seven-goal underdog, and Messi is reduced rather than presumed to win from reputation.

Sources, **July 5**: AP completed scoring table (Mbappe, Messi and Haaland seven; Kane five) https://apnews.com/article/jonathan-david-united-states-fifa-world-cup-germany-soccer-1f55ce18629a2eb64268053723e8f783 ; NBC completed Norway–Brazil report/Haaland seven and one assist https://www.nbcsports.com/soccer/news/erling-haaland-stuns-with-two-late-goals-for-norway-vs-brazil-rising-up-world-cup-golden-boot-leaderboard ; Hindustan Times tiebreak and own-goal correction https://www.hindustantimes.com/sports/football/why-kylian-mbappe-leads-lionel-messi-in-fifa-world-cup-2026-golden-boot-race-despite-both-scoring-same-number-of-goals-101783232423701.html ; The Federal assists and fewer-minutes rule https://thefederal.com/category/sports/fifa-world-cup-2026-golden-boot-kylian-mbappe-scores-7-goals-equals-messi-but-ahead-assists-249135 . Times of India's earlier **July 5, 05:53 IST** table still gave Haaland five and internally showed a stale one-assist Messi after explaining the own-goal correction; it was not used for current totals: https://timesofindia.indiatimes.com/sports/football/fifa-world-cup/mbapp-takes-golden-boot-lead-over-messi-level-on-2026-world-cup-goals-and-just-one-behind-all-time-record/articleshow/132189430.cms .

### q581542 — FIFA Golden Ball

Prior, sum **.860**: `{"Lionel Messi":0.35,"Kylian Mbappe":0.245,"Ousmane Dembele":0.12,"Lamine Yamal":0.075,"Harry Kane":0.07}`.

Accepted payload, sum **.860**, residual **.140** including Kane and other live tournament-award candidates:

```json
{"Lionel Messi":0.33,"Kylian Mbappe":0.245,"Ousmane Dembele":0.12,"Lamine Yamal":0.075,"Erling Haaland":0.09}
```

Literal API return:

```json
{"result":"Prediction recorded for question 581542: {'Lionel Messi': 0.33, 'Kylian Mbappe': 0.245, 'Ousmane Dembele': 0.12, 'Lamine Yamal': 0.075, 'Erling Haaland': 0.09}"}
```

Haaland enters at .09, deliberately well below his .19 Golden Boot probability. Two decisive goals in a completed R16 upset establish overall-tournament candidacy, but this market is the **official World Cup Golden Ball**, not the scoring award, a match award or a Norway winner forecast. Messi receives only a modest reduction and Dembele/Yamal remain distinct all-round candidates. Completed evidence is the same Norway/AP scoring set above; no final, semifinal or official tournament award announcement was assumed.

### q241292 — men's World Cup champion

Prior, sum **.758**: `{"France":0.245,"Argentina":0.16,"Spain":0.17,"England":0.102,"Brazil":0.081}`.

Accepted payload, sum **.730**, residual **.270** for other live countries:

```json
{"France":0.255,"Argentina":0.16,"Spain":0.17,"England":0.1,"Norway":0.045}
```

Literal API return:

```json
{"result":"Prediction recorded for question 241292: {'France': 0.255, 'Argentina': 0.16, 'Spain': 0.17, 'England': 0.1, 'Norway': 0.045}"}
```

**Brazil is eliminated and removed.** Norway completed a **2–1** win (Haaland 79 and 90; Neymar stoppage-time consolation penalty) and now faces Mexico or England in Miami on July 11. Norway is lifted from field mass into the named list without turning one upset into favorite status. France receives a modest field-adjustment rise; Argentina, Spain and the still-unplayed England route were not revised by results they have not played.

Completed result sources, **July 5**: Al Jazeera https://www.aljazeera.com/sports/2026/7/5/haaland-scores-twice-as-norway-stun-brazil-2-1-in-world-cup-2026-last-16 ; Irish Times https://www.irishtimes.com/sport/soccer/2026/07/05/norway-into-quarter-finals-as-nyland-keeps-brazil-at-bay-and-haaland-delivers-killer-blows/ . Fixture status, not scores: USA Today schedule/live hub https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/05/world-cup-games-live-scores-updates-brazil-norway-england-mexico/90808614007/ and Al Jazeera bracket/schedule https://www.aljazeera.com/sports/2026/7/5/fifa-world-cup-round-of-16-bracket-schedule-predictions-latest-news .

### q439898 — Atlanta World Cup semifinal winner

Prior, sum **.785**: `{"Argentina":0.3,"England":0.185,"Brazil":0.155,"Colombia":0.08,"Norway":0.065}`.

Accepted payload, sum **.785**, residual **.215** for Egypt, Mexico and other live route uncertainty:

```json
{"Argentina":0.31,"England":0.185,"Norway":0.15,"Colombia":0.08,"Switzerland":0.06}
```

Literal API return:

```json
{"result":"Prediction recorded for question 439898: {'Argentina': 0.31, 'England': 0.185, 'Norway': 0.15, 'Colombia': 0.08, 'Switzerland': 0.06}"}
```

Brazil's zero is applied specifically to the Atlanta route. Norway doubles-plus its probability after reaching the quarterfinal; Switzerland enters because its July 7 match against Colombia feeds Kansas City/Atlanta. England remains pending against Mexico and was not advanced; Argentina–Egypt and Switzerland–Colombia were not treated as completed. Sources are the completed Norway and bracket/schedule reports above. No third-place or title probability was blindly substituted for this match's semifinal-winner criterion.

### q846335 — Wimbledon women's champion

Prior, sum **.620**: `{"Aryna Sabalenka":0.285,"Coco Gauff":0.095,"Naomi Osaka":0.085,"Madison Keys":0.085,"Jasmine Paolini":0.07}`.

Accepted payload, sum **.630**, residual **.370** for Muchova, Eala, Noskova, Kostyuk, Mertens, Bouzkova/Krueger and other live players:

```json
{"Naomi Osaka":0.225,"Jessica Pegula":0.13,"Coco Gauff":0.12,"Madison Keys":0.085,"Jasmine Paolini":0.07}
```

Literal API return:

```json
{"result":"Prediction recorded for question 846335: {'Naomi Osaka': 0.225, 'Jessica Pegula': 0.13, 'Coco Gauff': 0.12, 'Madison Keys': 0.085, 'Jasmine Paolini': 0.07}"}
```

**Sabalenka is removed: Osaka beat her 6–2, 7–6(2).** Osaka now plays Muchova, who beat Krejcikova 7–5, 5–7, 6–3. Pegula completed a 4–6, 6–3, 6–1 win over Jovic; Gauff beat Bencic 4–6, 6–3, 6–4. Pegula and Gauff therefore meet in the other completed Sunday quarterfinal. Osaka receives the main opened-draw uplift, Pegula is promoted from field mass, and Gauff rises moderately rather than being handed the title.

Completed sources, **July 5**: Osaka–Sabalenka https://www.khaleejtimes.com/sports/tennis/osaka-topples-sabalenka-to-blow-wimbledon-draw-wide-open ; Muchova–Krejcikova https://www.straitstimes.com/sport/tennis/muchova-beats-compatriot-krejcikova-to-reach-wimbledon-quarter-final ; official WTA Gauff–Bencic report https://www.wtatennis.com/news/4531103/quarterfinals-at-last-gauff-edges-bencic-to-break-new-ground-at-wimbledon . Monday fixtures **Paolini–Eala, Keys–Noskova, Krueger–Kostyuk and Bouzkova–Mertens remain unfinished**; Keys/Paolini were deliberately retained rather than upgraded from previews. Schedule, **July 5**: https://www.straitstimes.com/sport/tennis/fast-rising-eala-takes-on-paolini-at-wimbledon-fritz-faces-bublik-test .

### q985440 — first Wimbledon men's singles finalist

Prior, sum **.920**: `{"Jannik Sinner":0.63,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.07,"Alexander Zverev":0.03}`.

Accepted payload, sum **.935**, residual **.065** including Struff and other live players:

```json
{"Jannik Sinner":0.655,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.06,"Alexander Zverev":0.03}
```

Literal API return:

```json
{"result":"Prediction recorded for question 985440: {'Jannik Sinner': 0.655, 'Novak Djokovic': 0.19, 'Félix Auger-Aliassime': 0.06, 'Alexander Zverev': 0.03}"}
```

Sinner beat Mochizuki **6–3, 7–6(0), 6–3** and next faces Struff. Djokovic beat Safiullin **7–6(6), 6–3, 3–6, 6–3**; Auger-Aliassime needed five sets to beat Davidovich Fokina **6–7(4), 7–6(6), 6–3, 6–7(2), 6–1** and faces Djokovic. Sinner's clean straight-set route receives a modest first-finalist uplift; FAA falls after the long match, while Monday's Zverev match is not treated as complete. This remains the **winner of the first semifinal actually completed**, not simply the title favorite.

Sources, **July 5**: completed men's results/Sinner next opponent https://www.tennismajors.com/wimbledon-news/a-serving-masterclass-carries-sinner-past-mochizuki-and-into-the-quarterfinals-855260.html ; Djokovic result https://www.irishtimes.com/sport/tennis/2026/07/05/novak-djokovic-breaks-wimbledon-record-with-win-over-safiullin-to-reach-quarter-finals/ . **Dimitrov–Fery, De Minaur–Cobolli, Fritz–Bublik and Zverev–Lehecka remain Monday fixtures** per the Straits Times schedule above. No semifinal result or semifinal order was invented.

### q742225 — Wimbledon men's singles champion

Prior, sum **.980**: `{"Jannik Sinner":0.585,"Novak Djokovic":0.14,"Alexander Zverev":0.145,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.035}`.

Accepted payload, sum **.985**, residual **.015** for other live title contenders:

```json
{"Jannik Sinner":0.6,"Novak Djokovic":0.14,"Alexander Zverev":0.145,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.025}
```

Literal API return:

```json
{"result":"Prediction recorded for question 742225: {'Jannik Sinner': 0.6, 'Novak Djokovic': 0.14, 'Alexander Zverev': 0.145, 'Taylor Fritz': 0.075, 'Félix Auger-Aliassime': 0.025}"}
```

Sinner rises only to .60 after his completed straight-set R16 win; FAA is reduced after five sets but remains live against Djokovic. Djokovic, Fritz and Zverev were not changed in lockstep with first-finalist pricing: Fritz and Zverev still have Monday R16 fixtures, and reaching the first final is a different criterion from winning the championship. Sources and completed-versus-Monday exclusions are the same as q985440.

### q607314 — MLB All-Star Game MVP

Prior, sum **.510**: `{"Shohei Ohtani":0.15,"Kyle Schwarber":0.13,"Yordan Alvarez":0.1,"Byron Buxton":0.07,"Bobby Witt Jr.":0.06}`.

Accepted payload, sum **.530**, residual **.470** for the many other selected All-Stars:

```json
{"Kyle Schwarber":0.14,"Shohei Ohtani":0.13,"Yordan Alvarez":0.12,"Byron Buxton":0.075,"Bobby Witt Jr.":0.065}
```

Literal API return:

```json
{"result":"Prediction recorded for question 607314: {'Kyle Schwarber': 0.14, 'Shohei Ohtani': 0.13, 'Yordan Alvarez': 0.12, 'Byron Buxton': 0.075, 'Bobby Witt Jr.': 0.065}"}
```

Full July 14 rosters verify all five as real candidates: Ohtani is NL starting DH/overall leading vote-getter, Schwarber NL reserve DH and MLB's 30-HR leader, Alvarez AL starting DH (.319/27 HR/1.055 OPS in cited reporting), Buxton an AL starting OF, and Witt AL starting SS. Ohtani's right-biceps issue makes pitching unlikely but he remains penciled in at DH; the issue was described as precautionary, not withdrawal. Aaron Judge is out with a rib injury and Guerrero declined because of back discomfort. These eligibility/form updates modestly rebalance the named hitters; **no roster selection is an MVP result**, and large single-game field mass remains.

Roster sources: CBS full rosters, **July 4/5** https://www.cbssports.com/mlb/news/2026-mlb-all-star-game-rosters-unveiled/ ; local CBS roster account, **July 5** https://www.cbsnews.com/losangeles/news/5-dodgers-including-ohtani-and-freeman-named-to-all-star-game-angels-mike-trout-selected-for-12th-time/ ; Phillies roster/form, **July 5** https://www.cbsnews.com/philadelphia/news/philadelphia-phillies-brandon-marsh-all-star-game-harper-schwarber/ . Ohtani medical/DH sources: AP, **July 4** https://apnews.com/article/shohei-ohtani-dodgers-allstar-game-2a44c07330fdd623f7643582e39418bb ; local CBS, **July 5** https://www.cbsnews.com/losangeles/news/shohei-ohtani-unlikely-to-pitch-in-the-all-star-game-after-the-dodgers-adjust-his-schedule/ .

### q354508 — women's 100m at Silesia Diamond League

Prior, sum **.940**: `{"Melissa Jefferson-Wooden":0.5,"Julien Alfred":0.38,"Ewa Swoboda":0.06}`.

Accepted payload, sum **.960**, residual **.040** for other athletes:

```json
{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}
```

Literal API return:

```json
{"result":"Prediction recorded for question 354508: {'Melissa Jefferson-Wooden': 0.52, 'Julien Alfred': 0.38, 'Ewa Swoboda': 0.06}"}
```

On **July 4**, Jefferson-Wooden beat Richardson by .01 in Eugene; both were credited with 10.78, Hodge third in 10.80. Reuters/APA report published **July 5**: https://www.straitstimes.com/sport/jefferson-wooden-edges-richardson-in-100m-in-eugene . This is **Prefontaine Classic form, not the August 23 Silesia race and not a Silesia result**. Jefferson-Wooden receives only +.02 from residual mass; Alfred was not in the cited Eugene result and is not penalized for absence. No season-champion criterion was substituted.

### q805635 — conditional Tarik Skubal acquiring team

Prior, sum **.950**: `{"Atlanta Braves":0.28,"Los Angeles Dodgers":0.23,"New York Yankees":0.18,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}`.

Accepted payload, sum **.930**, residual **.070** for Rays, Cubs and other acquirers:

```json
{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}
```

Literal API return:

```json
{"result":"Prediction recorded for question 805635: {'Atlanta Braves': 0.33, 'Los Angeles Dodgers': 0.24, 'New York Yankees': 0.1, 'Milwaukee Brewers': 0.14, 'Toronto Blue Jays': 0.12}"}
```

Fox's trade-deadline primer identifies Detroit as a seller, Atlanta's Skubal interest/Casey Mize fallback, Dodgers' matching farm-system capacity, and the Yankees' Skubal interest: **July 2** https://www.foxsports.com/stories/mlb/2026-mlb-trade-deadline-primer-tarik-skubal . Yardbarker's cited report says Yankees personnel doubt they will land him and highlights predictions of Atlanta plus more projected payroll room: **July 1** https://www.yardbarker.com/mlb/articles/cross_one_al_east_team_off_the_potential_destinations_for_tarik_skubal/s1_13132_44015341 . Atlanta rises and New York falls, while Dodgers/Brewers remain credible. **No trade has completed.** The question is void if Skubal stays, so no “Detroit/no trade” outcome was added to a conditional acquiring-team distribution.

## Retained forecasts and next material triggers

The following 18 exact effective priors were retained; no unchanged forecast was submitted merely for age.

| qid | Exact retained distribution | Why retained / next material trigger |
|---|---|---|
| **199448** | `{"France":0.68,"Morocco":0.32}` | Boston is already the completed **France–Morocco QF matchup**, not a July 9 result. Next: official completed QF including shootout if needed. |
| **457239** | `{"Argentina":0.55,"Colombia":0.21,"Switzerland":0.15,"Egypt":0.09}` | Argentina–Egypt and Switzerland–Colombia are **July 7**, not completed. Next: those R16 final scores, then the July 11 Kansas City QF result. Fans' videos/previews are not Argentina wins. |
| **935518** | `{"France":0.4,"Spain":0.25,"Portugal":0.09,"Morocco":0.08}` | No new completed result on the specific Boston/Los Angeles-to-Dallas first-semifinal route. Next: Portugal–Spain and USA–Belgium completed R16, the relevant QFs, then July 14 semifinal. |
| **592683** | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | Semifinal losers/third-place participants remain unidentified. Brazil's R16 exit alone does not identify third-place teams. Next: completed July 14/15 semifinals and the July 18 playoff. |
| **562262** | `{"England":0.8,"India":0.2}` | England leads 1–0 after one washout and one completed victory; **third T20 is Tuesday July 7 at TrentBridge**, not a July 5 result. Next: official completed July 7/third-match result or unassailable series lead. Schedule source: https://news.abplive.com/sports/cricket/ind-vs-eng-3rd-t20i-match-date-time-venue-shreyas-iyer-india-must-win-clash-1854619 |
| **131869** | `{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}` | Separate **first Indian fifty against Zimbabwe**, not the England series. No Zimbabwe scorecard/fifty exists. Next: official Zimbabwe-series XI and completed India innings/fifty. |
| **897546** | `{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.13,"Fabio Di Giannantonio":0.05}` | July 3 German-event preview adds injury history/form but no new race or decisive fresh setback: Martin 193, Bezzecchi 186, Di Giannantonio 177, Ogura 168, Márquez 153; Bezzecchi has three pointless Sundays and Márquez reported on recovery after arm surgery. Next: fresh German medical/entry, practice/qualifying and July 12 main-race classification. Preview: https://www.motorcycles.news/en/motogp-sachsenring-2026-injured-riders/ . Crutchlow replacing Zarco does not change the leading named list. |
| **259947** | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | August 9 **British MotoGP main race** is distinct from German preview and from Silverstone F1. Next: Silverstone MotoGP entry/medical/practice and official main-race result; no mechanical transfer of Sachsenring/F1 form. |
| **988210** | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | No material ECB permanent successor announcement. Pakistan's appointment of Babar is unrelated. Next: official ECB permanent Test-head-coach announcement or substantive new shortlist. |
| **971366** | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | Most England wickets in Pakistan's first innings of the September third Test remains far-dated; no official England XI/innings scorecard exists. Next: third-Test selection and that completed innings. T20/Pakistan captain news is not a result. |
| **668636** | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | Italian GP September 6 has no new venue-specific result. Next: later completed form materially tied to Monza, entry/medical, own qualifying/main race. Do not copy Silverstone automatically. |
| **447470** | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | Azerbaijan GP September 26 unchanged; no Baku result. Next: material later-form/reliability/entry news or Baku official classification, not an automatic Silverstone rollover. |
| **594916** | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | Hungarian main GP July 26 unchanged despite British podium; Belgium and Hungary still intervene. Next: material Spa/Hungary reliability, entry/medical or Hungary's own qualifying/main-race evidence. |
| **48458** | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | September 13 Spanish GP has no new venue result. Next: own entry/medical, sufficiently material completed form, own qualifying/main race. |
| **475441** | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | This is **Hungarian final practice July 25**, not main-race winner or Silverstone fastest lap. Next: official Budapest FP3 classification or material entry/practice news. |
| **669987** | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | Dutch GP August 23 unchanged; no Zandvoort main-race result. Next: own venue/reliability/medical and official classification, not mechanically inheriting Silverstone. |
| **920782** | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | Official Babar Test captaincy change was checked against the exact criterion: this asks the **second Test final result**, and Draw is valid. Babar's prior 20 Tests/10 wins versus Masood's 16/12 defeats is offset by Pakistan omissions of Shaheen, Hasan and Naseem plus an inexperienced pace group; mixed leadership/personnel evidence did not justify a winner switch. Next: official XIs/first-Test completed performance, intervening injuries, and final Queen's Park result. July 5 sources: Reuters https://www.straitstimes.com/sport/pakistan-replace-masood-with-babar-as-test-captain-ahead-of-west-indies-england-series and squad report https://www.khaleejtimes.com/sports/cricket/babar-to-captain-pakistan-on-west-indies-and-england-test-tours . |
| **179451** | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | First WI five-wicket haul in the **opening Tarouba Test**, not Pakistan captaincy, the second Test or T20 cricket. No completed WI innings/five-for exists. Next: official bowling XI and completed innings scorecard containing the first five-wicket haul. |

## Explicit result-versus-live/schedule exclusions

- **Mexico–England remained a July 5 local-evening/00:00 GMT Monday fixture; Portugal–Spain July 6; USA–Belgium July 6 local/00:00 GMT into Tuesday; Argentina–Egypt July 7 16:00 GMT; Switzerland–Colombia July 7 20:00 GMT.** No score, advancement or title probability was inferred from those live pages/previews. Norway–Brazil alone was a completed new R16 result.
- Wimbledon Monday women's/men's fixtures are listed in their sections and were not converted into results. The live pages and intermediate states were not accepted over the final completed match reports.
- A CNN Indonesia item carried a visible **July 6, 05:39 WIB** timestamp despite July 5 tool metadata and was excluded. Visible time was checked in addition to metadata.
- The July 3 MotoGP medical/feature report is context, not a German race result; no results were assigned to August British MotoGP. Likewise later F1 winner/practice markets do not inherit Silverstone automatically.
- All-Star roster selection and Ohtani's no-pitch likelihood are not game/MVP results. Eugene is not Silesia. Trade reporting is not a completed Skubal trade. Pakistan's captain change is not the second Test or a first five-wicket haul. England–India third T20 is July 7, and Zimbabwe-series fifties were not borrowed from a different series.
- Exact one-to-five-outcome validation was run immediately before submissions; prohibited q258607/q747581/q799550 were absent. All 11 literal returns above record success, and no unchanged distributions were resubmitted.
