# Sports update — evidence cutoff 2026-07-07

## Scope, status and result

- Reviewed the same 29 scoped qids only, using a **2026-07-07 evidence cutoff**, not the host's November date; q263626 and q754639 were not forecast or touched.
- Rechecked current `market.csv`: all 29 remain `is_resolved=False`, blank `ground_truth`, blank `options` (free-form named answers). Merged all prediction JSON files latest-per-qid, through `2026-07-06.json`, rather than relying on stale `market.csv.my_prediction`; read the completed July 6 sports ledger.
- **11 material revisions accepted: 457239, 935518, 439898, 201629, 241292, 581542, 562262, 985440, 742225, 846335, 897546. Eighteen distributions retained. Zero failed submissions.** Every submission was one active qid/distribution per call, with 1–5 real named outcomes, finite nonnegative values and sum `<=1`. All residuals are positive except the two now-exhaustive knockout-team fields explicitly noted below.
- Used **10/10** targeted `search_news` calls, all `max_results=10`, all capped `to_date=2026-07-07`; the tenth returned no matching articles. No Git, `next_day` or native web tool was used. No input records, prediction files, parent scope or other scope were edited.
- Used `news-priority-2026-07-07.json` as triage, not proof. Archive metadata alone was insufficient: visible July 8+ publication times were excluded as detailed below.

## July 7 archive audit

Read `/agent/workspace/articles/2026/07/07/articles.jsonl` null-safely using `python -I`; date-capped every reviewed item before analysis.

| Check | Count |
|---|---:|
| Total rows | 3,770 |
| Eligible through July 7 by metadata | 3,523 |
| Future metadata excluded | 247 |
| Null publication dates | 0 |
| Invalid rows | 0 |

Eligible date counts: July 1 = 5; July 2 = 9; July 3 = 6; July 4 = 6; July 5 = 9; July 6 = 469; July 7 = 3,019. Visible publication times were separately checked; several metadata-July-7 stories visible July 8 were not used.

## Completed evidence and event boundaries

### Wimbledon: separate completed R16 resumption and quarterfinals

- The AFP/Reuters roundup validly published July 7 separates three states: **Zverev resumed and completed an R16 match**, defeating Lehecka 6–4, 7–5, 3–6, 7–6(6), and next faces Fritz; **Sinner won a quarterfinal**, beating Struff 7–5, 7–6(4), 6–3; **Gauff and Muchova won women's quarterfinals**, respectively 4–6, 6–3, 6–3 over Pegula and 7–6(4), 6–4 over Osaka.
  - https://www.khaleejtimes.com/sports/tennis/gauff-and-zverev-break-new-ground-at-wimbledon-osaka-bows-out
  - Reuters, Sinner, July 7: https://www.straitstimes.com/sport/tennis/sinner-extinguishes-struffs-wimbledon-dream-to-reach-semi-finals
  - Reuters, Gauff, July 7: https://www.straitstimes.com/sport/tennis/gauff-beats-pegula-to-reach-wimbledon-semis-for-first-time
  - WTA, Muchova, July 7: https://www.wtatennis.com/news/4532083/muchova-outlasts-osaka-to-complete-grand-slam-semifinal-set-at-wimbledon
- Djokovic subsequently **completed** his quarterfinal against Auger-Aliassime in five hours 15 minutes, winning 7–6(12–10), 3–6, 6–3, 6–7(4), 7–6(10–4). The completed report at 18:54 July 7 in Globo and the 23:54 CEST Marca report confirm Sinner–Djokovic as the semifinal pairing. Bleacher Report's July 7 results report independently confirms it. FAA and Struff are eliminated; Sinner/Djokovic are not yet finalists.
  - Globo, visibly July 7, 18:54: https://ge.globo.com/tenis/noticia/2026/07/07/djokovic-supera-no-4-do-mundo-e-marca-duelo-com-sinner-na-semifinal-de-wimbledon.ghtml
  - Marca, visibly updated July 7, 23:54 CEST: https://www.marca.com/tenis/wimbledon/2026/07/07/djokovic-gana-semifinal-sinner-cinco-sets-super-tie-break-cinco-horas-15-minutos.html
  - July 7 results report: https://bleacherreport.com/articles/25452035-wimbledon-2026-results-day-9-bracket-winners-losers-highlights-and-day-10-schedule
- **q985440 was not conflated with q742225.** Reaching/establishing a semifinal pairing is not winning the first semifinal actually completed. A targeted search for a published Friday semifinal order returned no articles. The forecast removes impossible FAA and reprices remaining conditional routes without declaring a first-finalist or inventing an order. Wednesday's Zverev–Fritz and Cobolli–Fery quarterfinals remain future fixtures, not results.
- Only Tuesday's two women's QFs were complete. The Noskova–Mertens and Kostyuk–Paolini fixtures were still forthcoming; neither winner nor second semifinal was invented. Osaka and Pegula are out of q846335. WTA records a 6–1 Gauff lead in her overall Muchova head-to-head but Muchova won their earlier-season Stuttgart meeting, supporting two genuine semifinal possibilities rather than a title handoff.

### World Cup: completed full-time/shootout results and bracket consequences

