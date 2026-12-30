# Sports research delta — 2026-07-06

## Scope, method and forecast convention

- **Evidence cutoff: 2026-07-06.** Parent validation corrected the evidence-corpus accounting: the initial raw count of 32,937 included **901 future-published or undated metadata records**, leaving **32,036 eligible articles** dated on or before July 6. Every local query used `search_articles.py` with explicit July 6 `--from-date` and `--to-date` bounds; MCP news searches were capped at July 6 as well. Visible article publication/update dates were checked rather than accepting an index date blindly: July 7-visible syndicated Wimbledon pages and later live updates were not used to manufacture a July 6 result. No future-dated content was used for this delta. The search tool now defaults to the current feed-date ceiling and rejects later bounds. No native web access was used.
- **Research only.** No forecast was submitted, `next_day` was not called, `market.csv` and the submission registry were not edited, no registry was merged, and no older research file was changed.
- **Baseline:** `memory/submissions_2026-07-06.json`, cross-checked against the active rows and literal criteria in `market.csv`: **244 active questions overall** and **138 active original sports questions**. Eight overall resolved qids, including q258607 (Australia), q799550 (unlisted Beth Mooney) and q747581 (Charles Leclerc), are excluded from this delta without retroactive changes.
- Probabilities are **absolute**, not automatically normalized across an arbitrary top five. A displayed set is called exhaustive only when every eligible answer is named. Residual probability is assigned only to legitimate live candidates (or a draw/no-transfer path where the criteria permit), never to an eliminated player or team.
- Completed reports and official decisions were distinguished from previews, team news, odds, live pages and interrupted matches. The five-name cap does not itself eliminate an omitted candidate. Search shortfalls were not treated as proof that an event or announcement does not exist.

## Material updates

### q241292 — Men's World Cup champion

| Outcome | July 6 baseline | Update |
|---|---:|---:|
| France | 0.300 | **0.270** |
| Argentina | 0.180 | **0.180** |
| Spain | 0.165 | **0.200** |
| England | 0.110 | **0.150** |
| Norway | residual | **0.075** |
| Portugal | 0.095 | **eliminated** |

