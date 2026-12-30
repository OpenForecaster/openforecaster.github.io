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

The [Norway–Brazil result, July 5](https://www.aljazeera.com/sports/2026/7/5/haaland-scores-twice-as-norway-stun-brazil-2-1-in-world-cup-2026-last-16) supplies tournament-performance evidence beyond the scoring table: two decisive goals carried Norway past Brazil and into its first World Cup quarterfinal. Haaland therefore enters the distribution at 0.115. This is not a mechanical copy of the Golden Boot distribution; Mbappe and Messi remain ahead. Yamal has not been eliminated and Spain's match remains unplayed, but he falls out
[...truncated]