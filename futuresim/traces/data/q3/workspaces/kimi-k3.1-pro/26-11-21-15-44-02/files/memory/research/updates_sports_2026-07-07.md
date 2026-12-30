# Sports research delta — 2026-07-07

## Scope and forecast convention

- **Evidence cutoff: 2026-07-07.** All searches used the local clean article index with explicit July 6–7 or July 7-only bounds. No future-dated or undated item was used, no native web search was used, and no MCP search was necessary. Completed reports were distinguished from live pages, schedules, ongoing matches and previews.
- Baseline: `/agent/workspace/memory/submissions_2026-07-07.json` and the exact criteria in `/agent/workspace/memory/questions.json`. This delta contains **11 active-qid updates**. It does not submit forecasts, advance the day, modify the registry, or alter an earlier-dated research file.
- Probabilities are absolute and each displayed set contains one to five named outcomes. A residual is not a fabricated extra outcome. Team eliminations remove those teams from team markets, but elimination alone does not make a player ineligible for an individual tournament award.
- No World Cup quarterfinal and no Wimbledon singles semifinal was treated as completed. In particular, Argentina–Switzerland, France–Morocco, Spain–Belgium and England–Norway are quarterfinal routes, not results.

## Material updates

### q562262 — England–India T20 series winner

| Outcome | Current | Proposed |
|---|---:|---:|
| England | 0.750 | **0.960** |
| India | 0.085 | **eliminated as series winner** |
| Drawn-series residual | 0.165 | **0.040 retained as explicit residual** |

