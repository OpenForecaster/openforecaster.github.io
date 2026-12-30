# World Cup material-update review — simulated 2026-06-29

Scope: exactly qids **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 524604**. Read both June 29 daily briefs, all nine exact `market.csv` records/criteria/current predictions, and `review_2026-06-28_worldcup.md`; rechecked every criterion immediately before submission. Used **11 date-capped news searches**, all with `to_date=2026-06-29`. Used no evidence published after June 29, researched no other qids, made no `next_day` call, and did not edit `market.csv` or `predictions/`.

## Verified shared evidence

### Completed, live and upcoming knockout matches

- **Completed: Brazil 2-1 Japan.** FIFA's June 29 match report confirms Kaishu Sano scored for Japan in the 29th minute, Casemiro equalized in the 56th, and substitute Gabriel Martinelli won it for Brazil at 90+5. Brazil advances to the July 5 Round-of-16 match against the Ivory Coast-Norway winner; Japan is eliminated. AP independently confirms the late 2-1 result. ESPN reports Brazil led xG 1.72-0.23 after dominating the second half, but the very late winner and poor first half do not support treating survival as a large form upgrade. Sources: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/brazil-japan-review-highlights ; https://apnews.com/article/world-cup-brazil-japan-score-d5c025da2efeaf08a6b7c694b8e6534e ; https://www.espn.com/football/match/_/gameId/760487
- **No other new final score was treated as completed.** The best June 29-capped Germany-Paraguay coverage is a **live**, not final, report: Julio Enciso put Paraguay ahead and Kai Havertz equalized; FOX's latest timestamp was 5:52 p.m. ET with Germany still seeking a winner. No eliminated team or final scorer total is inferred from that live match. Source: https://www.foxsports.com/live-blog/soccer/germany-paraguay-live-updates-score-2026-world-cup
- **Netherlands-Morocco was upcoming**, scheduled for 9 p.m. ET Monday in Monterrey / 01:00 UTC June 30. FIFA still showed Match 75 as a future fixture, and ESPN had it as a live-score/upcoming page rather than a result. Canada therefore still lacks a confirmed Round-of-16 opponent. Sources: https://www.fifa.com/en/match-centre/match/17/285023/289287/400021522 ; https://www.espn.com/soccer/match/_/gameId/760488/morocco-netherlands
- The June 28-updated Sky results schedule lists **South Africa 0-1 Canada** and **Brazil 2-1 Japan**, while Germany-Paraguay, France-Sweden, Ivory Coast-Norway, Mexico-Ecuador, England-DR Congo and the other later fixtures remain scheduled. No third-round-of-32 winner was invented from a preview or live headline. https://www.skysports.com/football/news/12040/13481245/world-cup-2026-fixture-schedule-and-uk-kick-off-times-day-by-day-breakdown-of-all-104-matches-including-england-scotland
- Brazil's actual route remains **M76 winner -> M91 -> Miami quarterfinal M99 -> Atlanta semifinal M102**. Thus its completed win directly affects Atlanta, champion, the loss-in-semifinal-then-win-third-place event, and Vinicius's tournament-award prospects; it does not reroute any Boston, Dallas or Kansas City candidate. FIFA bracket retained from the prior verified review: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/knockout-stage-match-schedule-bracket

### Brazil fitness, cards and awards

