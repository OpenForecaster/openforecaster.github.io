# Sports forecast review — 2026-06-27

## Scope, cutoff and audit

Reviewed only **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 747581, 985440, 742225, 846335, 258607, 799550, 131869**. Read every assigned qid's full title, background, resolution criteria and current `my_prediction` in `market.csv`; used `predictions/2026-06-26.json` as the authoritative exact current revision file and the June 26 sports / June 25 World Cup notes for lineage. Evidence publications are capped at **2026-06-27**. No later publications or invented in-progress results were used.

**Submitted and accepted today (4): 457239, 258607, 799550, 747581.** The API returned each distribution verbatim. No unchanged forecast was resubmitted. Every submission has at most five real named outcomes and a total at most 1; remaining mass is deliberately unallocated to other live candidates, not a placeholder.

**Failures: none.** No `next_day` call and no edits to prediction files or `market.csv`.

## Accepted revisions

### 457239 — Kansas City quarterfinal winner

Accepted distribution, sum **0.830**:

```json
{"Argentina": 0.45, "Colombia": 0.215, "Portugal": 0.12, "Switzerland": 0.045}
```

- Argentina **0.435 -> 0.450**; Colombia **0.215**, Portugal **0.120**, Switzerland **0.045** retained.
- Uruguay **0.035 removed** after elimination. This is not merely a downgrade: Uruguay finished third in Group H with two points and no wins, so it cannot win Kansas City match 100.
- Spain beat Uruguay **1–0** (Alex Baena, 42nd minute) and Cape Verde drew Saudi Arabia **0–0**. Final Group H: **Spain 7 points, Cape Verde 3, Uruguay 2, Saudi Arabia 2**. Spain conceded no group goals.
- Cape Verde is now Group H runner-up and faces confirmed Group J winner Argentina in Miami on July 3. The Group H runner-up lies in Argentina's match-86 side feeding match 96 and Kansas City match 100. Cape Verde remains in unlisted field mass; it was not made an explicit top-four candidate merely to preserve a fixed outcome count.
- Spain instead plays the Group J runner-up (Austria or Algeria in the dated pre-match reporting) in Los Angeles on July 2, on the first/Dallas-semifinal path rather than Kansas City. Winning Group H avoids the immediate Argentina matchup.
- Colombia–Portugal had **not finished** in eligible June 27 coverage. Sporting News listed both Group K games for **19:30 ET Saturday**, with Colombia on six points and Portugal four: Colombia needs a draw to win the group; Portugal must win. Group J's Argentina–Jordan and Algeria–Austria were listed for **22:00 ET**, also not completed. No Group K winner, runner-up or Argentina score has been guessed.
- Argentina receives only a modest upgrade for the now-confirmed Cape Verde opponent. The rest of Uruguay's explicit mass remains with live unlisted possibilities. Portugal/Colombia allocations stay unchanged pending the actual Group K result.

### 258607 — Women's T20 World Cup champion

Accepted distribution, sum **0.960**:

```json
{"Australia": 0.4, "England": 0.36, "South Africa": 0.1, "India": 0.07, "West Indies": 0.03}
```

- England **0.320 -> 0.360**, Australia **0.420 -> 0.400**, West Indies **0.050 -> 0.030**; South Africa **0.100**, India **0.070** retained.
- England beat New Zealand by **nine wickets**: New Zealand 163/6; England 164/1 in 17.2 overs. Danni Wyatt-Hodge made **89 not out from 53**, Sophia Dunkley **49 not out**, and their unbroken stand was 128. England finished its group **five wins from five**, already top and hosting the semifinal at The Oval, where its women were reported unbeaten in 11 matches.
- West Indies first lost to previously winless Ireland by **six wickets**: West Indies 128/7; Ireland 129/4 in 18.1 overs. Orla Prendergast scored 63 from 44 and Cara Murray took 2/13. West Indies nevertheless advanced after England eliminated New Zealand later; it was not incorrectly zeroed.
- The champion revision balances England's unbeaten momentum against Australia's own **4–0, NRR 4.724** group position reported before its final group fixture. Australia was not penalized for a loss that did not occur. India and South Africa were both 3–1 in that dated table and retain their priors pending Sunday's decisive fixtures.

### 799550 — Women's T20 World Cup Player of the Tournament

Accepted distribution, sum **0.890**:

```json
{"Danni Wyatt-Hodge": 0.35, "Shafali Verma": 0.16, "Ellyse Perry": 0.14, "Shree Charani": 0.13, "Tazmin Brits": 0.11}
```

