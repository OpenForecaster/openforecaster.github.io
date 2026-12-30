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
| Elise Mertens | residual 
[...truncated]