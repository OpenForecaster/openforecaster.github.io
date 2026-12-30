# Sports research delta — 2026-07-05

## Scope and method

- **Evidence cutoff:** 2026-07-05. Research only: no forecast submission, no `next_day`, no registry merge, and no alteration of July 4 or older research files. The parent alone submits and merges.
- **Baseline:** `memory/submissions_2026-07-05.json`, cross-checked against current `market.csv`: **244 active questions**. q258607 (Australia), q799550 (Beth Mooney, an unlisted outcome) and q747581 (Charles Leclerc) are resolved and excluded. Historical forecasts remain unchanged.
- **Search:** the local FTS archive contains **29,966 articles**, of which **1,670 are dated July 5**. Local searches used `search_articles.py ... --from-date 2026-07-05 --to-date 2026-07-05`; news search was likewise capped at July 5. Reports carrying a later visible date were not used as evidence merely because an index labelled them July 5.
- Probabilities are **absolute**, not normalized among an arbitrary displayed subset. One to five substantive outcomes are supplied per update. Residual probability belongs to other eligible candidates unless an elimination is stated explicitly.
- Live pages, previews, lineups, training reports and simulations were not accepted as completed results. Completed race classifications and completed-match reports were prioritized.

## Material updates

### q556116 — Championship second immediately after the Belgian Grand Prix

| Outcome | July 5 baseline | Update |
|---|---:|---:|
| George Russell | 0.425 | **0.480** |
| Lewis Hamilton | 0.490 | **0.430** |
| Kimi Antonelli | 0.055 | **0.075** |
| Charles Leclerc | 0.012 | **0.008** |
| Lando Norris | 0.003 | **0.002** |