- Wyatt-Hodge **0.220 -> 0.350**; Shafali Verma **0.180 -> 0.160**, Ellyse Perry **0.150 -> 0.140**, Shree Charani **0.150 -> 0.130**, Tazmin Brits **0.120 -> 0.110**.
- Her 89 not out against New Zealand made her the tournament's leading scorer and broke **Beth Mooney's single-edition record of 259 runs (2020)**, as reported by BBC and ICC/Supersport. She had already made an unbeaten century in the opening game and now drives an unbeaten semifinalist.
- This is the **tournament-wide** award, not the New Zealand match award. The 13-point increase is material but does not make the award a foregone conclusion: up to two England knockout matches remain and other teams' decisive group fixtures are outstanding. Other live England/global candidates remain in the 0.110 unlisted field.

### 747581 — British Grand Prix winner

Accepted distribution, sum **0.945**:

```json
{"Andrea Kimi Antonelli": 0.5, "Lewis Hamilton": 0.19, "George Russell": 0.16, "Lando Norris": 0.055, "Max Verstappen": 0.04}
```

- Antonelli **0.560 -> 0.500**, Hamilton **0.170 -> 0.190**, Russell **0.120 -> 0.160**; Norris **0.055**, Verstappen **0.040** retained.
- Official Saturday Austrian qualifying: **Russell pole 1:06.113; Charles Leclerc 1:06.349; Hamilton 1:06.408; Antonelli 1:06.414; Verstappen 1:06.475; Norris sixth; Piastri seventh.** Russell's pole stood after officials distinguished the applicable single yellow from a double yellow.
- Verstappen crashed late in Q3. Antonelli unnecessarily aborted his last lap because he thought he saw double yellows, but he accepted he had been about a tenth slower than Russell to that point. Russell had also led FP3 after Antonelli topped FP1/FP2. This is real qualifying evidence of both Mercedes and Ferrari pace, not a forecast based on Friday practice alone.
- The forecast remains for **Silverstone on July 5**, not for awarding the British GP from Austrian qualifying. The Austrian race had **not** occurred by cutoff; official F1 listed it for **Sunday at 15:00 local**. No race result or Sunday timing has been invented.

## Reviewed no-ops — exact retained distributions, not resubmitted

| qid | Exact retained distribution | Why today's evidence does not justify a revision |
|---|---|---|
| 199448 | `{"France":0.325,"Germany":0.25,"Netherlands":0.17,"Morocco":0.075}` | Group H/K/J/L results or fixtures do not change Boston match 97's France/Germany/Netherlands/Morocco paths established June 25–26. |
| 935518 | `{"France":0.27,"Spain":0.22,"Germany":0.095,"Netherlands":0.085,"Portugal":0.085}` | Spain confirmed its expected Group H-winning first-semifinal branch, but won only 1–0 with 0.86 xG and remains less fluent than its reputation; Group K's Portugal/Colombia branch is unresolved. No gratuitous extra Spain/Portugal move. |
| 439898 | `{"Argentina":0.29,"England":0.18,"Brazil":0.125,"Portugal":0.06,"Colombia":0.05}` | Cape Verde is a favourable Argentina round-of-32 opponent, but Atlanta still requires further knockout wins; the modest Kansas City adjustment does not mechanically propagate. Group K/L are unresolved. |
| 592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | No semifinalists, semifinal losers or third-place playoff qualifiers exist yet. Group results are not playoff evidence. |
| 201629 | `{"Lionel Messi":0.305,"Kylian Mbappe":0.19,"Ousmane Dembele":0.12,"Erling Haaland":0.105,"Vinicius Junior":0.1}` | Baena's first tournament goal does not enter the leading race. Senegal's Ismaila Sarr reached three goals in a 5–0 win over Iraq; Pape Gueye scored twice off the bench. No top-five leader tally changed, and Argentina's match was still upcoming. |
| 241292 | `{"France":0.17,"Argentina":0.155,"Spain":0.125,"England":0.095,"Portugal":0.067}` | Group H confirms bracket/opponents but produces no new full tournament model or sufficiently material strength change to churn the title distribution before Group K/J/L finales. |
| 581542 | `{"Lionel Messi":0.3,"Kylian Mbappe":0.155,"Lamine Yamal":0.115,"Ousmane Dembele":0.09,"Vinicius Junior":0.08}` | Baena's goal and Spain's control do not create a new award favorite; no candidate-defining Group J game had completed. |
| 562262 | `{"India":0.58,"England":0.42}` | The second and last Ireland T20 is Sunday, before the five-match England series beginning Wednesday in current reporting. Today's post-match pieces repeat the already incorporated 34-run defeat and do not add a completed match/new injury. No double-counting. |
| 985440 | `{"Jannik Sinner":0.62,"Novak Djokovic":0.155,"Félix Auger-Aliassime":0.055,"Daniil Medvedev":0.045,"Alexander Zverev":0.015}` | No men's match or semifinal completed and no draw-path withdrawal. This remains the winner of the **first completed semifinal**, not generic finalist odds. |
| 742225 | `{"Jannik Sinner":0.59,"Novak Djokovic":0.11,"Alexander Zverev":0.1,"Taylor Fritz":0.05,"Ben Shelton":0.035}` | No completed main-draw match or material new withdrawal. Opening-day scheduling and Sinner's training comments do not overturn the draw-informed June 26 forecast. |
| 846335 | `{"Aryna Sabalenka":0.21,"Elena Rybakina":0.19,"Mirra Andreeva":0.145,"Iga Swiatek":0.14,"Coco Gauff":0.09}` | Qualifier names/opening-day order are now known but no main-draw match has been played. Raducanu cut practice short with the already known shin concern and rearranged media, but had not withdrawn; Sabalenka's possible third round is too indirect for an isolated tweak. |
| 131869 | `{"Abhishek Sharma":0.27,"Sanju Samson":0.22,"Ishan Kishan":0.19,"Shreyas Iyer":0.15,"Tilak Varma":0.1}` | The June 26 main update already replaced the obsolete Suryakumar branch with these candidates on the Ireland XI/form evidence. Today's reports add no second-Ireland XI or Zimbabwe squad. Ireland is not the July Zimbabwe series. |
| 846335 / 742225 / 985440 audit | Distributions above unchanged | No late wildcard substitution or official withdrawal was established. Wimbledon begins Monday; do not mistake qualifiers, practice or first-round scheduling for completed main-draw results. |