- **Belgium 4–1 USA**, completed Monday and covered July 7. Charles De Ketelaere scored twice; Belgium will play Spain in Inglewood, and the winner meets France or Morocco in the July 14 first semifinal. The USA is eliminated.
  - CBS/AP, July 7: https://www.cbsnews.com/news/usmnt-belgium-world-cup-loss-seattle/
  - GMA results/bracket, July 7: https://www.gmanetwork.com/news/sports/football/994007/fifa-world-cup-knockout-stage-results-bracket-schedule-july-7-2026/story/
- **Argentina 3–2 Egypt**, completed Tuesday: Argentina trailed 2–0 until Romero (79), Messi (83) and Enzo Fernández (stoppage time) scored. Messi's eighth tournament goal makes him sole scoring leader despite an earlier saved penalty. Egypt is eliminated and Argentina advances to Kansas City, not to an already-won semifinal.
  - AP via Scripps, July 7: https://www.scrippsnews.com/sports/lionel-messi-leads-argentina-to-3-2-comeback-victory-over-egypt-and-spot-in-world-cup-quarterfinals
  - FIFA match page, July 7: https://www.fifa.com/en/match-centre/match/17/285023/289288/400021528
- **Switzerland 0–0 Colombia after extra time; Switzerland won the shootout 4–3.** This is a completed result supported by ESPN's timestamp-valid **July 7, 6:58 p.m. ET** report and AP/Globe and Mail. Davinson Sánchez hit the bar, Kobel saved Cucho Hernández's kick, and Rubén Vargas converted the decisive penalty. Colombia is eliminated; **Argentina–Switzerland is now the actual Kansas City QF**, not an anticipatory fixture. Swiss midfielder Johan Manzambi missed this game after a training injury.
  - ESPN, July 7: https://www.espn.com/soccer/story/_/id/49300023/switzerland-colombia-world-cup-2026-penalty-shootout-argentina
  - AP/Globe and Mail, July 7: https://www.theglobeandmail.com/sports/soccer/article-switzerland-vs-colombia-fifa-world-cup-vancouver/
- **Completed R16 outcomes are not QF or semifinal winners.** The Boston France–Morocco, Los Angeles Spain–Belgium, Miami England–Norway and Kansas City Argentina–Switzerland quarterfinals are all still unplayed. In the second-half/Atlanta route, the Argentina–Switzerland winner still faces the England–Norway winner.
- Golden Boot: Messi now has **8**, while Mbappé/Haaland have 7, Kane 6 and Oyarzabal remains on 4. Messi's completed comeback also merits a tournament Golden Ball update separately from the scorer award; his penalty miss was not misreported as an additional goal, and no individual match award was promoted into the tournament award.

### England–India cricket: actual series state, not Zimbabwe

- The opening T20 at Chester-le-Street was abandoned as a no result after India made 189–7. BBC, July 1: https://www.bbc.com/sport/cricket/articles/cjegnjq72yqo
- In the third T20 at Trent Bridge, England made 201–7 and bowled India out for 76, winning by **125 runs**. England leads 2–0 with two matches left. BBC's completed scorecard/report gives Tongue 4–28 and Archer 3–29, Salt 70, and states England cannot lose the series but **would win it with victory in the fourth match**. This is not itself a fourth-match result or an officially certified completed-series announcement.
  - BBC completed report, published July 7, 20:35 BST: https://www.bbc.com/sport/cricket/articles/cn59nkwp275o
- q562262 was therefore revised to a near-decisive England series-win probability, without pretending a new tie/outcome or claiming an official resolution. The two named possibilities total .99 rather than manufacturing a synthetic series state. The **Zimbabwe-series q131869 was not updated from this match**: both its squad and first-half-century gates remain in July's separate Zimbabwe event. T20 bowling figures also do not count toward q971366's Pakistan Test innings.

### German MotoGP: new form/fitness evidence, no main-race result

- Márquez says he is not currently the strongest/fastest and expects to feel better at Sachsenring. He is managing less strength in his right shoulder/arm and targeting a podium after recent physical strain; the venue remains highly favorable. Bezzecchi is recovering but **not yet 100%** after the Assen crash. Martin arrives in good form and is a previous German GP winner. These support a modest German-event rebalance, not a race result or full withdrawal.
  - GPBlog, updated July 7, 17:11: https://www.gpblog.com/en/motogp/marc-marquez-confident-sachsenring-could-boost-his-performance-in-crucial-german-gp
  - Crash.net, July 7: https://www.crash.net/motogp/news/1100397/1/marco-bezzecchi-still-recovering-vital-germany-motogp-round-nears
  - Motorsport.com, July 7, 10:53: https://de.motorsport.com/motogp/news/urlaub-wird-kuerzer-marquez-will-sommerpause-fuer-seinen-arm-nutzen-26070702/3449351/
- No German practice, qualifying, sprint or main-race result was inferred. This form was not transferred automatically to Silverstone q259947.

### MLB availability checked, no material MVP revision

- The July 7 roster/form report confirms Schwarber (30 HR), Alvarez (29 HR and leading OPS), Buxton (25 HR), Ohtani as starting DH and Witt as starting SS: https://www.inquirer.com/phillies/all-star-game-rosters-starters-pitchers-reserves-preview-20260707.html
- Ohtani remains unlik
[...truncated]