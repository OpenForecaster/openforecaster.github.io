# World Cup forecast update — 2026-06-25

Scope: only qids **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542**. Reviewed `market.csv`, the question resolution criteria, and `cohort-july-a.md` / `cohort-july-b.md`. News and local-corpus evidence were capped at **2026-06-25**. Local articles marked June 26 were not used even when their headlines referred back to the Germany–Ecuador match. No non-World-Cup work and no `next_day` call.

## Submission summary

**Changed and accepted:** 199448, 457239, 935518, 439898, 201629, 581542. The submission API confirmed every distribution below.

**Unchanged, not resubmitted:** 592683 (third-place playoff), 241292 (champion).

**Failures:** none.

All submitted forecasts contain at most five specific, real outcomes; none contains a placeholder. Listed probabilities sum to at most 1. Unlisted probability remains spread across other live candidates, including named players dropped from a top-five list solely to make room for Vinicius Junior—not a claim that those players are eliminated.

## Changed forecasts and branch/scoring reasoning

### 199448 — Boston quarterfinal winner

Submitted (sum **0.780**):

- Germany: **0.300 -> 0.285**
- France: **0.180 -> 0.205**
- Netherlands: **0.150 -> 0.170**
- Morocco: **0.065 -> 0.070**
- Norway: **new at 0.050**
- Brazil: **0.090 removed from this branch**

FIFA's official bracket sends Group C winner Brazil to **match 76**, then **match 91**, **Miami quarterfinal match 99**, and the **Atlanta semifinal**. Brazil therefore cannot win Boston quarterfinal match 97 unless the group result changes, which it now cannot. This is an out-of-branch correction, not a claim Brazil is eliminated.

Boston match 97 instead comprises match 89 (winner of matches 74/77) against match 90 (winner of matches 73/75). Germany is confirmed Group E winner into match 74. France/Norway contest Group I leadership into match 77, making Norway the useful emerging alternative to France. Morocco is now confirmed Group C runner-up into match 75 against the Group F winner, while Canada/South Africa contest match 73. France, Netherlands, and Morocco received some of Brazil's reallocated Boston mass. Germany's modest reduction reflects the 1–2 loss to Ecuador, not a bracket change: FIFA/reporting confirms Germany had already clinched Group E and still plays its last-32 match in Foxborough.

### 457239 — Kansas City quarterfinal winner

Submitted (sum **0.850**):

- Argentina: **0.430 -> 0.435**
- Colombia: **0.200 -> 0.215**
- Portugal: **0.170 -> 0.120**
- Switzerland: **new at 0.045**
- Uruguay: **0.030 -> 0.035**
- Canada: **0.020 removed from this branch**

Kansas City match 100 comprises match 95 (winners of matches 86/88) against match 96 (winners of matches 85/87). Argentina, as confirmed Group J winner, enters match 86; Uruguay remains a live possible Group H runner-up on that same side. The Group K winner enters match 87, while the Group B winner enters match 85.

Canada's confirmed second-place Group B finish puts it in **match 73**, which feeds **Boston**, not Kansas City. Switzerland's 2–1 win over Canada clinched Group B and the match-85/Kansas City branch, so Switzerland replaces Canada as the supported option. Portugal remains alive but only a Group K-winning outcome feeds match 87. A Portuguese runner-up finish would instead enter **match 83 -> match 93 -> Los Angeles quarterfinal 98**, feeding the first semifinal. That branch distinction reduces Portugal's Kansas City probability and raises it in qid 935518 below. Colombia retains more support as current Group K leader ahead of its match with Portugal.

### 935518 — first/Dallas semifinal winner

Submitted (sum **0.755**):

- France: **0.270 retained**
- Spain: **0.220 retained**
- Germany: **0.110 -> 0.095**
- Netherlands: **0.080 -> 0.085**
- Portugal: **0.070 -> 0.085**