## Additional result and scoring checks

- **Senegal 5–0 Iraq (Group I)**, already reflected only as field context: Habib Diarra opened, Ismaila Sarr scored his third of the tournament, Pape Gueye scored two second-half long-range goals, and Iliman Ndiaye completed the scoring. Senegal finished third on three points/+2 and awaited third-place qualification; Iraq was eliminated.
- Current scoring-leader revision remains the June 26 table: **Messi 5; Mbappe, Vinicius, Dembele and Haaland 4**, with Undav/Sarr-type chasers in unlisted mass. No eligible June 27 result added goals to Messi or another listed leader because their fixtures remained upcoming.
- Wimbledon June 27 AP coverage says Sinner increased gym/court training after his Roland Garros illness and retained the scheduled opener against Miomir Kecmanovic. Reuters' official Monday order lists Sinner, Sabalenka and Djokovic on Centre; no semifinal-order conclusion can be drawn from Monday's opening-round order.

## Sources — all publication dates <= 2026-06-27

1. **AP, 2026-06-27**, Spain 1–0 Uruguay; Spain group winner and Uruguay eliminated: https://apnews.com/article/world-cup-spain-uruguay-score-224b559239ac80f15896d74c49a3880a
2. **AS, updated 2026-06-27**, complete Group H table/results and Spain/Cape Verde next opponents: https://en.as.com/soccer/world-cup/world-cup-2026-group-h-final-standings-results-and-teams-qualified-for-the-round-of-32-f202606-n/
3. **beIN, 2026-06-27**, Spain 1–0 match statistics, three clean sheets, Argentina-avoidance and Group J runner-up opponent: https://www.beinsports.com/en-us/soccer/fifa-world-cup-2026/articles/uruguay-0-1-spain-baena-seals-top-spot-in-group-h-and-eliminates-bielsa-s-side-2026-06-27
4. **Sporting News, 2026-06-27**, pre-match Group K standings, exact Saturday 19:30 ET schedule, qualification/bracket contingencies: https://www.sportingnews.com/us/soccer/news/colombia-portugal-scenarios-group-k-2026-world-cup-bracket/85406605d22a59261b5308b1
5. **FOX Sports, 2026-06-27**, Argentina confirmed Group J winner, Cape Verde opponent, Algeria/Austria scenarios and 22:00 ET fixtures: https://www.foxsports.com/stories/soccer/2026-world-cup-group-j-scenarios-standings-what-austria-algeria-need-advance
6. **AP, 2026-06-27**, last group-day fixtures and teams still to play, not completed results: https://apnews.com/article/world-cup-round-of-32-35a72baeef527fc815952f9b5997eb14
7. **Mint/AFP, 2026-06-27**, Senegal 5–0 Iraq scorers/tallies and same-day result roundup: https://www.livemint.com/sports/football-news/fifa-world-cup-2026-match-results-on-june-27-cabo-verde-secure-historic-knockouts-berth-france-rout-norway-11782524170105.html
8. **BBC, published 2026-06-27 21:49 BST**, England nine-wicket win, five-from-five group campaign, Wyatt-Hodge 89*, Dunkley 49*, WI qualification/NZ elimination context: https://www.bbc.co.uk/sport/cricket/articles/c3vy1e0l774o
9. **ICC via SuperSport, 2026-06-27**, Wyatt-Hodge breaks Mooney's 259-run tournament record: https://supersport.com/cricket/news/bf1c5a73-d22a-4f03-92f0-104f2a0d2ce5/champions-crushed-england-s-unbeaten-surge-knocks-new-zealand-out
10. **BBC, 2026-06-27**, West Indies 128/7, Ireland 129/4, Prendergast/Murray and qualification contingency: https://www.bbc.com/sport/cricket/articles/cx2vd5xgd51o
11. **AP, 2026-06-27**, Ireland's first Women's T20WC win and NZ/England/West Indies implications: https://apnews.com/article/women-t20-worldcup-ireland-westindies-newzealand-england-a352acc9e9a58cd1e814b59c89871039
12. **Wisden, 2026-06-27**, Australia/India/South Africa group records and Sri Lanka 152-chase context: https://www.wisden.com/cricket-news/womens-t20-world-cup-2026-points-table-updated-standings-and-net-run-rate-after-sri-lanka-edge-past-scotland-in-a-thriller
13. **Formula One official, 2026-06-27 15:17 UTC**, full Austrian qualifying result and confirmed Sunday 15:00 local race schedule: https://www.formula1.com/en/latest/article/russell-beats-leclerc-and-hamilton-to-austrian-gp-pole-after-dramatic-late-verstappen-crash.6oiA7Tyo3B89DFJNLWtG8P
14. **Formula One official, 2026-06-27 18:14 UTC**, yellow-flag ruling and Antonelli/Russell explanations; pole retained: https://www.formula1.com/en/latest/article/explained-why-did-russell-avoid-investigation-over-yellow-flags-and-hold-onto-austrian-gp-pole.2D2wVBwRawN6M2ISavcCiK
15. **BBC F1, 2026-06-27**, independent qualifying analysis and season context: https://www.bbc.com/sport/formula1/articles/cj6g99jr4gdo
16. **ICC, 2026-06-26**, official India–Ireland result/XI context and Sunday rematch; notes Abhishek 49 off 20 while other reputable score reports say 50, but this does not retroactively alter the already submitted question: https://www.icc-cricket.com/news/ireland-notch-historic-win-against-india-in-first-t20i
17. **ABC/AP, published 2026-06-27**, Sunday second Ireland T20, established India XI/Sooryavanshi context and pre-England schedule: https://www.abc.net.au/news/2026-06-27/t20-international-ireland-beats-india-in-historic-win/106850488
18. **News9, 2026-06-27**, second-Ireland preview, England series Wednesday and full touring squad; its expected-XI language is not treated as a selection announcement: https://www.news9live.com/sports/cricket-news/ind-vs-ire-2nd-t20i-what-india-must-improve-to-level-series-against-ireland-2984137
19. **AP, 2026-06-27**, Sinner training and Monday opener: https://apnews.com/article/wimbledon-jannik-sinner-22a60f4595e613eeec78712763ca483e
20. **Reuters/Straits Times, 2026-06-27**, official first-day Wimbledon order of play: https://www.straitstimes.com/sport/tennis/top-seeds-sinner-sabalenka-headline-wimbledons-opening-day
21. **BBC, 2026-06-27**, Raducanu curtailed practice but no withdrawal: https://www.bbc.com/sport/tennis/articles/cwylp9qjn9jo
22. **WTA, 2026-06-27**, final qualifier/debutant identities and first-round paths: https://www.wtatennis.com/news/4527596/wimbledon-2026s-grand-slam-debuts-grant-kostovic-gjorcheska-and-more