[FIFA's completed match report, July 6](https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights) records England's 3-2 win over Mexico, Bellingham's brace, Kane's penalty and England's quarterfinal against Norway. [AP, July 6](https://apnews.com/article/world-cup-portugal-spain-score-38ab465c7d5734bb504d3e44292d5a6a) records Mikel Merino's 90+1 winner in Spain's 1-0 defeat of Portugal. Mexico and Portugal are therefore eliminated rather than hidden in residual probability.

Argentina is unchanged because [Argentina–Egypt is explicitly scheduled for Tuesday July 7 at 16:00 GMT](https://www.aljazeera.com/news/2026/7/6/argentina-vs-egypt-fifa-world-cup-last-16-messi-salah-prediction-kickoff-news). Spain gains after reaching the quarterfinal; England gains but retains a difficult Norway fixture and squad absences. France is reduced as part of the joint-semifinal repair below, not because France played a new match.

The displayed sum is **0.875**. The **0.125 residual contains only Morocco, USA, Belgium, Switzerland, Colombia and Egypt**. Together with the five named countries, those are the full set of 11 live champion candidates. Portugal, Mexico, Brazil and earlier eliminated teams have no residual share.

### q935518 — First World Cup semifinal winner (Dallas, July 14)

| Outcome | Baseline | Update |
|---|---:|---:|
| France | 0.230 | **0.370** |
| Spain | 0.195 | **0.350** |
| Morocco | 0.090 | **0.125** |
| United States | 0.045 | **0.070** |
| Belgium | residual | **0.085** |
| Portugal | 0.065 | **eliminated** |

Spain's completed result makes the first-semifinal feeder structure exactly:

- Boston quarterfinal: **France–Morocco**.
- Los Angeles quarterfinal: **Spain versus USA or Belgium**.

[Infobae's July 6 bracket report](https://www.infobae.com/deportes/2026/07/06/tras-el-triunfo-de-espana-sobre-portugal-asi-quedo-el-cuadro-de-cuartos-de-final-del-mundial-la-agenda-completa/) lays out those pairings after Spain's win. Thus **France, Morocco, Spain, USA and Belgium are the only five teams able to win the Dallas semifinal**, so this update is exhaustive and sums exactly to **1.000**.

USA–Belgium is not treated as completed. [USA Today's July 6 quarterfinal guide](https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/06/usa-belgium-winner-world-cup-quarterfinal/90798938007/) still describes the match as upcoming, and live/lineup coverage establishes only Balogun's availability, not a winner. Both countries remain legitimate outcomes.

### q439898 — Atlanta World Cup semifinal winner

| Outcome | Baseline | Update |
|---|---:|---:|
| Argentina | 0.170 | **0.270** |
| England | 0.160 | **0.270** |
| Norway | 0.180 | **0.190** |
| Switzerland | 0.100 | **0.110** |
| Colombia | 0.090 | **0.120** |
| Egypt | residual | **0.040 residual** |

FIFA's England result establishes **England–Norway in Miami**; its winner plays the Kansas City winner in Atlanta. [UPI, July 6](https://www.upi.com/Sports_News/Soccer/2026/07/06/mexico-Jordan-Henderson-injures-wrist-World-Cup/3371783336758/) confirms Quansah's suspension, Henderson's injury and the Atlanta route. Argentina–Egypt remains a July 7 fixture, and Switzerland–Colombia has not been converted into a result here.

The five displayed probabilities sum to **0.960**; the exact **0.040 residual is Egypt**. The Kansas City bounds below ensure that none of these semifinal-win probabilities exceeds its country's probability of even reaching the semifinal.

### Required World Cup joint-coherence audit

The previous values contained three explicit inconsistencies: France champion **0.30 > 0.23** for winning its applicable semifinal, Portugal champion **0.095 > 0.065**, and Argentina champion **0.18 > 0.17** for Atlanta. Eliminating Portugal alone does not repair France or Argentina. The revised q241292/q935518/q439898 sets above address all three.

The champion-to-semifinal constraints are now:

| Live champion candidate | Applicable semifinal | Champion probability | Semifinal-win probability | Pass |
|---|---|---:|---:|---|
| France | Dallas | 0.270 | 0.370 | yes |
| Spain | Dallas | 0.200 | 0.350 | yes |
| Morocco | Dallas | 0.040 residual allocation | at most 0.125 | yes |
| USA | Dallas | 0.015 residual allocation | at most 0.070 | yes |
| Belgium | Dallas | 0.025 residual allocation | at most 0.085 | yes |
| Argentina | Atlanta | 0.180 | 0.270 | yes |
| England | Atlanta | 0.150 | 0.270 | yes |
| Norway | Atlanta | 0.075 | 0.190 | yes |
| Switzerland | Atlanta | 0.015 residual allocation | at most 0.110 | yes |
| Colombia | Atlanta | 0.022 residual allocation | at most 0.120 | yes |
| Egypt | Atlanta | 0.008 residual allocation | at most 0.040 | yes |

For this audit only, the q241292 residual is internally split into **Morocco 0.040, USA 0.015, Belgium 0.025, Switzerland 0.015, Colombia 0.022 and Egypt 0.008**. Those six allocations sum exactly to **0.125** and keep every omitted champion below its semifinal ceiling. They document the open-ended residual; they are not extra JSON outcomes or nonexistent match probabilities.

The established quarterfinal conditions also bound semifinal winners:

| Route | Relevant QF-winner forecast | Semifinal-winner forecast | Pass |
|---|---:|---:|---|
| France via Boston (q199448) | 0.610 | 0.370 | yes |
| Morocco via Boston (q199448) | 0.390 | 0.125 | yes |
| Argentina via Kansas City (q457239) | 0.480 | 0.270 | yes |
| Switzerland via Kansas City (q457239) | 0.200 | 0.110 | yes |
| Colombia via Kansas City (q457239) | 0.240 | 0.120 | yes |
| Egypt via Kansas City (q457239) | 0.080 | 0.040 | yes |

These are absolute unconditional probabilities. They avoid both forms of impossible bracket accounting: champion probability cannot exceed semifinal-win probability, and semifinal-win probability cannot exceed the probability of winning the required quarterfinal.

### q592683 — World Cup third-place playoff winner

| Outcome | Baseline | Update |
|---|---:|---:|
| France | 0.050 | **0.075** |
| Argentina | 0.055 | **0.055** |
| Spain | 0.050 | **0.070** |
| England | 0.045 | **0.075** |
| Norway | residual | **0.065** |

The completed England and Spain results change their routes to a possible semifinal loss followed by the third-place match, so their probabilities rise modestly; Norway enters on the confirmed Miami route. Argentina is unchanged because its next match is unplayed.

**No semifinal loser or third-place participant is known.** This is a modest route update, not a fabricated matchup. The displayed sum is **0.340**, with the **0.660 residual restricted to Morocco, USA, Belgium, Switzerland, Colombia and Egypt**. Portugal, Mexico and Brazil cannot win this match.

### q201629 — World Cup Golden Boot

| Outcome | Baseline | Update |
|---|---:|---:|
| Kylian Mbappe | 0.285 | **0.260** |
| Lionel Messi | 0.280 | **0.265** |
| Harry Kane | 0.110 | **0.180** |
| Erling Haaland | 0.260 | **0.240** |
| Mikel Oyarzabal | 0.050 | **0.035** |

[Al Jazeera's July 6 scoring table](https://www.aljazeera.com/sports/2026/7/6/who-is-leading-the-race-for-the-fifa-world-cup-2026-golden-boot-award) lists **Mbappe, Messi and Haaland on seven goals**, with Mbappe leading the tiebreak through two assists, and **Kane on six**. FIFA's England report confirms Kane's penalty was his sixth and Bellingham's brace took him to four. Spain's winner came from Merino, leaving Oyarzabal on four despite his team's advancement.

Kane therefore gains materially; the three leaders compress modestly because the gap behind them narrowed. Oyarzabal declines but remains live. The **0.020 residual** belongs to other live scorers including Dembele and Bellingham, not to eliminated Portugal/Mexico/Brazil players. No award winner or final tiebreak is assumed.

### q581542 — World Cup Golden Ball

| Outcome | Baseline | Update |
|---|---:|---:|
| Kylian Mbappe | 0.255 | **0.280** |
| Lionel Messi | 0.225 | **0.220** |
| Jude Bellingham | residual | **0.100** |
| Harry Kane | 0.125 | **0.120** |
| Erling Haaland | 0.115 | **0.110** |
| Michael Olise | 0.125 | omitted, **still live** |

F
[...truncated]