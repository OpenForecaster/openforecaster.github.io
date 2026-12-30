# Sports evidence review — 2026-07-10

## Scope and status

- Evidence cutoff is **2026-07-10**. Forecast numbers below are **proposals**, not newly observed results. The baseline is `/agent/workspace/memory/submissions_2026-07-10.json`; exact resolution criteria were checked in `/agent/workspace/memory/questions.json`.
- These are evidence-only updates. No forecast was submitted and `next_day()` was not called. Neither the baseline nor earlier files was modified.
- **Resolved exclusions:** q985440 **Alexander Zverev** and q446236 **Zhejiang** are absent from the JSON and must not be updated. Zverev's completed match is used only to support still-live q742225.
- The accompanying JSON contains **12 evidence entries, eight genuine forecast changes and four exact-baseline no-change evidence assessments**. q201629, q581542, q457239 and q846335 explicitly retain the old probabilities. The validator checks every entry's source syntax and probability constraints, then keeps those four out of the changed-forecast manifest; they remain here and in the evidence JSON for the no-change rationale. The eight actual changes are q742225, q935518, q241292, q592683, q524604, q24813, q897546 and q607314. q592683 includes the parent coherence revision above; q524604 is the parent secondary update described below. Every evidence entry has one to five real answers, finite positive absolute probabilities summing to at most one, and source arrays dated no later than today.

## Wimbledon men — q742225

### Both semifinals are complete: Sinner versus Zverev on Sunday

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Jannik Sinner | 0.655 | **0.760** |
| Alexander Zverev | 0.190 | **0.240** |
| Novak Djokovic | 0.130 | eliminated |
| Arthur Fery | 0.025 | eliminated |