The [Formula 1 race report, July 5](https://www.formula1.com/en/latest/article/leclerc-wins-dramatic-british-grand-prix-from-russell-and-hamilton-as-antonelli-suffers-issue.3bGl6laB38GIr1PfxJTNmY) gives the main classification as Leclerc, Russell (+0.427), Hamilton (+0.772), Norris and Hadjar. It also confirms Antonelli's car problem, eventual P16 after his five-second penalty and no points. [RaceFans' full result and standings, July 5](https://www.racefans.net/2026/07/05/2026-british-grand-prix-race-result-and-championship-points/) lists:

1. Antonelli — **179**.
2. Russell — **154**.
3. Hamilton — **147**.
4. Leclerc — **108**.
5. Norris — **97**.

Russell thus gained a seven-point lead over Hamilton in the relevant battle rather than Hamilton taking the lead. That flips the narrow favourite for second after Belgium. Antonelli's reduced advantage over Russell slightly increases his chance of falling only to second, while Leclerc and Norris remain remote with Austria and Belgium still to score. The BBC report also notes Hamilton's post-race yellow-flag investigation; this is an unresolved uncertainty, not an assumed extra penalty. **Britain happened and is resolved to Leclerc; Belgium remains unanswered.**

### q846335 — Wimbledon women's champion

| Outcome | Baseline | Update |
|---|---:|---:|
| Coco Gauff | 0.110 | **0.150** |
| Naomi Osaka | — | **0.130** |
| Jessica Pegula | — | **0.105** |
| Linda Noskova | 0.075 | **0.080** |
| Karolina Muchova | — | **0.090** |
| Aryna Sabalenka | 0.350 | eliminated |
| Barbora Krejcikova | 0.065 | eliminated |
| Madison Keys | 0.070 | omitted into residual, still active |

[BBC, July 5](https://www.bbc.com/sport/tennis/articles/cyv00eegv32o) confirms Osaka's 6-2, 7-6(2) defeat of world No. 1 Sabalenka and her first Wimbledon quarterfinal. [WTA, July 5](https://www.wtatennis.com/news/4531103/quarterfinals-at-last-gauff-edges-bencic-to-break-new-ground-at-wimbledon) confirms Gauff's 4-6, 6-3, 6-4 comeback against Bencic and first Wimbledon quarterfinal; Gauff now faces Pegula. [Tennis Majors, July 5](https://www.tennismajors.com/wimbledon-news/muchova-edges-krejcikova-in-all-czech-three-setter-to-advance-at-wimbledon-855192.html) confirms Muchova's 7-5, 5-7, 6-3 defeat of Krejcikova and Pegula's 4-6, 6-3, 6-1 win over Jovic.

Sabalenka's 0.35 and Krejcikova's 0.065 are removed, not retained as if they could still win. Osaka enters after an authoritative upset and faces Muchova next. Muchova's advancement and eight-match winning streak put her just ahead of Keys under the five-name cap. **Keys is not eliminated; she and Noskova have not played their fourth-round match.** No quarterfinal result is assumed.

### q742225 — Wimbledon men's champion

| Outcome | Baseline | Update |
|---|---:|---:|
| Jannik Sinner | 0.610 | **0.635** |
| Novak Djokovic | 0.145 | **0.160** |
| Alexander Zverev | 0.090 | **0.090** |
| Felix Auger-Aliassime | 0.055 | **0.060** |
| Taylor Fritz | 0.045 | **0.045** |

[Tennis Majors, July 5](https://www.tennismajors.com/wimbledon-news/a-serving-masterclass-carries-sinner-past-mochizuki-and-into-the-quarterfinals-855260.html) confirms Sinner's 6-3, 7-6(0), 6-3 win over qualifier Mochizuki. [AP, July 5](https://apnews.com/article/wimbledon-djokovic-record-federer-880a45cf0fa773b51ba808a8b8775066) confirms Djokovic's 7-6(6), 6-3, 3-6, 6-3 win over Safiullin. [Auger-Aliassime survived Davidovich Fokina 6-7, 7-6, 6-3, 6-7, 6-1 in four hours 25 minutes](https://www.tennismajors.com/wimbledon-news/auger-aliassime-survives-a-five-set-epic-and-davidovich-fokinas-ankle-scare-to-reach-the-quarterfinals-855241.html) and plays Djokovic next.

Sinner receives the largest increase after an efficient win and now meets Struff. Djokovic and Auger-Aliassime gain from advancement, with the latter's five-set workload restraining the rise. No displayed man was eliminated. Zverev and Fritz had not played their fourth rounds by the considered evidence and remain unchanged.

### q985440 — First player to reach the Wimbledon men's final

| Outcome | Baseline | Update |
|---|---:|---:|
| Jannik Sinner | 0.490 | **0.535** |
| Novak Djokovic | 0.180 | **0.210** |
| Felix Auger-Aliassime | 0.070 | **0.080** |
| Alexander Zverev | 0.025 | **0.025** |
| Jan-Lennard Struff | 0.015 | **0.020** |

The [Sinner result](https://www.tennismajors.com/wimbledon-news/a-serving-masterclass-carries-sinner-past-mochizuki-and-into-the-quarterfinals-855260.html) sets **Sinner–Struff**. [Struff's report, July 5](https://www.tennismajors.com/wimbledon-news/at-36-struff-reaches-a-first-grand-slam-quarterfinal-as-hurkacz-retires-hurt-855246.html) records that he recovered from two sets down and led 4-2 in the fifth when Hurkacz retired hurt, reaching his first major quarterfinal at 36. [Djokovic–Auger-Aliassime](https://www.tennismajors.com/wimbledon-news/auger-aliassime-survives-a-five-set-epic-and-davidovich-fokinas-ankle-scare-to-reach-the-quarterfinals-855241.html) is the other relevant quarterfinal.

The probabilities reflect fourth-round advancement, not a semifinal winner. No first-completed-semifinal ordering change was verified, and **no men's semifinal has occurred**. Consequently nobody is promoted on title favouritism alone or described as a finalist already.

### q439898 — Atlanta World Cup semifinal winner

| Outcome | Baseline | Update |
|---|---:|---:|
| Argentina | 0.170 | **0.170** |
| England | 0.160 | **0.160** |
| Norway | 0.090 | **0.180** |
| Switzerland | — | **0.100** |
| Colombia | — | **0.090** |
| Brazil | 0.115 | eliminated |

[Al Jazeera's completed-match report, July 5](https://www.aljazeera.com/sports/2026/7/5/haaland-scores-twice-as-norway-stun-brazil-2-1-in-world-cup-2026-last-16) confirms Norway's 2-1 victory over Brazil, with Haaland's two goals taking Norway into a quarterfinal against England or Mexico. Brazil cannot remain in the displayed set or residual. Norway rises after ousting a traditional contender but is capped by the difficult next fixture.

Argentina retains its baseline because its match was not played July 5. Switzerland and Colombia enter using their active Kansas City routes. [France 24's July 5 cutoff report](https://www.france24.com/en/live-news/20260705-red-card-u-turn-rocks-world-cup-as-england-face-azteca-test) still describes England–Mexico as due to kick off at 6 p.m. locally; live coverage was not used to invent a final score for England or Mexico.

### q201629 — World Cup Golden Boot

| Outcome | Baseline | Update |
|---|---:|---:|
| Kylian Mbappe | 0.320 | **0.285** |
| Lionel Messi | 0.335 | **0.280** |
| Harry Kane | 0.140 | **0.110** |
| Erling Haaland | 0.135 | **0.260** |
| Mikel Oyarzabal | 0.060 | **0.050** |

[Opta's July 5 match analysis](https://theanalyst.com/articles/brazil-vs-norway-stats-world-cup-2026-last-16) and [Fox Sports' completed result](https://www.foxsports.com/stories/soccer/erling-haaland-ends-brazils-world-cup-brace-norway-round-16) both record **Haaland, Mbappe and Messi level on seven goals** after Haaland's brace against Brazil. Haaland rises by 0.125 into that leading group. Norway faces England or Mexico next, while France meets Morocco and Argentina meets Egypt; those paths keep Haaland narrowly behind Messi and Mbappe rather than making him an outright runaway. Kane and Oyarzabal remain active but lose absolute probability after Haaland's completed two-goal performance. The award and its tie-breaks remain unresolved.

### q581542 — World Cup Golden Ball

| Outcome | Baseline | Update |
|---|---:|---:|
| Kylian Mbappe | 0.255 | **0.255** |
| Lionel Messi | 0.225 | **0.225** |
| Harry Kane | 0.125 | **0.125** |
| Michael Olise | 0.125 | **0.125** |
| Erling Haaland | — | **0.115** |
| Lamine Yamal | 0.085 | omitted into residual, still active |

The [Norway–Brazil result, July 5](https://www.aljazeera.com/sports/2026/7/5/haaland-scores-twice-as-norway-stun-brazil-2-1-in-world-cup-2026-last-16) supplies tournament-performance evidence beyond the scoring table: two decisive goals carried Norway past Brazil and into its first World Cup quarterfinal. Haaland therefore enters the distribution at 0.115. This is not a mechanical copy of the Golden Boot distribution; Mbappe and Messi remain ahead. Yamal has not been eliminated and Spain's match remains unplayed, but he falls outside the five-name cap as Haaland becomes a stronger award candidate.

### q607314 — MLB All-Star Game MVP

| Outcome | Baseline | Update |
|---|---:|---:|
| Shohei Ohtani | 0.080 | **0.090** |
| Yordan Alvarez | 0.070 | **0.085** |
| Kyle Schwarber | 0.065 | **0.060** |
| Bobby Witt Jr. | 0.055 | **0.075** |
| Junior Caminero | 0.045 | **0.065** |

The [AP full roster list, July 5](https://apnews.com/article/mlb-all-star-game-ranger-suarez-baseball-los-angeles-dodgers-93e105b8743c56f3fc0d1facd2c31e82) and [CBS's complete AL/NL roster report](https://www.cbssports.com/mlb/news/2026-mlb-all-star-game-rosters-unveiled/) explicitly confirm all five displayed players:

- Ohtani — NL starting DH.
- Alvarez — AL starting DH.
- Schwarber — NL reserve.
- Witt — AL starting shortstop.
- Caminero — AL starting third baseman.

This removes their non-selection risk and trims the residual assigned to non-selected or withdrawn alternatives. The four starters receive modest increases; Schwarber falls slightly because a reserve role generally provides fewer MVP opportunities. Applying the Beth Mooney lesson, the reports were inspected for the **actual full roster names** rather than inferring eligibility from statistics. These rosters are **not** called an official MVP nominee shortlist, and no MVP has been selected yet. CBS displayed a July 4 evening timestamp; its roster details are covered by the July 5 AP roster list as well.

### q897546 — German MotoGP Grand Prix winner

| Outcome | Baseline | Update |
|---|---:|---:|
| Marc Marquez | 0.320 | **0.290** |
| Jorge Martin | 0.205 | **0.220** |
| Ai Ogura | 0.115 | **0.120** |
| Fabio Di Giannantonio | 0.115 | **0.120** |
| Marco Bezzecchi | 0.075 | **0.080** |

[Sky Sport's July 5 interview](https://sport.sky.it/motogp/video/2026/07/05/marc-marquez-ducati-mondiale-motogp-intervista-1109705) quotes Marquez saying he must work on his body and make a physical step, while his bike, team and head are fine. He plans shorter holidays and hopes to fight for the Sachsenring podium, a circuit where he has nine top-class wins. The explicit physical limitation causes a modest reduction for the July 10–12 event. The favourable circuit and podium target mean this is **not** a withdrawal or a severe downgrade. No German MotoGP qualifying, Sprint or race is claimed to have happened.

## Material no-change and unresolved-event checks

- **World Cup fixtures:** Portugal–Spain, USA–Belgium and Argentina–Egypt were not verified as July 5 results. The [USA Today schedule](https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/05/world-cup-games-live-scores-updates-brazil-norway-england-mexico/90808614007/) lists the first two on **July 6** and Argentina–Egypt on July 7. England–Mexico was the late July 5/early July 6 UTC fixture; the capped evidence was preview/live material, so its result is not assumed. Consequently q935518's Spain, Portugal and United States baselines, q457239, and q199448 remain unchanged.
- **q241292 — World Cup champion:** none of the five displayed countries played July 5. Brazil was outside that displayed five and is now eliminated; Norway strengthens within residual probability after reaching the quarterfinal. No token title update is generated merely to repeat the bracket result.
- **q592683 — third-place playoff:** none of the displayed Argentina, France, Spain or England candidates was eliminated July 5. Norway remains in other eligible probability after beating Brazil. No semifinal has occurred, so no semifinal loser or third-place matchup is known.
- **q24813 — Tour stage 11:** the [July 5 stage-2 result](https://www.bbc.com/sport/cycling/articles/cn4rrm3jjndo) confirms Isaac del Toro won the hilly finish ahead of Pogacar, Evenepoel and Vingegaard. The [full classification](https://www.directvelo.com/actualite/130122/tour-de-france-et-2-classements) lists Philipsen, Merlier, Pedersen and De Lie as finishers in their respective delayed groups. Time lost on this uphill stage does not directly measure their later sprint condition. No new displayed-candidate withdrawal was verified, so stage-11 probabilities remain unchanged.
- **Other active F1 questions:** Hungary, Dutch, Italian, Spanish and Azerbaijan races have no new event-specific grid or completed result; Britain's outcome is not copied into every long-range race forecast. The Bahrain replacement-venue check found no fresh verified announcement. q747581 is excluded as resolved to Leclerc without altering its earlier forecast.
- **q981188 — LeBron James:** a [July 5 report](https://www.si.com/nba/heat/onsi/lebron-miami-heat-reunion-watch-strap-in-for-a-long-ride-on-the-rumor-mill-01kwr2fq905v) quotes agent Rich Paul saying the decision is unlikely in the next few days and that James is taking his time. This is schedule uncertainty, not a materially different team choice or probability signal. No team was announced, so the distribution remains unchanged.
- **q875467 — highest Premier League incoming fee:** the focused July 5 check produced no verified completed signing that displaces Elliot Anderson or establishes a larger fee. Search absence is not treated as proof of a non-transfer, so no probability update is inferred.
- **Wimbledon unplayed rounds:** Keys–Noskova and the bottom-half men's fourth rounds remain unplayed in the considered evidence. All verified quarterfinalists must still win their remaining matches; neither a semifinal nor final has been treated as completed.
- **Award discipline:** q799550 is resolved to unlisted Beth Mooney and excluded. For All-Star MVP, official roster members were named explicitly; no unsupported MVP nominee list or winner was invented.

This delta contains **nine material updates across active qids**. It is not a submission or merged registry.