This asks for the **semifinal winner**, not merely a semifinalist or quarterfinal winner. Dallas match 101 is fed by Boston quarterfinal 97 and Los Angeles quarterfinal 98. Portugal's allocation rises here specifically because its likely/live Group K runner-up branch leads to Los Angeles, unlike its Group K winner route to Kansas City. Germany's loss to Ecuador and Nico Schlotterbeck's reported tournament-ending ankle injury shave its semifinal-win probability, while the officially confirmed first-place Group E branch remains intact. France and Spain retain their prior estimates because their decisive group results had not yet occurred by the evidence cutoff.

### 439898 — Atlanta semifinal winner

Submitted (sum **0.705**):

- Argentina: **0.290 retained**
- England: **0.180 retained**
- Brazil: **0.100 -> 0.125**
- Portugal: **0.070 -> 0.060**
- Colombia: **0.045 -> 0.050**

Brazil's confirmed Group C victory fixes it into **match 76 -> match 91 -> Miami quarterfinal 99 -> Atlanta semifinal 102**. Its improved unbeaten group performance (including consecutive 3–0 wins) and a favourable opening opponent from Group F justify the increase; this is the counterpart to removing Brazil from Boston. This probability is for winning the semifinal/reaching the final, not simply appearing in Atlanta. Argentina remains the stronger candidate on the other quarter of this semifinal path, while Portugal is trimmed for its split Group K branch and Colombia edges up as current group leader.

### 201629 — Golden Boot

Submitted (sum **0.790**):

- Lionel Messi: **0.340 -> 0.325**
- Kylian Mbappe: **0.230 -> 0.205**
- Erling Haaland: **0.120 -> 0.115**
- Vinicius Junior: **new at 0.100**
- Deniz Undav: **0.040 -> 0.045**
- Harry Kane: **0.060 returned to unlisted field mass** to accommodate Vinicius within the five-outcome cap

Latest corroborated scoring table: **Messi 5; Mbappe, Haaland and Vinicius 4; Undav 3**. Vinicius scored twice against Scotland, has scored in all three Brazilian group games, and has one assist in the published table. Undav remains on three goals with two assists and did not add to his tally against Germany's Ecuador match. Kane remains live on two goals but no longer fits the explicit top five after Vinicius's emergence; he is not treated as eliminated.

The 2026-06-25 Sports Illustrated report says prediction markets moved Vinicius's Golden Boot probability from **3% to 7%**. The 10% submitted estimate keeps him below Mbappe and Haaland on team-depth/scoring-role considerations but above that single market quote because the scoring evidence and stronger Brazilian route warrant an upward revision from the prior unlisted estimate.

### 581542 — Golden Ball

Submitted (sum **0.740**):

- Lionel Messi: **0.320 -> 0.310**
- Kylian Mbappe: **0.170 -> 0.165**
- Lamine Yamal: **0.120 -> 0.115**
- Vinicius Junior: **new at 0.080**
- Harry Kane: **0.090 -> 0.070**
- Erling Haaland: **0.050 returned to unlisted field mass** to accommodate Vinicius within five outcomes

Unlike the Golden Boot, this is the tournament-wide best-player award. Vinicius's four goals, one assist, scoring in every group match, and starring role in Brazil's group-clinching win now support an explicit candidate, but his Golden Ball estimate remains lower than his Golden Boot estimate because final-team success and all-round tournament influence remain decisive. Haaland is still a live field candidate, not eliminated.

## Unchanged forecasts and reasons

### 592683 — third-place playoff winner

Retained, without resubmission: **Argentina 0.090, France 0.080, Spain 0.070, England 0.055, Portugal 0.045**.

No semifinalists or semifinal losers have been established. Brazil's improved group result and fixed Atlanta branch change its later-round path but do not yet provide sufficiently material evidence to replace any existing leading third-place candidate. The question requires reaching a semifinal, losing it, and then winning the Miami playoff; it should not inherit the same distribution as either a semifinal-winner or champion question.