## Upcoming decisive evidence

1. **Immediate remaining June 27 World Cup slate:** obtain actual England/Panama and other Group L results, Colombia–Portugal and DR Congo–Uzbekistan (19:30 ET listing), and Argentina–Jordan / Algeria–Austria (22:00 ET listing). Re-evaluate Portugal/Colombia's exact Kansas City/Los Angeles/Atlanta branches only from completed results and FIFA bracket mapping; update Messi/other scorer totals from official cards.
2. **Women's T20 Sunday group finales:** confirm Australia/India/South Africa final positions and England's actual semifinal opponent, then reassess q258607/799550. England/West Indies are already through; New Zealand/Ireland/Scotland are not champion candidates now. The final remains July 5.
3. **India–Ireland second T20 Sunday June 28:** use the official XI and scorecard, not previews asserting likely selection. This precedes Wednesday's England–India opener. The separate Zimbabwe-series forecast also requires an officially selected Zimbabwe squad and begins July 23.
4. **Austrian GP Sunday June 28, 15:00 local (official schedule):** capture the actual race/reliability result before further Silverstone changes. Then prioritize Silverstone practice/qualifying for q747581; do not mislabel Austria as Britain.
5. **Wimbledon from Monday June 29:** completed main-draw results and any official withdrawal/lucky-loser substitution are relevant. Raducanu fitness/Sinner match performance are watch items, not resolved conditions. q985440 still needs the first semifinal's actual order and result; do not reuse men's champion probabilities.