[Zverev beat Fery 7-6(0), 6-2, 6-4](https://www.upi.com/Sports_News/2026/07/10/england-Alexander-Zverev-Arthur-Fery-Wimbledon/2961783696657/) in two hours 14 minutes. He led winners **44-16** and aces **9-5**, converting four of eight break chances. This independently confirms the supplied q985440 resolution while removing Fery from the men's title field.

[Sinner then beat Djokovic 6-4, 6-4, 6-4](https://www.bbc.com/sport/tennis/articles/c04y0pyqk6zo) in two hours 20 minutes. He faced only one break point, saved it with an ace, hit **40 winners against 15 unforced errors**, and served 16 aces. [NBC's report](https://www.nbcsports.com/tennis/news/jannik-sinner-beats-novak-djokovic-to-set-up-wimbledon-final-vs-alexander-zverev) establishes Sinner's **10-4 head-to-head lead**, **nine consecutive wins**, and **14 consecutive sets won** against Zverev. Sinner is defending champion and has not dropped a set since his opening match.

These are two straight-set performances of similar duration, with no new physical issue established. Sinner receives a strong but non-certain final edge from his serve/return superiority, defending-champion record and one-sided matchup history. Zverev remains live at 0.24 after excellent serving and 44 winners against Fery, plus the confidence of his recent French Open title. This is an evidence-based final assessment, **not** normalization of the previous four-player title probabilities.

## World Cup — actual Spain 2-1 Belgium

[AP verifies Spain's 2-1 win](https://apnews.com/article/spain-belgium-score-world-cup-780243a17571b6b2b26074b66feec90a) in Los Angeles. [BBC's match report](https://www.bbc.co.uk/sport/football/live/cjwgg64ennqt) gives:

- **30': Fabian Ruiz, Spain**, scoring the rebound after Thibaut Courtois stopped Dani Olmo's shot following Pedro Porro's cutback.
- **41': Charles De Ketelaere, Belgium**, heading in Timothy Castagne's right-wing cross; Castagne receives the listed assist.
- **88': Mikel Merino, Spain**, after Senne Lammens spilled Pau Cubarsi's long shot. Merino entered in the 86th minute and scored with his second touch.
- Belgium captain **Youri Tielemans was injured in the warm-up**; Amadou Onana was already out with a ruptured ACL. **Courtois went off in the 71st minute** with an apparent muscle/thigh injury. Spain did not report a corresponding new injury in the cited completed-match reports. No Spanish assist is invented for either rebound goal.

### q935518 — first semifinal winner

| Outcome | Baseline | Proposed |
|---|---:|---:|
| France | 0.60 | **0.60** |
| Spain | 0.29 | **0.40** |
| Belgium | 0.11 | eliminated |

Tuesday's pairing is now exactly **France-Spain**. France's controlled 2-0 win and favorite status, versus Spain's late winner against an injury-hit Belgium, support preserving France as a moderate 0.60 favourite. This is not eliminated-mass arithmetic; the proposed two-team set is exhaustive and sums to one. Neither semifinalist has won the semifinal yet.

### q241292 — World Cup champion

| Outcome | Baseline | Proposed |
|---|---:|---:|
| France | 0.380 | **0.380** |
| Argentina | 0.190 | **0.190** |
| Spain | 0.180 | **0.220** |
| England | 0.140 | **0.140** |
| Belgium | 0.045 | eliminated |
| Norway | previously residual | **0.040** |

The named total is **0.970**; **0.030 remains solely for Switzerland**. Spain rises from an actual route into the France semifinal, but its 0.22 title probability is correctly below its 0.40 semifinal-win share because the Spain/France winner must still win the final. France, Argentina and England are retained. Norway is explicitly restored to the five-name display. Belgium has no residual allocation. Argentina-Switzerland and England-Norway remain unplayed.

### q592683 — third-place playoff: parent coherence revision

| Outcome | Reviewer proposal | Final proposal |
|---|---:|---:|
| Spain | 0.100 | **0.300** |
| France | 0.160 | **0.240** |
| England | 0.075 | **0.170** |
| Argentina | 0.075 | **0.140** |
| Switzerland | unlisted | **0.090** |
| Norway | 0.065 | remaining 0.060 |

There are **only six live countries**: France, Spain, Argentina, Switzerland, England and Norway. The reviewed update file initially left 0.525 for Switzerland alone while all the other five outcomes were very low. That was a partial top-five display rather than treating Swiss probability as eliminated, but such a large implied omitted-team probability was poorly supported by Switzerland's own 0.19 semifinal-win assessment in q439898. France/Spain will have a semifinal loser at probability one, and the Atlanta route will provide the other semifinal loser. The small live field supports meaningful probabilities for all six, not a large unallocated residual.

This parent revision uses actual verified results and current route estimates, not an invented actual semifinal outcome. Spain's 0.30 is below its 0.60 implied loss probability against France; France 0.24 is below its 0.40 loss probability. Argentina and England remain conditional on Saturday quarterfinals. Switzerland is explicitly included at 0.09, and the entire remaining 0.06 goes to live Norway. The five displayed names total 0.94; every live country is therefore included across the display and its stated residual, all summing to one. Pairwise third-place strength is approximate rather than reported market odds, so Spain is intentionally below its roughly 0.60 semifinal-loss exposure and irrational certainty about who will take the match is avoided.

[AP confirms Spain's 2-1 win](https://apnews.com/article/spain-belgium-score-world-cup-780243a17571b6b2b26074b66feec90a); [Al Jazeera also verifies the semifinal route](https://www.aljazeera.com/sports/2026/7/10/spain-leave-it-late-to-book-semifinal-date-with-france). Belgium and Morocco have no live route and no allocated residual.

### q201629 — Golden Boot: retain current leaders

Keep **Mbappe 0.42 / Messi 0.275 / Haaland 0.15 / Kane 0.11 / Dembele 0.025**, sum **0.980**.

[The current scorer report](https://en.as.com/soccer/world-cup/spain-vs-belgium-live-online-score-stats-goals-updates-fifa-world-cup-2026-quarterfinal-f202607-n/) still lists **Mbappe eight, Messi eight, Haaland seven, Kane six, Dembele five, Oyarzabal four**. Oyarzabal did not score against Belgium and was substituted in the 79th minute. Merino's late Portugal winner and Friday's winner establish **two tournament goals**, not a total challenging the leaders. Ruiz and Merino remain outside the five-name display along with Oyarzabal and others in the **0.020 residual**. Belgium's Lukaku stays on three and is eliminated. Friday adds no leading-scorer movement that justifies moving the current probabilities.

### q581542 — Golden Ball: retain current leaders

Keep **Mbappe 0.36 / Messi 0.25 / Bellingham 0.09 / Kane 0.11 / Haaland 0.09**, sum **0.900**.

Spain's qualification creates future award opportunities but supplies no new goal by one of these five. Ruiz and Merino remain possible residual candidates; Belgium's players can no longer build a tournament case. Mbappe retains the strongest recent evidence from his actual quarterfinal goal and France's advancement. No Golden Ball winner is being inferred, and Messi/Bellingham/Kane/Haaland have not played their quarterfinals.

## Resolving tomorrow: fresh previews and no inferred results

### q457239 — Argentina-Switzerland, Saturday July 11

Retain **Argentina 0.62 / Switzerland 0.38**.

[The current AFP preview](https://www.straitstimes.com/sport/football/can-ageless-messi-keep-delivering-for-argentina-at-world-cup) confirms Argentina's five wins, Messi's goal in every match and eight-goal total, but also two draining knockout ties and continuing dependence on the 39-year-old. Switzerland again has Kobel, Xhaka and a well-drilled defense. **Johan Manzambi missed the Colombia match and remains doubtful.** [Friday's RotoWire preview](https://www.rotowire.com/soccer/article/argentina-vs-switzerland-preview-predicted-lineups-team-news-tactical-analysis-2026-world-cup-quarterfinal-121924) identifies a non-contact knee injury, three group-stage goals and two assists from Manzambi, only two Swiss shots on target over 120 minutes against Colombia, and **no confirmed Argentina injury absence**. His final availability is still not established.

A useful **illustrative, not observed**, 90-minute decomposition consistent with the retained forecast is approximately Argentina **0.47**, draw **0.27**, Switzerland **0.26**. Assigning the draw's eventual extra-time/penalty routes approximately 0.15 Argentina and 0.12 Switzerland yields the existing **0.62/0.38 advance probabilities**. That draw allowance is material because Switzerland just survived 120 goalless minutes and Argentina already needed extra time once. Draw after 90 minutes is **not** an answer to this question: its literal resolution is the team that advances, including extra time and penalties. No odds snippet is treated as a match, and the quarterfinal remains unplayed.

### q846335 — Muchova-Noskova women's final, Saturday July 11

Retain **Karolina Muchova 0.54 / Linda Noskova 0.46**.

[The detailed final preview](https://sportstar.thehindu.com/tennis/wimbledon-2026-womens-singles-final-preview-czechia-linda-noskova-karolina-muchova-h2h-records-stats/article71207102.ece) supplies genuine but balanced new performance information: Muchova won their only previous match at the 2025 US Open, defeated Krejcikova, Osaka and Gauff consecutively, and has tournament first-/second-serve point win rates of **79%/61%**, versus Noskova's **74%/57%**. Conversely, [Noskova required only **79 minutes** to win 6-4, 6-4](https://www.straitstimes.com/sport/tennis/czech-mates-linda-noskova-and-karolina-muchova-to-clash-in-wimbledon-final), while Muchova's match lasted **2h35 in 33 C heat**. Noskova also owns a tour-leading 19-4 grass record since 2025.

[Muchova says she is healthy](https://www.thepraguepost.cz/Sports/696369-finally-health
[...truncated]