### 241292 — champion

Retained, without resubmission: **Argentina 0.155, France 0.150, Spain 0.125, England 0.095, Portugal 0.067**.

No newer full Opta title table superseding the post-round-two model was found. That model, reported June 24, remains Argentina **15.46%**, France approximately **15.06%**, Spain **12.48%**, England **9.48%**, Portugal **6.71%**. The fresh June 25 market check did show Brazil rising from about **5.0% to 6.2% on Kalshi** and **4.5% to 5.5% on Polymarket**, while ranking it **seventh**, below both the existing top five and the Netherlands. Sports Illustrated listed the other current market leaders as France **20.3/19.4%**, Argentina **16.0/14.9%**, Spain **13.3/13.9%**, England **10.4/10.6%**, Portugal **8.6/7.7%**, and Netherlands **6.6/5.7%** (Kalshi/Polymarket respectively). These are useful calibration checks, not a replacement Opta simulation; the roughly one-point Brazil move alone does not materially reorder the submitted candidate set, so the existing forecast was not churned.

## Sources (all publication dates <= 2026-06-25)

1. **FIFA, official schedule/bracket, 2026-03-31**, matches 73–102 and QF/SF mappings: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/match-schedule-fixtures-results-teams-stadiums
2. **FIFA, Mexico 3–0 Czechia match report, 2026-06-25**, Mexico's nine-point, three-clean-sheet Group A win: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/czechia-mexico-match-report-highlights
3. **AP, 2026-06-25**, Brazil 3–0 Scotland; Brazil Group C winner, Morocco second; Vinicius reaches four goals: https://apnews.com/article/world-cup-scotland-brazil-score-4447ba4bd5642b7c0e2e2b5af6516538
4. **Al Jazeera/AFP, 2026-06-25**, Ecuador 2–1 Germany, Germany still Group E winner, Ecuador third and through; Undav scoreless as a substitute and Schlotterbeck injury: https://www.aljazeera.com/sports/2026/6/25/ecuador-edge-germany-2-1-to-squeeze-into-world-cup-last-32
5. **BBC, 2026-06-25**, Ivory Coast 2–0 Curacao and final Group E table; Ivory Coast second versus Group I runner-up: https://www.bbc.co.uk/sport/football/live/cy5vw7z101kt
6. **Sporting News, 2026-06-25**, live Golden Boot table, including goals and assists: https://www.sportingnews.com/us/soccer/news/world-cup-golden-boot-live-rankings-messi-mbappe-leaders/5d6a19c243ed9cd9a42304e6
7. **AP, 2026-06-25**, Vinicius profile and corroboration of four tournament goals: https://apnews.com/article/brazil-vinicius-junior-world-cup-e48e5e59115bc3921ad8d035cb412527
8. **R7/Jorge Nicola, 2026-06-25**, Brazil's Group C winner route through Miami/Atlanta and the conditional Group I/K crossover implications: https://esportes.r7.com/prisma/blog-do-nicola/caminho-do-brasil-no-mata-mata-se-desenha-tranquilo-mas-depende-de-resultado-da-franca-25062026/
9. **Sports Illustrated, 2026-06-25**, current Kalshi/Polymarket champion and Vinicius Golden Boot market movement: https://www.si.com/prediction-markets/brazil-trending-up-in-kalshi-world-cup-championship-market-01kvzjfej1z4
10. **Folha, 2026-06-24**, Opta's post-round-two Argentina/France/Spain/Brazil title probabilities: https://www1.folha.uol.com.br/esporte/2026/06/projecao-atualizada-coloca-argentina-como-favorita-ao-titulo-da-copa-do-mundo.shtml
11. **Rossiyskaya Gazeta, 2026-06-24**, fuller Opta post-round-two probabilities including England, Portugal, Germany, Norway, Brazil and Netherlands: https://rg.ru/2026/06/24/superkompiuter-nazval-favoritov-chm-2026-po-futbolu.html
