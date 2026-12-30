# Sports research delta — 2026-07-04

## Scope and method

- **Evidence cutoff:** 2026-07-04. I did not submit forecasts, call `next_day`, merge these changes, or alter any July 3 or older file. The parent alone submits and merges.
- **Baseline:** `memory/submissions_2026-07-03.json`; active status comes from `market.csv`'s `is_resolved` field, not merely presence in the registry. Both resolved exceptions remain untouched: q177324 (Utah Jazz) and q633052 (Michigan).
- **Search:** local SQLite FTS5 with an explicit `published >= 2026-07-04 AND published < 2026-07-05` predicate, supplemented by news search restricted through July 4. The archive contained **27,924 articles**, including **1,547 dated July 4**. Reports displaying a later publication date were not used. Searches were time-boxed rather than treating a lack of search hits as proof that nothing happened.
- **Forecast convention:** probabilities below are absolute. Residual probability remains with unlisted active candidates or a possible no-winner/draw where applicable; it is not a normalization of an arbitrary top five. The only exhaustive updates here are q199448, where both quarterfinalists are now known, and q457239, where all four teams capable of reaching the specified quarterfinal are now known.
- Completed results are distinguished from previews, training, live pages and simulations. The women's T20 final, British Grand Prix, Wimbledon semifinals/finals and later World Cup fixtures remain unplayed.

## Material updates

### q258607 — Women's T20 World Cup champion

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| Australia | 0.685 | **0.705** |
| England | 0.315 | **0.295** |

