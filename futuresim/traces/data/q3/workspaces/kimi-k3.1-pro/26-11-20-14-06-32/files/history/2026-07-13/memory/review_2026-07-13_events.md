# Events/sports approach-window review — 2026-07-13

Scope: only qids 24813, 26225, 906651, 674079, 442417, 131869. All six exact market rows were checked and were `is_resolved=False`. News was capped at 2026-07-13; no future result or undated page was used. Nine news searches total. `next_day` was not called.

## Accepted submissions (exact payloads)

### 24813 — Tour de France stage 11
Old: `{"Tim Merlier":0.33,"Olav Kooij":0.17,"Jasper Philipsen":0.12,"Biniam Girmay":0.11,"Max Kanter":0.07}` (residual 0.20).
Accepted payload:
`{"question_id":"24813","outcomes":{"Tim Merlier":0.4,"Olav Kooij":0.18,"Biniam Girmay":0.13,"Jasper Philipsen":0.09,"Max Kanter":0.05}}`
Acceptance: `Prediction recorded for question 24813: {'Tim Merlier': 0.4, 'Olav Kooij': 0.18, 'Biniam Girmay': 0.13, 'Jasper Philipsen': 0.09, 'Max Kanter': 0.05}`. Named sum 0.85; residual 0.15.
Evidence: BBC's dated stage-8 report (11 July) has Merlier winning a second straight bunch sprint, Girmay second, Kooij third, Philipsen fourth and Kanter ninth. Cyclist's rest-day review (13 July) says Merlier was dominant on stages 7–8 and Kooij was the only other bunch-sprint winner; Philipsen had not finished above fourth. BBC/AP (12 July) establish that intervening stage 9 was a heat-shortened hilly breakaway contest won by Mathieu van der Poel, not evidence of a stage-11 winner. The 13 July field/form reports contained no withdrawal of the five named sprinters. Stage 10 and stage 11 remained unplayed, and no GC result was substituted for a stage result.

### 906651 — men's outdoor mile WR holder after London Diamond League
Old: `{"Hicham El Guerrouj":0.82,"Josh Kerr":0.1,"Yared Nuguse":0.06,"Cole Hocker":0.005,"Jakob Ingebrigtsen":0.005}` (residual 0.01).
Accepted payload:
`{"question_id":"906651","outcomes":{"Hicham El Guerrouj":0.79,"Josh Kerr":0.12,"Yared Nuguse":0.07,"Hobbs Kessler":0.01}}`
Acceptance: `Prediction recorded for question 906651: {'Hicham El Guerrouj': 0.79, 'Josh Kerr': 0.12, 'Yared Nuguse': 0.07, 'Hobbs Kessler': 0.01}`. Named sum 0.99; residual 0.01.
Evidence: FloTrack and BBC (both 13 July) confirm Kerr's 18 July record attempt and list Kerr, Nuguse and Kessler in the announced mile field. The full field contains neither Hocker nor Ingebrigtsen; Kessler replaces those non-entered names as the next plausible listed contender. FloTrack reports Zan Rudolf and Brannon Kidder as expected pacemakers, Kerr as relatively fresh, and Nuguse in strong form but possibly over-raced. The standing mark remains El Guerrouj's 3:43.13 (1999), so an extraordinarily difficult record retains most probability. No reported race result exists yet; an event entry or eventual win was not treated as a world record. No cancellation was reported in the dated coverage.

### 674079 — Dricus du Plessis vs Kamaru Usman
Old: `{"Dricus du Plessis":0.684,"Kamaru Usman":0.296}` (residual 0.02).
Accepted payload:
`{"question_id":"674079","outcomes":{"Dricus du Plessis":0.669,"Kamaru Usman":0.311}}`
Acceptance: `Prediction recorded for question 674079: {'Dricus du Plessis': 0.669, 'Kamaru Usman': 0.311}`. Named sum 0.98; residual 0.02.
Evidence: UFC's official 10 July update still identifies du Plessis–Usman as the 18 July Oklahoma City middleweight headliner; disclosed injuries/removals concern other bouts. Current odds located 13 July (article bylined 12 July) were -240/+205, versus the earlier -260/+220. Raw implied probabilities 0.705882 and 0.327869 de-vig to 0.682843/0.317157; multiplying by 0.98 gives the accepted rounded 0.669/0.311 distribution. No main-event injury or withdrawal was found.

