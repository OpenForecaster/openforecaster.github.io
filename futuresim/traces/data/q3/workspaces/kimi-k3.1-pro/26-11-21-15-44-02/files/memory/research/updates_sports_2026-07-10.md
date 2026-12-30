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

[Muchova says she is healthy](https://www.thepraguepost.cz/Sports/696369-finally-healthy-music-lover-muchova-eyes-wimbledon-glory.html), apart from the historical injury context and managed grass-allergy treatment already incorporated. These offsetting facts leave the original narrow Muchova lead intact; nothing establishes a new withdrawal, injury or Saturday final result.

### q439898 and other Atlanta route

**No change: Argentina 0.32 / England 0.29 / Norway 0.20 / Switzerland 0.19.** France-Spain belongs to the separate first semifinal, not Atlanta. Argentina-Switzerland and England-Norway both remain Saturday quarterfinals; no Atlanta semifinalist or semifinal result is inferred. The Spain result therefore does not enter q439898.

## Other event-specific updates

### q24813 — Tour de France stage 11

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Tim Merlier | 0.245 | **0.310** |
| Jasper Philipsen | 0.265 | **0.220** |
| Mads Pedersen | 0.190 | **0.170** |
| Biniam Girmay | 0.060 | **0.090** |
| Olav Kooij | 0.140 | **0.100** |

**Date correction supported by multiple actual reports:** Friday July 10 was **stage 7**, not stage 6. Thursday July 9 was the Tourmalet **stage 6 mountain stage**. Neither is stage 11.

[Merlier won Friday's stage 7 Bordeaux sprint](https://www.cyclingnews.com/pro-cycling/racing/tour-de-france-tim-merlier-banishes-bunch-in-bordeaux-for-stage-7-sprint-victory/), with **Waerenskjold second, Girmay third, Philipsen fifth, Pedersen ninth and Kooij 23rd**. Merlier won despite lead-out rider Bert Van Lerberghe abandoning before the stage, materially supporting his finishing strength. Philipsen's train delivered him too early and he faded; Kooij was out of position; Girmay's podium raises his chance. [BBC independently confirms the top ten](https://www.bbc.com/sport/cycling/articles/cjrgw4nd9r2o). Torstein Traeen withdrew after Thursday's crash with concussion and rib fractures, but he is not one of the displayed sprint candidates and his withdrawal is not misused as a sprinter result. The changes are deliberately bounded; five names sum to **0.890**, leaving **0.110** for Waerenskjold and others. Stage 11's winner remains unknown.

### q897546 — German MotoGP main race Sunday

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Marc Marquez | 0.300 | **0.380** |
| Jorge Martin | 0.225 | **0.190** |
| Fabio Di Giannantonio | 0.125 | **0.135** |
| Ai Ogura | 0.120 | **0.120** |
| Marco Bezzecchi | 0.080 | **0.055** |

[Official Friday Practice results](https://www.motogp.com/en/news/2026/07/10/marc-marquez-asserts-sachsenring-strength-with-friday-p1/1076925): **Marc Marquez first, Raul Fernandez second, Di Giannantonio third, Ogura sixth, Bezzecchi seventh, Martin eighth**. All five forecast riders reached Q2 directly. [Marc's small FP1 Turn-3 fall caused no problem](https://www.motogp.com/en/news/2026/07/10/fernandez-pips-marc-marquez-to-friday-morning-top-spot-in-germany/1076924), and he recovered strongly, so it is not an injury downgrade.

[Bezzecchi reported pain in his back, chest and ankles](https://www.gpone.com/en/2026/07/10/motogp/bezzecchi-ill-have-to-grit-my-teeth-my-whole-body-hurts.html) after Assen and said he felt physically drained, justifying his reduction despite direct Q2 qualification. Martin said he lacked corner pace and remains short of the victory fight; Ogura improved markedly to sixth. [The Race confirms the full order](https://www.the-race.com/motogp/what-happened-on-motogp-practice-day-at-german-gp/). These are **Friday-practice probabilities only**: Saturday qualifying and Sunday's main race have not happened.

### q607314 — MLB All-Star Game MVP

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Shohei Ohtani | 0.090 | withdrawn; eliminated as a participant |
| Yordan Alvarez | 0.085 | **0.120** |
| Bobby Witt Jr. | 0.075 | **0.100** |
| Junior Caminero | 0.065 | **0.085** |
| Kyle Schwarber | 0.060 | **0.080** |
| Ivan Herrera | unlisted | **0.015** |

[Ohtani withdrew Friday with left-knee inflammation](https://www.usatoday.com/story/sports/mlb/columnist/bob-nightengale/2026/07/10/shohei-ohtani-injury-mlb-all-star-game/90881068007/) and will not travel to Philadelphia, despite continuing as the Dodgers' regular-season designated hitter. [Ivan Herrera is his selected NL DH replacement](https://www.sportingnews.com/us/mlb/st-louis-cardinals/news/ivan-herrera-earns-first-all-star-selection-after-shohei-ohtani-withdrawal/a6dfbd2289b199fe64dc3884), making him a genuine but low-share candidate. [Nick Martinez and Ceddanne Rafaela replace Ranger Suarez and Aaron Judge](https://www.si.com/mlb/rays/onsi/rays-pitcher-named-al-all-star-replacement-for-ranger-suarez), while Caminero remains an AL starter. Ohtani is removed rather than assigned residual probability; Herrera is added without using regular-season hitting as an All-Star Game result. This remains a non-exhaustive five-name distribution and supplies no MVP result.

## Checked but unchanged / no qualifying event

- **q981188 LeBron James:** current odds distribution unchanged. [Curry's July 10 recruitment comments](https://www.straitstimes.com/sport/stephen-curry-has-a-simple-pitch-to-entice-lebron-james-to-join-golden-state-warriors) explicitly say the decision is up to James and mention ten possible serious contenders. This is a pitch, **not James's required public team choice**.
- **Active target transfers:** bounded searches found no qualifying completed move for the target players. The [July 10 done-deal tracker](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/transfer-news-every-done-deal-official-confirmed-completed-signing-europe-today-10-july-2026) lists Bruno Guimaraes and Morgan Rogers only as Arsenal discussions and Yan Diomande's PSG preference, not completed transfers. Its completed Friday deals affect other players. Speculation or preference is excluded under the literal criteria.
- **q674079 UFC Oklahoma City:** unchanged **Dricus du Plessis 0.75 / Kamaru Usman 0.225** on current evidence. Bounded July 9-10 local searches and a targeted date-capped search found no obvious changed main-event card and no fight result. No general UFC research was expanded beyond that check.
- The search found no late Friday result for Argentina-Switzerland, England-Norway, the women's final, Tour stage 11, MotoGP qualifying/main race, or the MLB All-Star Game. None has been advanced by preview evidence.

## Parent secondary amendment — q524604 final referee

| Outcome | Probability |
|---|---:|
| Maurizio Mariani | **0.170** |
| Slavko Vinčić | **0.075** |
| Clément Turpin | **0.065** |
| István Kovács | **0.065** |
| François Letexier | **0.050** |
| Live field omitted by cap, including Szymon Marciniak | remaining 0.575 |

An independent date-capped July 10 MCP search located [Football Italia's 18:19 report](https://football-italia.net/clattenburg-mariani-2026-world-cup-final-upset/). It names **Maurizio Mariani** as the favourite for the World Cup final, based on comments by former refereeing analyst Mark Clattenburg. Italy failed to qualify, making Mariani a neutral option; his experience includes a recent European club final and the 2025 Under-20 World Cup final, plus three matches this World Cup. The item is a credible selection-intelligence report, **not FIFA's official appointment**. Clattenburg himself discusses why an Italian appointment could be controversial. Mariani therefore receives a modest 0.17 rather than an inflated official-app appointment probability, and a broad 0.575 live field is retained.

The same report notes that a final referee cannot be from a participating country. French Turpin and Letexier are reduced from their respective 0.105/0.08 prior probabilities to **0.065/0.05** because France's confirmed semifinal place and current 0.60 France semifinal-win assessment make France substantially more likely to reach the final. This is a conditional-neutrality recalibration, not a statement that FIFA has formally excluded either official. Vinčić and Kovács retain their previous modest chance, while Marciniak and other officials remain valid live answers in the broad field omitted by the five-name cap. The new entry is the eighth sports material change, in addition to the four unchanged evidence records explicitly filtered from the manifest by baseline comparison.