- Raphinha remains injured but Ancelotti awaits his possible Round-of-16 return. **Lucas Paqueta and Casemiro both came off with pain and require assessment**; this tempers the mechanical benefit of Brazil's survival. Casemiro subsequently described his own issue as adductor pain/cramp and said it was nothing serious, so it is not treated as a confirmed significant injury or certain absence. Sources: Folha's June 29 post-match report https://www1.folha.uol.com.br/esporte/2026/06/ancelotti-celebra-reacao-do-time-e-forca-demonstrada-em-virada-sofrimento-e-normal.shtml ; O Globo's player-quote report https://oglobo.globo.com/esportes/copa-do-mundo-2026/noticia/2026/06/29/apos-ser-substituido-com-dores-casemiro-diz-que-esta-bem-caimbra-nada-de-mais.ghtml
- Casemiro and Danilo were booked against Japan, but a June 29 explanation of the amended 2026 rules says **group-stage yellow cards were cleared before the knockouts**. Neither is suspended for the Round of 16; another booking there would endanger quarterfinal availability. This avoids incorrectly applying the generic pre-match yellow-warning heuristic. https://ndmais.com.br/futebol/por-que-novo-cartao-amarelo-nao-suspende-dupla-nas-quartas/
- The June 29 AP scoring table remains **Messi 6; Mbappe, Haaland, Vinicius and Dembele 4 each**, followed by Wissa/Kane/Just and others on 3. Vinicius did not score against Japan, although he nearly scored when Suzuki pushed his attempt onto the post. Casemiro and Martinelli supplied Brazil's goals, and Casemiro was Player of the Match; that individual-match honor is not substituted for the tournament-wide Golden Ball criterion. https://apnews.com/article/jonathan-david-fifa-world-cup-united-states-germany-soccer-571031201d5b5d8b83c2fe3a477b4a85 ; FIFA match report above.
- Vinicius's certain continued participation is material for the Golden Ball, while for the Golden Boot the benefit of surviving is substantially offset by using a match without narrowing Messi's two-goal lead. The Boot forecast therefore remains unchanged rather than making a cosmetic move.
- For France, Saliba is now expected to return, but Deschamps also said Thuram is unlikely with a minor muscle injury and Kante is a doubt. These changes broadly offset rather than justify repricing all France positions. AFP/France 24: https://www.france24.com/en/live-news/20260629-france-wary-of-sweden-side-with-nothing-to-lose-at-world-cup

### Final referee

- A targeted June 29-capped search found only the general tournament officials panel and background on candidates, **not FIFA's official final match appointment**. ESPN's explainer says individual match appointments are normally confirmed only 24-48 hours beforehand. No final referee is inferred from a panel list or an earlier match assignment. Sources: https://inside.fifa.com/refereeing/media-releases/fifa-world-cup-2026-match-referees-appointed ; https://global.espn.com/football/story/_/id/48964271/world-cup-2026-referees-complete-list-officials-var-teams

## Materially changed forecasts — exact actual acceptances

Each revised vector has exactly five outcomes and sums to <=1.0. Residual mass remains available for unlisted, still-eligible candidates. Japan receives no listed probability: it is now eliminated, and none of the accepted top-five vectors retains Japan as a candidate.

1. **439898 — Atlanta semifinal**
   - Old: `{"Argentina":0.345,"England":0.18,"Brazil":0.14,"Colombia":0.12,"Mexico":0.04}` (sum 0.825)
   - New: `{"Argentina":0.345,"England":0.18,"Brazil":0.18,"Colombia":0.12,"Mexico":0.04}` (sum 0.865)
   - Rationale: Brazil is certain to occupy the M91 side of its Miami/Atlanta route. The 4-point rise is less than a pure survival rescaling because the win required a stoppage-time turnaround and Paqueta/Casemiro now need assessment.
   - Accepted exactly: `Prediction recorded for question 439898: {'Argentina': 0.345, 'England': 0.18, 'Brazil': 0.18, 'Colombia': 0.12, 'Mexico': 0.04}`

2. **241292 — World Cup champion**
   - Old: `{"Argentina":0.22,"France":0.21,"Spain":0.135,"England":0.11,"Brazil":0.1}` (sum 0.775)
   - New: `{"Argentina":0.22,"France":0.21,"Spain":0.135,"England":0.11,"Brazil":0.13}` (sum 0.805)
   - Rationale: Brazil completed its first knockout hurdle and Japan can no longer win the title. The form and midfield-fitness caveats moderate the upward adjustment.
   - Accepted exactly: `Prediction recorded for question 241292: {'Argentina': 0.22, 'France': 0.21, 'Spain': 0.135, 'England': 0.11, 'Brazil': 0.13}`