### 131869 — India's first fifty in Zimbabwe T20I series
Old: `{"Abhishek Sharma":0.4,"Ishan Kishan":0.14,"Shreyas Iyer":0.1,"Vaibhav Sooryavanshi":0.1,"Prabhsimran Singh":0.05}` (residual 0.21).
Accepted payload:
`{"question_id":"131869","outcomes":{"Abhishek Sharma":0.38,"Ishan Kishan":0.15,"Shreyas Iyer":0.13,"Vaibhav Sooryavanshi":0.12,"Tilak Varma":0.08}}`
Acceptance: `Prediction recorded for question 131869: {'Abhishek Sharma': 0.38, 'Ishan Kishan': 0.15, 'Shreyas Iyer': 0.13, 'Vaibhav Sooryavanshi': 0.12, 'Tilak Varma': 0.08}`. Named sum 0.86; residual 0.14.
Evidence: ICC (6 and 12 July) gives the actual touring squad, with all four retained batters available. Ravi Bishnoi replaces only injured bowler Varun Chakaravarthy. Indian Express (6 July) and the reported fourth-England-T20I XI (9 July) establish Abhishek and Sooryavanshi as the opening pair, Ishan at No. 3 and first-choice wicketkeeper, and Shreyas/Tilak following. Prabhsimran is a touring reserve wicketkeeper, not ruled out; he was removed from the five-name list because regular No. 5 and vice-captain Tilak Varma is a stronger live candidate. Recent completed England-series scores include Abhishek 59 and Shreyas 68 in the opener, Ishan 49 in the second, Shreyas 80* in the fourth, and Ishan 56/Tilak 53 in the fifth (dated Tribune, Times of India, Daily Jagran and series report through 12 July). The Zimbabwe series starts 23 July; no qualifying Zimbabwe-series fifty has occurred.

## Deliberate no-change decisions

### 26225 — Morgan Rogers destination, conditional on leaving Villa
Unchanged exact distribution: `{"Arsenal":0.8,"Manchester United":0.065,"Chelsea":0.05,"Manchester City":0.03,"Liverpool":0.015}`; named sum 0.96, residual 0.04.
Dated reporting through 13 July still says Arsenal are the top suitor and player-side terms are agreed in principle/advanced, but Fabrizio Romano's 12 July remarks reported 13 July explicitly say club-to-club work remains and Villa demand £130m. A reported 13 July Villa move for Johan Manzambi is not a Rogers transfer. No official completed permanent transfer was found. The new reports corroborate rather than materially alter the conditional Arsenal estimate, so no submission was made.

### 442417 — Typhoon Noul's first mainland-China July landfall province
Unchanged exact distribution: `{"Guangdong":0.07,"Fujian":0.05,"Hainan":0.04,"Zhejiang":0.025,"Guangxi":0.015}`; named sum 0.20, residual 0.80.
No named Typhoon Noul was identified by the cutoff. JMA-derived reporting dated 13 July identifies Haishen as typhoon No. 11 east of the Philippines and Bavi as No. 9 inland over Anhui; Xinhua/CMA reporting likewise discusses Bavi. The exact-Noul follow-up returned no articles. Bavi's Zhejiang/Fujian/mainland track was not transplanted to Noul, and no Noul movement or landfall was fabricated. Absence of a named storm does not itself materially revise this conditional province distribution, so no submission was made.

## Search and error ledger (9 calls)

1. `2026 Tour de France stage 10 July 12 13 results Tim Merlier Olav Kooij Jasper Philipsen Biniam Girmay Max Kanter withdrawals injuries stage 11 Vichy Nevers` — 3 chunks; stage-8/rest-day/withdrawal evidence.
2. `Morgan Rogers Arsenal agreement transfer Aston Villa fee official signed July 2026` — 9 chunks; player-side and fee status, no completed official transfer.
3. `London Diamond League July 18 2026 men's mile start list entries pacing world record Josh Kerr Yared Nuguse Jakob Ingebrigtsen Cole Hocker` — 6 chunks; full entries, pacing, form and 3:43.13 target.
4. `UFC Fight Night Oklahoma City July 18 2026 Dricus du Plessis Kamaru Usman main event official injury odds` — 3 chunks; official card status and odds.
5. `Typhoon Noul 2026 JMA CMA July 13 formation numbered tropical storm China landfall forecast` — 6 chunks; current named systems were Haishen/Bavi, not Noul.
6. `India squad Zimbabwe T20I series July 23 2026 Abhishek Sharma Ishan Kishan Shreyas Iyer Vaibhav Sooryavanshi Prabhsimran Singh injuries opening` — 10 chunks; actual squad and injury replacement.
7. `Tour de France 2026 stage 9 results July 12 stage 11 Vichy Nevers sprint preview Merlier Kooij Girmay Philipsen Kanter Mads Pedersen abandon injury rest day July 13` — 5 chunks; completed stage 9 and rest-day sprint form.
8. `India England T20 July 2026 Abhishek Sharma Vaibhav Sooryavanshi Ishan Kishan Shreyas Iyer Tilak Varma scores opening batting order injury Zimbabwe tour July 13` — 8 chunks; current batting XIs and recent scores.
9. `"Noul" typhoon July 2026 JMA CMA tropical cyclone number after Haishen` — no articles found (recorded as an empty result, not a tool error).

No search-tool errors and no submission errors. Four accepted forecast calls, one per changed qid; two deliberate unchanged qids (26225, 442417). No other qid was worked or submitted.