[Khaleej Times, July 7](https://www.khaleejtimes.com/sports/cricket/india-blown-away-by-england-pace-attack-in-third-t20i) reports England's completed **125-run third-T20 victory**, a **2-0 lead with two matches to play**, and identifies the series as five matches. England made 201-7 and India 76. India can now win only the remaining two games and reach 2-2; it cannot win the series. This is not a premature forecast based on a preview or a 2-0 lead with three games still available.

**Parent validation adjustment:** India losing the possibility of an outright series win does not itself make an eventual 2-2 draw an England victory. The report says India can no longer win, not explicitly that England has clinched. England is therefore **0.960**, retaining a 0.040 residual for a drawn series, rather than 1.000. A later explicit clinch or completion can remove that residual. Journalism's use of “cannot be caught” should not be substituted for the literal series-winner criterion.

### q457239 — Kansas City World Cup quarterfinal

| Outcome | Current | Proposed |
|---|---:|---:|
| Argentina | 0.480 | **0.620** |
| Switzerland | 0.200 | **0.380** |
| Colombia | 0.240 | **eliminated** |
| Egypt | 0.080 | **eliminated** |

Argentina beat Egypt **3-2**, and Switzerland beat Colombia **4-3 on penalties after 0-0**, so the quarterfinal is now exactly **Argentina–Switzerland**. These are the only two possible winners and the proposed set sums to **1.000**.

Evidence: [Argentina match report, Khaleej Times, July 7](https://www.khaleejtimes.com/sports/fifa-world-cup/argentina-beat-egypt-3-2-to-reach-world-cup-quarter-finals); [Switzerland match report, Al Jazeera, July 7](https://www.aljazeera.com/sports/2026/7/7/switzerland-face-argentina-in-world-cup-quarterfinal-after-beating-colombia). The 0.62/0.38 forecast is a fresh direct-match assessment, not mechanical renormalization of the superseded four-country forecast.

### q935518 — First/Dallas World Cup semifinal winner

| Outcome | Current | Proposed |
|---|---:|---:|
| France | 0.370 | **0.375** |
| Spain | 0.350 | **0.360** |
| Morocco | 0.125 | **0.135** |
| Belgium | 0.085 | **0.130** |
| United States | 0.070 | **eliminated** |

[Al Jazeera's completed report, July 7](https://www.aljazeera.com/sports/2026/7/7/usa-cant-make-most-of-balogun-reprieve-as-belgium-set-up-spain-quaterfinal) records Belgium's **4-1** win and confirms **Spain–Belgium** in the quarterfinal. The [July 6 quarterfinal schedule](https://www.aljazeera.com/sports/2026/7/6/which-teams-are-in-the-world-cup-quarterfinals-and-whats-the-schedule) retains France–Morocco as the other Dallas feeder. The only four possible Dallas winners are therefore France, Morocco, Spain and Belgium. The proposed exhaustive set sums to **1.000**. No France–Morocco or Spain–Belgium result is assumed.

### q439898 — Atlanta World Cup semifinal winner

| Outcome | Current | Proposed |
|---|---:|---:|
| Argentina | 0.270 | **0.320** |
| England | 0.270 | **0.290** |
| Norway | 0.190 | **0.200** |
| Switzerland | 0.110 | **0.190** |
| Colombia | 0.120 | **eliminated** |
| Egypt | 0.040 residual | **eliminated** |

Argentina and Switzerland now form the confirmed Kansas City feeder; England–Norway remains the other unplayed feeder. The same [Argentina](https://www.khaleejtimes.com/sports/fifa-world-cup/argentina-beat-egypt-3-2-to-reach-world-cup-quarter-finals) and [Switzerland](https://www.aljazeera.com/sports/2026/7/7/switzerland-face-argentina-in-world-cup-quarterfinal-after-beating-colombia) reports, both July 7, establish those actual advancements. The four-country proposed set is exhaustive and sums to **1.000**. Required bounds hold: **Argentina 0.32 <= 0.62** and **Switzerland 0.19 <= 0.38** for the preceding Kansas City quarterfinal.

### q241292 — World Cup champion

| Outcome | Current | Proposed |
|---|---:|---:|
| France | 0.270 | **0.270** |
| Argentina | 0.180 | **0.200** |
| Spain | 0.200 | **0.200** |
| England | 0.150 | **0.150** |
| Belgium | residual | **0.050** |
| Norway | 0.075 | omitted, still live |

Argentina, Belgium and Switzerland advanced through verified wins; the USA, Egypt and Colombia are eliminated from this team question. Argentina gains modestly rather than dramatically after requiring three goals from the 79th minute onward. Belgium's 4-1 win supports a named title share. Sources are the July 7 completed [Argentina](https://www.khaleejtimes.com/sports/fifa-world-cup/argentina-beat-egypt-3-2-to-reach-world-cup-quarter-finals), [Belgium](https://www.aljazeera.com/sports/2026/7/7/usa-cant-make-most-of-balogun-reprieve-as-belgium-set-up-spain-quaterfinal) and [Switzerland](https://www.aljazeera.com/sports/2026/7/7/switzerland-face-argentina-in-world-cup-quarterfinal-after-beating-colombia) reports.

The five displayed probabilities sum to **0.870**. The **0.130 residual contains only Morocco, Norway and Switzerland**, the other live teams. For audit purposes only, it is internally understood as **Morocco 0.035 + Norway 0.075 + Switzerland 0.020 = 0.130**; those are not additional JSON outcomes.

### q592683 — World Cup third-place playoff winner

| Outcome | Current | Proposed |
|---|---:|---:|
| France | 0.075 | **0.075** |
| Argentina | 0.055 | **0.075** |
| Spain | 0.070 | **0.070** |
| England | 0.075 | **0.075** |
| Norway | 0.065 | **0.065** |

Argentina gains a clear route to a possible semifinal loss and third-place match after reaching the quarterfinal. The USA, Egypt and Colombia cannot win this team market. No semifinal loser or third-place participant is known. The five-name total is **0.360**; the **0.640 residual is restricted to Morocco, Belgium and Switzerland** under the five-name cap, not split into pretend playoff-match probabilities. Evidence is the same three completed July 7 reports cited for q241292.

### q201629 — Golden Boot

| Outcome | Current | Proposed | Established goals / assists |
|---|---:|---:|---:|
| Lionel Messi | 0.265 | **0.360** | **8 goals**; 7/0 entering July 7 |
| Kylian Mbappe | 0.260 | **0.240** | 7 / 2 |
| Erling Haaland | 0.240 | **0.200** | 7 / 0 |
| Harry Kane | 0.180 | **0.155** | 6 / 1 |
| Mikel Oyarzabal | 0.035 | **0.025** | 4 / 1 |

[Argentina's July 7 report](https://www.khaleejtimes.com/sports/fifa-world-cup/argentina-beat-egypt-3-2-to-reach-world-cup-quarter-finals) explicitly identifies Messi's equalizer as his **eighth tournament goal**. The [July 6 scoring table](https://www.aljazeera.com/sports/2026/7/6/who-is-leading-the-race-for-the-fifa-world-cup-2026-golden-boot-award) listed **Mbappe 7 goals/2 assists, Messi 7/0, Haaland 7/0, Kane 6/1, Dembele 4/2 and Oyarzabal 4/1**. Messi now leads outright by one goal. His missed penalty does not reduce the count. No complete post-match assist table is available, so no new cumulative assists are inferred; the Argentina report does credit Lautaro Martinez with the cross for the winning goal.

[Belgium's July 7 report](https://www.aljazeera.com/sports/2026/7/7/usa-cant-make-most-of-balogun-reprieve-as-belgium-set-up-spain-quaterfinal) establishes two goals from De Ketelaere; [AP's July 7 account](https://www.koreatimes.co.kr/sports/20260707/belgium-beats-us-4-1-to-reach-world-cup-quarterfinals-taking-advantage-of-defensive-lapses) additionally credits him with an assist. Neither available item supplies his cumulative tournament goal total, so no total is invented here. Team elimination is not automatic elimination from an individual scoring award. The displayed sum is **0.980**, leaving **0.020** for other eligible scorers.

### q581542 — Golden Ball

| Outcome | Current | Proposed |
|---|---:|---:|
| Lionel Messi | 0.220 | **0.280** |
| Kylian Mbappe | 0.280 | **0.270** |
| Jude Bellingham | 0.100 | **0.100** |
| Harry Kane | 0.120 | **0.120** |
| Erling Haaland | 0.110 | **0.105** |

Messi's eighth goal and Argentina's late comeback materially strengthen his tournament-wide case, as documented by the [July 7 completed match report](https://www.khaleejtimes.com/sports/fifa-world-cup/argentina-beat-egypt-3-2-to-reach-world-cup-quarter-finals). De Ketelaere's brace and assist in Belgium's win support Belgium's remaining candidate pool, but not an automatic top-five promotion or award result. This is not a copy of either team advancement or the Golden Boot table. Players are not ruled ineligible simply because their countries are eliminated. Olise, Yamal and other eligible players remain in the **0.125 residual**; no official shortlist or winner is assumed.

### q846335 — Wimbledon women's champion

| Outcome | Current | Proposed |
|---|---:|---:|
| Karolina Muchova | 0.115 | **0.260** |
| Coco Gauff | 0.085 | **0.240** |
| Jasmine Paolini | residual | **0.160** |
| Marta Kostyuk | residual | **0.140** |
| Linda Noskova | 0.095 | **0.110** |
| Naomi Osaka | 0.260 | **eliminated** |
| Jessica Pegula | 0.175 | **eliminated** |
| Elise Mertens | residual | **0.090 residual** |

The [July 7 Wimbledon roundup](https://www.khaleejtimes.com/sports/tennis/gauff-and-zverev-break-new-ground-at-wimbledon-osaka-bows-out) records **Muchova 7-6(4), 6-4 over Osaka** and **Gauff 4-6, 6-3, 6-3 over Pegula**, and confirms Muchova–Gauff as a semifinal. [Reuters/Straits Times, July 7](https://www.straitstimes.com/sport/tennis/gauff-beats-pegula-to-reach-wimbledon-semis-for-first-time) independently records the Gauff score and notes that she has now gone three sets in four successive matches.

Noskova–Mertens and Paolini–Kostyuk are explicitly Wednesday matches; neither result is inferred. The six live players are Muchova, Gauff, Noskova, Mertens, Paolini and Kostyuk. The five named probabilities sum to **0.910**, leaving **0.090 for Mertens**. Osaka and Pegula have no residual share.

### q742225 — Wimbledon men's champion

| Outcome | Current | Proposed |
|---|---:|---:|
| Jannik Sinner | 0.600 | **0.625** |
| Novak Djokovic | 0.155 | **0.145** |
| Alexander Zverev | 0.085 | **0.095** |
| Felix Auger-Aliassime | 0.055 | **0.050** |
| Taylor Fritz | 0.055 | **0.050** |
| Jan-Lennard Struff | residual | **eliminated** |
| Jiri Lehecka | residual | **eliminated** |
| Cobolli / Fery | residual | **0.035 combined residual** |

[Reuters/Straits Times, July 7](https://www.straitstimes.com/sport/tennis/sinner-extinguishes-struffs-wimbledon-dream-to-reach-semi-finals) gives Sinner's completed **7-5, 7-6(4), 6-3** quarterfinal win over Struff. The [July 7 roundup](https://www.khaleejtimes.com/sports/tennis/gauff-and-zverev-break-new-ground-at-wimbledon-osaka-bows-out) records Zverev's completed **6-4, 7-5, 3-6, 7-6(6)** win over Lehecka and confirms Zverev–Fritz on Wednesday. Sinner will face Djokovic or Auger-Aliassime; the same report says that quarterfinal was the day's final singles action and supplies no completed winner. Neither is promoted on inference.

The five displayed numbers sum to **0.965**. The **0.035 residual belongs to Cobolli and Fery**, whose direct quarterfinal guarantees that one unlisted player reaches the semifinal. It is not zeroed merely because neither is displayed.

### q985440 — First player to reach the Wimbledon men's final

| Outcome | Current | Proposed |
|---|---:|---:|
| Jannik Sinner | 0.520 | **0.540** |
| Novak Djokovic | 0.210 | **0.210** |
| Felix Auger-Aliassime | 0.080 | **0.080** |
| Taylor Fritz | 0.050 | **0.050** |
| Jan-Lennard Struff | 0.020 | **eliminated** |
| Zverev / Lehecka / Cobolli / Fery | 0.120 residual | **0.120 for Zverev / Cobolli / Fery only** |

Struff can no longer reach the final after the verified Sinner result, while Lehecka is out after the verified Zverev result. Sinner receives a small increase for reaching the semifinal; neither Struff's old named share nor Lehecka's residual share is retained.

**Important ambiguity / conservative check:** the eligible July 7 articles verify the semifinal route **Sinner versus Djokovic or Auger-Aliassime**, but do **not** publish the Friday order of the two men's semifinals and do not report a completed Djokovic–Auger-Aliassime result. There is no completed semifinal and no first finalist yet. Because the criterion says **winner of the first completed semifinal**, this forecast is not replaced with the generic title distribution, and bottom-half players are not excluded by assuming conventional bracket order. Their live residual remains until an actual semifinal order or completed result is available. Sources: [Sinner report](https://www.straitstimes.com/sport/tennis/sinner-extinguishes-struffs-wimbledon-dream-to-reach-semi-finals) and [July 7 Wimbledon roundup](https://www.khaleejtimes.com/sports/tennis/gauff-and-zverev-break-new-ground-at-wimbledon-osaka-bows-out).

## Required World Cup joint-coherence audit

All quarterfinal routes below are confirmed only to the stated stage; values are unconditional absolute probabilities, not conditional renormalizations.

| Team and route | Champion | Applicable semifinal winner | Required QF winner, where directly forecast | Coherent |
|---|---:|---:|---:|---|
| France | 0.270 | Dallas 0.375 | Boston 0.610 (q199448) | yes |
| Morocco | 0.035 residual allocation | Dallas 0.135 | Boston 0.390 (q199448) | yes |
| Spain | 0.200 | Dallas 0.360 | Los Angeles QF not yet played | yes |
| Belgium | 0.050 | Dallas 0.130 | Los Angeles QF not yet played | yes |
| Argentina | 0.200 | Atlanta 0.320 | Kansas City 0.620 | yes |
| Switzerland | 0.020 residual allocation | Atlanta 0.190 | Kansas City 0.380 | yes |
| England | 0.150 | Atlanta 0.290 | Miami QF not yet played | yes |
| Norway | 0.075 residual allocation | Atlanta 0.200 | Miami QF not yet played | yes |

For every confirmed route, **title <= semifinal winner <= required quarterfinal winner**. q199448 remains **unchanged at France 0.61 / Morocco 0.39**, exhaustive and unplayed. The proposed Kansas City, Dallas and Atlanta displayed sets each sum to one because their live candidate fields are now small enough to display exhaustively. The champion and third-place displays are not presented as exhaustive beyond their explicitly identified residuals.

## Current-versus-proposed and no-change critical checks

- **q199448 France–Morocco:** unchanged at France **0.61**, Morocco **0.39**. The July 6 quarterfinal schedule places this match after July 7; the focused July 7 result search found no completed match. No advancement is inferred.
- **World Cup quarterfinals generally:** no July 7 quarterfinal result was used. The three actual July 7 round-of-16 results propagate only to confirmed routes: Argentina–Switzerland and Spain–Belgium, plus elimination of the USA, Egypt and Colombia from team markets. France–Morocco, England–Norway, both semifinals, the final and third-place match remain unresolved.
- **Individual awards:** Messi's verified eight-goal total is used. No cumulative De Ketelaere goal total, current full assist table, official Golden Boot winner or Golden Ball winner is invented. Elimination is not treated as automatic disqualification from these individual awards.
- **Wimbledon:** Muchova–Gauff is one completed women's semifinal pairing; the other remains undecided. Sinner is a men's semifinalist, not a finalist. Zverev is a quarterfinalist. No Djokovic/Auger-Aliassime winner, Wednesday result or semifinal result is inferred. Unverified publication timing on live pages is not treated as a result.
- **q24813 Tour stage 11:** **unchanged** at Philipsen 0.265 / Merlier 0.245 / Pedersen 0.190 / Girmay 0.060, residual elsewhere. The targeted July 6–7 query produced no actual stage-11 classification; an unrelated stage-two item is not a stage-11 result.
- **q897546 German MotoGP:** **unchanged** at Marc Marquez 0.300 / Martin 0.225 / Ogura 0.120 / Di Giannantonio 0.125 / Bezzecchi 0.080. The targeted July 6–7 check found no official qualifying or main-race result requiring an update.
- **q607314 MLB All-Star MVP:** **unchanged** at Ohtani 0.090 / Alvarez 0.085 / Witt 0.075 / Caminero 0.065 / Schwarber 0.060. No MVP performance has occurred. A July 7 local report describes Harper as a commissioner's “Legend Pick,” but supplies no material change to the displayed candidates' award outlook; roster or practice coverage is not an MVP result.
- **q446236 and q66613:** not researched or modified; they belong to the general agent.

## Delta summary

The accompanying JSON contains **11 updates**: q562262, q457239, q935518, q439898, q241292, q592683, q201629, q581542, q846335, q742225 and q985440. Each has positive finite probabilities, at most five real named outcomes, a displayed sum no greater than one, and source URLs and source dates of equal length with no date after **2026-07-07**. The unresolved Wimbledon semifinal order is the only material mapping ambiguity retained rather than resolved by assumption.