[Cricket Australia, July 4](https://www.cricket.com.au/news/4530597/ellyse-perry-injury-fit-australia-t20-world-cup-final-lords-training-batting-running-nets-molineux) reports that Ellyse Perry completed an outfield fitness test, batted and bowled in Australia's final session. Sophie Molineux said she trained “really well”; Australia may assess her primarily as a batter because of its bowling depth. This reduces the injury downside, hence Australia's 0.020 rise. Selection still awaits how Perry pulls up on match day. **Sunday's final has not been played and no XI was confirmed.**

### q747581 — British Grand Prix winner

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| Kimi Antonelli | 0.330 | **0.410** |
| Lewis Hamilton | 0.300 | **0.235** |
| Charles Leclerc | — | **0.120** |
| George Russell | 0.190 | **0.140** |
| Max Verstappen | 0.105 | **0.055** |
| Lando Norris | 0.035 | omitted into residual |

[Formula 1 qualifying report, July 4](https://www.formula1.com/en/latest/article/antonelli-seizes-pole-position-in-british-grand-prix-qualifying-ahead-of-leclerc-and-hamilton.4khQMdOBw2bmuaEWThYEk7): Antonelli took **main-Grand-Prix pole** in 1:28.111, ahead of Leclerc (+0.175), Hamilton (+0.347), Russell (+0.370), Hadjar, Norris (+0.766) and Verstappen (+0.782). The [completed Sprint, July 4](https://www.formula1.com/en/latest/article/antonelli-beats-hamilton-to-victory-in-action-packed-silverstone-sprint.3wsWgMCKyMwNdw2MYaI4sT) also went to Antonelli, 2.745 seconds ahead of Hamilton. Thus Antonelli rises, P2 starter Leclerc enters the top five, and Russell/Verstappen decline from their disadvantaged starts. The race-specific grid supersedes Friday's Sprint-grid evidence. The unlisted 0.040 covers Norris, Piastri, Hadjar and the rest; **it is not a forecast that Sunday's race has already been won**.

### q556116 — Championship second immediately after the Belgian Grand Prix

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| George Russell | 0.550 | **0.425** |
| Lewis Hamilton | 0.370 | **0.490** |
| Kimi Antonelli | 0.060 | **0.055** |
| Charles Leclerc | 0.007 | **0.012** |
| Lando Norris | 0.003 | **0.003** |

The [Sprint standings report, July 4](https://www.channelnewsasia.com/sport/f1-leader-antonelli-powers-past-hamilton-first-sprint-win-6232066) gives Antonelli 179, Russell 136 and Hamilton 132. Hamilton's seven points for second against Russell's five for fourth cut the relevant gap to **four points**. [Main qualifying](https://www.formula1.com/en/latest/article/antonelli-seizes-pole-position-in-british-grand-prix-qualifying-ahead-of-leclerc-and-hamilton.4khQMdOBw2bmuaEWThYEk7) then put Hamilton P3 and Russell P4. This makes Hamilton narrowly more likely to occupy second after Belgium, but uncompleted races and remaining scoring opportunities keep it close; Antonelli's large deficit still leaves a small second-place path.

### q562262 — England–India T20 series winner

| Outcome | Baseline | July 4 update |
|---|---:|---:|
| England | 0.650 | **0.750** |
| India | 0.320 | **0.085** |
| Drawn/weather-affected residual | 0.030 | 0.165 |

[BBC's completed-match report, July 4](https://www.bbc.co.uk/sport/cricket/articles/cq61pz1e1nno): India made 190-7; England reached 191-6 in 19 overs and won by four wickets, with Jacob Bethell 76 not out. England leads **1-0 after the opening washout**, with the third match on Tuesday. Under the series criterion, India must sweep the remaining three to win outright. If India wins two and England one, the series is **2-2**, not an India victory. India therefore drops sharply rather than merely transferring the complement of England's rise; the larger residual is the drawn/no-winner path.

### q241292 — Men's World Cup champion

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| France | 0.280 | **0.300** |
| Argentina | 0.180 | **0.180** |
| Spain | 0.165 | **0.165** |
| England | 0.110 | **0.110** |
| Portugal | 0.095 | **0.095** |

[ESPN's July 4 results recap](https://www.espn.com/espn/story/_/id/49271700/2026-fifa-world-cup-recap-france-paraguay-morocco-canada-kylian-mbappe) confirms France's 1-0 defeat of Paraguay and quarterfinal against Morocco. Survival earns a modest increase rather than a large form upgrade after a narrow win. [Argentina's 3-2 extra-time win over Cabo Verde](https://www.espn.com/soccer/story/_/id/49263170/argentina-break-cape-verde-hearts-extra-world-cup-lionel-messi-scores) likewise removed an elimination risk, but Argentina twice surrendered a lead and needed an extra-time own goal. Those opposing effects leave Argentina at 0.18 instead of creating a mechanical increase.

### q457239 — Kansas City quarterfinal winner on July 11

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| Argentina | 0.270 | **0.480** |
| Switzerland | 0.110 | **0.200** |
| Colombia | 0.075 | **0.240** |
| Egypt | 0.040 | **0.080** |
| Ghana | 0.025 | eliminated |
| Cabo Verde / other eliminated feeders | residual | eliminated |

[Argentina beat Cabo Verde 3-2 after extra time](https://www.espn.com/soccer/story/_/id/49263170/argentina-break-cape-verde-hearts-extra-world-cup-lionel-messi-scores) and advances to face Egypt. [Colombia beat Ghana 1-0](https://www.aljazeera.com/news/2026/7/4/arias-sends-colombia-into-world-cup-last-16-with-1-0-win-over-ghana) and advances to face Switzerland. With earlier round-of-32 exits also resolved, **Argentina, Egypt, Colombia and Switzerland are the only four teams able to win this quarterfinal**. Their distribution therefore sums to 1: the larger rises primarily reflect removed feeder branches, not a claim that Argentina played as well as its 0.48 might suggest. Colombia's controlled win raises its route strength; Argentina remains favourite, with its difficult escape limiting the increase.

### q439898 — Atlanta semifinal winner

| Outcome | Baseline | July 4 update |
|---|---:|---:|
| Argentina | 0.160 | **0.170** |
| England | 0.160 | **0.160** |
| Norway | 0.090 | **0.090** |
| Brazil | 0.115 | **0.115** |

The [completed Argentina result](https://www.espn.com/soccer/story/_/id/49263170/argentina-break-cape-verde-hearts-extra-world-cup-lionel-messi-scores) removes one match from Argentina's route. The small increase recognizes bracket survival without turning the laboured extra-time performance into a strength jump. No displayed rival played its next knockout match on July 4. The Atlanta semifinal itself remains unplayed.

### q201629 — World Cup Golden Boot

| Outcome | Baseline | July 4 update |
|---|---:|---:|
| Kylian Mbappe | 0.290 | **0.320** |
| Lionel Messi | 0.280 | **0.335** |
| Harry Kane | 0.150 | **0.140** |
| Erling Haaland | 0.140 | **0.135** |
| Mikel Oyarzabal | 0.075 | **0.060** |

[ESPN, July 4](https://www.espn.com/espn/story/_/id/49271700/2026-fifa-world-cup-recap-france-paraguay-morocco-canada-kylian-mbappe) records Mbappe's seventh tournament goal, a 70th-minute penalty against Paraguay, putting him level with Messi at the top. [BBC's July 4 Messi report](https://www.bbc.co.uk/sport/football/articles/cm2jpkkdld4o) covers Messi's seventh in Argentina's completed win. Kane and Haaland are on five and Oyarzabal four. Both leaders remain alive; Messi has the softer immediate fixture against Egypt, while France next meets Morocco, supporting only a narrow Messi edge. Final tie-breaking and later goals remain unresolved.

### q199448 — Boston quarterfinal winner

| Outcome | Baseline | July 4 update |
|---|---:|---:|
| France | 0.560 | **0.610** |
| Morocco | 0.170 | **0.390** |
| Canada | 0.150 | eliminated |
| Paraguay | 0.120 | eliminated |

[ESPN, July 4](https://www.espn.com/espn/story/_/id/49271700/2026-fifa-world-cup-recap-france-paraguay-morocco-canada-kylian-mbappe) confirms both completed results: **Morocco 3-0 Canada; France 1-0 Paraguay**. [CNN's Morocco report](https://www.cnn.com/2026/07/04/sport/round-of-16-canada-morocco-paraguay-france) also records Morocco as the first confirmed quarterfinalist. The Boston quarterfinal is therefore France–Morocco. This two-outcome distribution sums to 1 rather than leaving eliminated teams in residual. France remains favourite, but Morocco's dominant win and France's narrow penalty-decided match warrant a substantial 0.39 for Morocco in the now-direct matchup. The quarterfinal has not been played.

### q935518 — First World Cup semifinal winner on July 14

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| France | 0.230 | **0.230** |
| Spain | 0.195 | **0.195** |
| Morocco | 0.050 | **0.090** |
| Portugal | 0.065 | **0.065** |
| United States | 0.045 | **0.045** |

[Morocco's 3-0 win over Canada](https://www.cnn.com/2026/07/04/sport/round-of-16-canada-morocco-paraguay-france) removes a match from its semifinal path, raising it to 0.09. [France's win](https://www.espn.com/espn/story/_/id/49271700/2026-fifa-world-cup-recap-france-paraguay-morocco-canada-kylian-mbappe) means that Morocco must now beat France next. France remains at 0.23 because survival is offset by facing that confirmed in-form opponent; it does not receive an automatic parallel increase. Canada was outside the displayed five but is removed from residual probability. Spain, Portugal and the United States did not play their next matches, and no semifinal has occurred.

### q846335 — Wimbledon women's champion

| Outcome | Baseline | July 4 update |
|---|---:|---:|
| Aryna Sabalenka | 0.225 | **0.350** |
| Coco Gauff | — | **0.110** |
| Linda Noskova | — | **0.075** |
| Madison Keys | — | **0.070** |
| Barbora Krejcikova | 0.060 | **0.065** |
| Elena Rybakina | 0.130 | eliminated |
| Iga Swiatek | 0.080 | eliminated |
| Amanda Anisimova | 0.065 | eliminated |

[WTA's July 4 third-round review](https://www.wtatennis.com/news/4530785/best-of-wimbledon-round-3-swiatek-rybakina-exits-open-door-for-new-contenders) verifies all three eliminations: Elise Mertens beat Rybakina 7-6(4), 6-1; Alexandra Eala beat defending champion Swiatek 7-6(9), 6-2; Keys rallied past Anisimova 3-6, 6-2, 6-3. The same draw report identifies Noskova as the highest-ranked player left in the open bottom half and Gauff/Bencic, Sabalenka/Osaka and Muchova/Krejcikova as fourth-round matches still to come. [WTA's Keys report](https://www.wtatennis.com/news/4530778/keys-returns-to-wimbledon-fourth-round-with-anisimova-upset) notes Keys' ten-match grass winning streak and her next match against Noskova. Sabalenka gains most among survivors; Gauff enters the top five; Noskova and Keys gain from their half opening, but their direct meeting limits both. Mertens, Eala, Osaka, Paolini and other survivors remain in residual. No fourth-round result is assumed.

### q981188 — LeBron James's team choice

| Outcome | July 3 baseline | July 4 update |
|---|---:|---:|
| Cleveland Cavaliers | 0.400 | **0.380** |
| Golden State Warriors | 0.200 | **0.185** |
| Miami Heat | 0.140 | **0.135** |
| Philadelphia 76ers | 0.140 | **0.125** |
| Minnesota Timberwolves | 0.035 | **0.070** |

[A July 4 report relaying Shams Charania's shortlist](https://lastwordonsports.com/basketball/2026/07/04/lebron-james-fa-news/) names Cleveland, Miami, Denver, Philadelphia, Minnesota and Golden State as the six teams under consideration. [Newsweek's July 4 summary of The Athletic's reporting](https://www.newsweek.com/sports/nba/timberwolves-made-bold-pitch-to-free-agent-lebron-james-report-12157595) says Minnesota contacted James's representatives and made a “bold pitch.” Minnesota therefore doubles from a low base, while residual probability includes Denver, which cannot be added alongside the five more probable displayed teams under the outcome cap. **No team choice has been announced; reported pitches and shortlists are not completed decisions.**

## Material no-change and unresolved-event checks

- **q799550 — women's Player of the Tournament: unchanged.** The July 4 training report says Perry is one of four nominees but does not disclose a complete new nominee list or an award recipient. A good training session and possible final selection are not a new tournament performance or an award announcement. Do not substitute a final-match award for this tournament-wide question.
- **q742225 / q985440 — Wimbledon men's title and first finalist: unchanged.** The [BBC July 4 report](https://www.bbc.co.uk/sport/tennis/articles/clyep040vlmo) confirms Zverev beat Giron in straight sets and Fritz beat Sonego in four; no displayed title candidate was eliminated. These were third-round results, not enough to manufacture a large revision. **No men's semifinal has been played**, so third-round advancement or title favouritism cannot establish the first finalist.
- **q24813 — Tour de France stage 11: unchanged.** The [July 4 stage-1 report](https://www.cyclingnews.com/pro-cycling/racing/tour-de-france-jonas-vingegaard-takes-the-races-first-yellow-jersey-as-he-delivers-visma-lease-a-bike-to-stage-1-team-time-trial-victory/) describes Visma–Lease a Bike's team-time-trial win and Vingegaard's yellow jersey. Clement Berthet withdrew after a crash, but he is not a displayed stage-11 candidate. No new withdrawal was verified for Philipsen, Merlier, Pedersen or De Lie; team-time-trial gaps are not direct evidence of later sprint condition.
- **q875467 — highest Premier League incoming transfer fee: unchanged.** The focused July 4 pass found no verified completed transfer that displaces Elliot Anderson or creates a higher fee. Rumours and interest do not satisfy the completed-transfer criterion.
- **German MotoGP: unchanged/no update.** A targeted July 4 search returned no report establishing a material qualifying or rider-status change. This absence is not treated as a race result or withdrawal.
- **World Cup other branches:** Spain–Portugal, USA–Belgium, Argentina–Egypt and Switzerland–Colombia were not treated as played; only the four verified July 4 results above drive bracket changes. Argentina's report names **Egypt in the round of 16**, not a quarterfinal opponent. Morocco and France are the confirmed Boston quarterfinalists.
- **q581542 — Golden Ball: unchanged.** Messi and Mbappe both remain active and scored, but goal totals and match advancement alone do not justify another tournament-best-player revision beyond the title/bracket updates above.
- **Resolved exclusions:** q177324 and q633052 were not included, and no historical forecast was altered.

This is a research delta only. It contains **12 updated active qids** and does not replace or merge the full registry.