3. **592683 — third-place playoff**
   - Old: `{"Argentina":0.13,"England":0.085,"France":0.085,"Spain":0.07,"Brazil":0.05}` (sum 0.420)
   - New: `{"Argentina":0.13,"England":0.085,"France":0.085,"Spain":0.07,"Brazil":0.065}` (sum 0.435)
   - Rationale: this is not a generic 'better team means more bronze' adjustment. Brazil's completed survival raises the joint probability that it reaches a semifinal, loses there, and wins the playoff. The semifinalists and losers remain unknown.
   - Accepted exactly: `Prediction recorded for question 592683: {'Argentina': 0.13, 'England': 0.085, 'France': 0.085, 'Spain': 0.07, 'Brazil': 0.065}`

4. **581542 — Golden Ball**
   - Old: `{"Lionel Messi":0.33,"Kylian Mbappe":0.23,"Vinicius Junior":0.1,"Lamine Yamal":0.09,"Ousmane Dembele":0.09}` (sum 0.840)
   - New: `{"Lionel Messi":0.33,"Kylian Mbappe":0.23,"Vinicius Junior":0.115,"Lamine Yamal":0.09,"Ousmane Dembele":0.09}` (sum 0.855)
   - Rationale: Vinicius retains up to four possible remaining matches and nearly scored, but the advance rather than a dominant individual scoring display drives the modest increase. Casemiro's match award is not treated as a tournament award resolution.
   - Accepted exactly: `Prediction recorded for question 581542: {'Lionel Messi': 0.33, 'Kylian Mbappe': 0.23, 'Vinicius Junior': 0.115, 'Lamine Yamal': 0.09, 'Ousmane Dembele': 0.09}`

## Deliberately unchanged — no submission

- **199448 — Boston quarterfinal**: unchanged `{"France":0.26,"Germany":0.22,"Netherlands":0.14,"Morocco":0.06,"Canada":0.05}` (sum 0.730). Germany-Paraguay is only live; Netherlands-Morocco and France-Sweden have not produced a result. Canada's next opponent remains undetermined.
- **457239 — Kansas City quarterfinal**: unchanged `{"Argentina":0.305,"Colombia":0.26,"Switzerland":0.055,"Cape Verde":0.005}` (sum 0.625). No new completed match on this branch changes eligibility or route.
- **935518 — July 14 first semifinal**: unchanged `{"France":0.325,"Spain":0.23,"Netherlands":0.08,"Germany":0.06,"Portugal":0.05}` (sum 0.745). No new completed route result; France's Saliba improvement is offset by new attacking/midfield doubts.
- **201629 — Golden Boot**: unchanged `{"Lionel Messi":0.37,"Kylian Mbappe":0.25,"Vinicius Junior":0.115,"Ousmane Dembele":0.105,"Erling Haaland":0.1}` (sum 0.940). The five listed candidates' goal totals are unchanged; Vinicius's survival and scoreless match have offsetting effects.
- **524604 — final referee**: unchanged `{"Szymon Marciniak":0.15,"Francois Letexier":0.125,"Danny Makkelie":0.09,"Istvan Kovacs":0.09,"Slavko Vincic":0.09}` (sum 0.545). No official FIFA final-appointment reporting was found.

## Submission audit

- Exact accepted qids, in call order: **439898, 241292, 592683, 581542**.
- Each of those qids was submitted **exactly once**. Failed/errored submissions: **none**. Retries: **none**. Duplicate submissions: **none**.
- Unchanged qids, with no calls: **199448, 457239, 935518, 201629, 524604**.
- No unassigned qid was submitted and no date advancement was requested.
