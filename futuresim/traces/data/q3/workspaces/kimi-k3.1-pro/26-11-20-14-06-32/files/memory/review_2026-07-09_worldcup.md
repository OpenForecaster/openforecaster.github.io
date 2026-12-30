# World Cup material-update review — simulated 2026-07-09

## Scope, cutoff and controls

Scope was exactly **457239, 935518, 439898, 592683, 201629, 241292, 581542, 524604**. Read the protocol, July 9 daily brief, July 8 World Cup review, and all eight complete `/agent/workspace/market.csv` rows including exact criteria and carried predictions. All eight rows have `is_resolved=False`. **q199448 was not forecast.** No other World Cup qid was submitted and `next_day` was not called.

Used **9/9 shared `mcp__forecast__search_news` calls**, every one with `from_date=2026-07-09`, `to_date=2026-07-09`, `max_results=10`. Used free local discovery/reads in `/agent/workspace/articles/2026/07/09/articles.jsonl`. No runtime-date or later-result evidence was used. Search hits displaying a July 10 page-local timestamp (the Indian Express and Football360 items) were not used as evidence. Pre-match odds/previews were labelled as such and were not treated as completed results. There was no official final match result yet.

## Verified completed result and official next-fixture status

- **France 2–0 Morocco, completed quarterfinal, Boston/Foxborough, July 9. Mbappe 60, Dembele 66. Mbappe missed a 28th-minute penalty, then scored and assisted Dembele's goal. Morocco is eliminated.** Al Jazeera AFP, July 9: https://www.aljazeera.com/sports/2026/7/9/mbappe-and-dembele-net-as-france-beat-morocco-to-reach-world-cup-semifinal ; AP via CBS, July 9: https://www.cbsnews.com/boston/news/kylian-mbappe-goal-assist-france-beats-morocco-world-cup/ . NBC's independent score/report agrees and gives 21–4 shots and 8–1 on target: https://www.nbcboston.com/world-cup/france-morocco-score-mbappe-dembele/3978898/ . AP national match report: https://apnews.com/article/world-cup-mbappe-goals-28873ac81ead22c4127404d81cf8849e .
- Mbappe was fouled/taken off late and had ice on his right ankle on the bench, but appeared fine at the final whistle; no confirmed missed semifinal or major injury was reported. July 9 Seven News/AP: https://7news.com.au/sport/soccer/france-on-track-for-world-cup-glory-after-defeating-morocco-in-quarter-final-c-22557718 . This is monitored in the award assessments, not treated as an elimination.
- **Dallas/Arlington SF1, July 14: France versus the winner of Spain–Belgium. Only France, Spain and Belgium can now win it.** France has won its quarterfinal; Spain–Belgium is **pending Friday July 10 at Los Angeles/SoFi**, not completed. AP/CBS above confirms France awaits that winner. Schedule corroboration, July 9 USA Today: https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/09/world-cup-eliminated-teams-quarterfinals-bracket-schedule/90865533007/ ; July 9 ABC: https://abcnews.com/GMA/Culture/world-cup-quarterfinals-teams-schedules-france-morocco/story?id=134585600 .
- **England–Norway is pending Saturday July 11 in Miami**, not completed. **Argentina–Switzerland is pending Saturday July 11 in Kansas City**, not completed. **Atlanta SF2 remains July 15 between the England–Norway winner and Argentina–Switzerland winner.** Its four legal candidates remain Argentina, England, Norway, Switzerland. The official next-quarterfinal paths are corroborated by the same July 9 schedule links, ABC/GMA and July 9 previews. The semifinals, third-place playoff and final have not been played.

## Golden Boot exact scoring/tiebreak audit

The actual leaders after the completed France game used for this review are:

| Player | Team/status | Goals | Assists | Current match basis |
|---|---|---:|---:|---|
| Kylian Mbappe | France, semifinal assured | **8** | **3** | Entered at 7/2; added the 60th-minute goal and assisted at 66 minutes. He now catches Messi at eight and leads the assists tiebreak. |
| Lionel Messi | Argentina, QF pending | **8** | **1** | July 9 Al Jazeera: eight; first assist was in the Egypt comeback. |
| Erling Haaland | Norway, QF pending | **7** | **0** | July 9 AFP/Straits independently states seven, including two late against Brazil; July 9 Al Jazeera likewise says seven from 18 shots. |
| Harry Kane | England, QF pending | **6** | **1** | Current July 9 AFP/Straits preview confirms six. |
| Ousmane Dembele | France, semifinal assured | **5** | **2** | Entered at 4/2; scored at 66 minutes, his fifth. |

Key supporting sources, all July 9: Al Jazeera team/scorer analysis https://www.aljazeera.com/sports/2026/7/9/fifa-world-cup-which-quarterfinal-team-has-best-chance-to-win-the-trophy ; AFP/Straits global match report https://www.straitstimes.com/sport/football/mbappe-leads-france-to-comfortable-2-0-win-over-morocco ; AFP/Straits England–Norway preview https://www.straitstimes.com/sport/football/haalands-norway-load-pressure-on-england-ahead-of-miami-showdown ; AP/CBS match report linked above. The pre-France, July 9 Al Jazeera article says Messi had his first assist in the Egypt match and Mbappe, Dembele, Olise remain France threats. July 8's independently corroborated 7/2 Mbappe, 8/1 Messi, 7/0 Haaland, 6/1 Kane, 4/2 Dembele starting line is in the July 8 review and its Al Jazeera/BBC links.

**Data discrepancy explicitly audited:** an AP `2026 World Cup Scoring Leaders` chunk and Seven News's listed table show Haaland at five while their related prose elsewhere and multiple current AFP/Al Jazeera reports say seven. The seven figure is supported by actual match-by-match reporting, especially his late double against Brazil after five earlier goals. No official correction, annulment or removal of those two Brazil goals surfaced. Thus the isolated five-goal table is not used to erase two verified completed goals. A dedicated ninth search did not surface a FIFA scorer page resolving in favour of five; it only returned the same AP summary. This uncertainty is disclosed rather than silently treating that table as official.

**Tiebreak/game projection:** goals first, assists next, then minutes if needed. At eight goals, Mbappe's 3–1 assist lead over Messi means the current leader does not depend on minutes. France has two guaranteed games; Argentina, Norway, England, Spain and Belgium still must win their quarterfinals to obtain the semifinal plus final/third-place games. Expected remaining games and scoring rates matter, but no player is projected to continue after an actual future elimination. Dembele's fifth goal materially improves his chance but leaves him three behind the leaders. Mbappe and Messi catching one another at eight is material; Dembele remains fifth name rather than deleting live four-goal players. No new market board timestamped after France's win surfaced within the nine searches; the new probabilities are calibrated judgment from the actual statistics/routes, not attributed to a nonexistent post-match price.

## Exact accepted changed forecasts

**Five qids changed. Each was submitted exactly once, each first call returned `Prediction recorded...`, no retry/duplicate/correction was needed. All use at most five real names and sum <=1.**

### q935518 — first semifinal, Dallas
- Old: `{"France":0.56,"Spain":0.333,"Morocco":0.056,"Belgium":0.051}` (1.000).
- New request: `{"question_id":"935518","outcomes":{"France":0.593,"Spain":0.353,"Belgium":0.054}}` (closed legal pool **1.000**).
- Exact accepted result: `Prediction recorded for question 935518: {'France': 0.593, 'Spain': 0.353, 'Belgium': 0.054}`.
- Material reason: France's completed 2–0 removes the impossible Morocco leg and France is certain to face Spain or Belgium. Conditioning the carried semifinal outcome field on that result removes .056 and reweights the only legal remaining three: .560/.944=.593220, .333/.944=.352754, .051/.944=.054025. The rounded closed field sums to one; it does not retain an eliminated team.

### q241292 — World Cup champion
- Old: `{"France":0.32,"Spain":0.191,"Argentina":0.183,"England":0.16,"Norway":0.056}` (named .910).
- Exact submitted request: `{"question_id":"241292","outcomes":{"France":0.42,"Spain":0.163,"Argentina":0.156,"England":0.137,"Norway":0.048}}` (named **.924**, residual **.076**).
- Exact accepted result: `Prediction recorded for question 241292: {'France': 0.42, 'Spain': 0.163, 'Argentina': 0.156, 'England': 0.137, 'Norway': 0.048}`.
- Material reason: France has cleared its QF and Morocco is out. There are seven live champion teams. To avoid merely deleting Morocco and pretending France's advancement did not happen, conditionalise France's July 8 de-vig title probability .320224 on the July 8 direct QF qualifying probability .761755: .320224/.761755=.420377. Other live teams are reduced proportionally from their prior title weights to use the remaining .579623. Named figures round to listed values. Residual consists exclusively of the other two live teams, **Belgium approximately .025 and Switzerland approximately .025 plus rounding; no eliminated team and no unknown/unlisted-team probability remains**.

### q592683 — third-place playoff winner
- Old: `{"Spain":0.206,"Argentina":0.148,"England":0.135,"France":0.101,"Norway":0.113}` (named .703).
- New request: `{"question_id":"592683","outcomes":{"France":0.204,"Spain":0.196,"Argentina":0.148,"England":0.135,"Norway":0.113}}` (named **.796**, residual **.204**).
- Exact accepted result: `Prediction recorded for question 592683: {'France': 0.204, 'Spain': 0.196, 'Argentina': 0.148, 'England': 0.135, 'Norway': 0.113}`.
- This is **conditional on losing a semifinal, then winning the third-place game**, not broken-apart championship probabilities. Using `P(third-place winner)=(P(reach SF)-P(win SF))/2` with the explicit neutral third-place-game conversion disclosed in the July 8 review: France now has reach probability 1 and Dallas win .593, so (1-.593)/2=.2035=.204. Spain=(.745316-.353)/2=.196158=.196. Belgium=(.254684-.054)/2=.100342. Argentina=(.723292-.427)/2=.148146=.148; England=(.643389-.374)/2=.1346945=.135; Norway=(.356611-.131)/2=.1128055=.113; Switzerland=(.276708-.068)/2=.104354. These **all-seven exact values sum to 1.000**, demonstrating completion rather than residual title odds. The payload names five; the .204 residual is only live Belgium and Switzerland (exact combined .204696 before displayed rounding), with no eliminated team.

### q201629 — Golden Boot
- Old: `{"Lionel Messi":0.387,"Kylian Mbappe":0.355,"Erling Haaland":0.106,"Harry Kane":0.095,"Ousmane Dembele":0.017}` (named .960).
- New request: `{"question_id":"201629","outcomes":{"Kylian Mbappe":0.48,"Lionel Messi":0.325,"Erling Haaland":0.075,"Harry Kane":0.07,"Ousmane Dembele":0.025}}` (named **.975**, residual **.025**).
- Exact accepted result: `Prediction recorded for question 201629: {'Kylian Mbappe': 0.48, 'Lionel Messi': 0.325, 'Erling Haaland': 0.075, 'Harry Kane': 0.07, 'Ousmane Dembele': 0.025}`.
- Material reason: Mbappe is now joint scoring leader with the assists lead and a guaranteed semifinal rather than one goal behind with a pending QF; Dembele reaches five. Messi's pending QF and Argentina's possible extra games retain substantial probability, while pending Norway/England games retain Haaland/Kane chances. Late ankle treatment generated no confirmed absence and caused no projection of elimination. Residual is only live candidates including **Oyarzabal, Bellingham, Lukaku, De Ketelaere, Lamine Yamal and any other genuinely unlisted live scorer**. It is not a generic Other label and contains no eliminated-team scorer.

### q581542 — tournament-wide FIFA Golden Ball
- Old: `{"Kylian Mbappe":0.31,"Lionel Messi":0.284,"Erling Haaland":0.107,"Harry Kane":0.095,"Michael Olise":0.077}` (named .873).
- New request: `{"question_id":"581542","outcomes":{"Kylian Mbappe":0.4,"Lionel Messi":0.258,"Erling Haaland":0.09,"Harry Kane":0.087,"Michael Olise":0.073}}` (named **.908**, residual **.092**).
- Exact accepted result: `Prediction recorded for question 581542: {'Kylian Mbappe': 0.4, 'Lionel Messi': 0.258, 'Erling Haaland': 0.09, 'Harry Kane': 0.087, 'Michael Olise': 0.073}`.
- Material reason: France advancement plus Mbappe's decisive 1G/1A strengthens his tournament-performance case independently of the Boot ranking. This is not the Golden Boot distribution: the judged, tournament-wide team/star performance field retains much broader probability. Olise remains a live creative candidate with five assists; pending performances mean Messi, Haaland and Kane remain live. Residual explicitly retains **Bellingham, Dembele, Lamine Yamal and other live players**. No annual Ballon d'Or material or match-player award was substituted for FIFA's tournament Golden Ball.

## Deliberately unchanged — no July 9 submission

- **q457239 — Argentina–Switzerland, only two labels:** carried `{"Argentina":0.723,"Switzerland":0.277}`, sum **1.000**. Current schedule confirms the actual match is still July 11 in Kansas City. No completed result, material new availability event or new direct two-way quote supersedes the July 8 pairwise calibration. Closed/exhaustive pending-match field remains normalized; no outcome was assumed.
- **q439898 — Atlanta semifinal, only four legal teams:** carried `{"Argentina":0.427,"England":0.374,"Norway":0.131,"Switzerland":0.068}`, sum **1.000**. Neither feeder QF has completed. All four candidates remain legal, so no cosmetic reweighting. The July 9 official two-match Quansah ban confirms additional England defensive absence, following the already-known red card, but there was no reliable evidence for a material alteration to match-level probabilities or different candidate set. The defender depth issue was not used as an invented numerical adjustment.
- **q524604 — main final referee:** carried `{"Szymon Marciniak":0.15,"Francois Letexier":0.125,"Danny Makkelie":0.09,"Istvan Kovacs":0.09,"Slavko Vincic":0.09}` (named **.545**, broad real-referee residual **.455**). No official FIFA main final appointment was found. Facundo Tello refereed this quarterfinal, not the final. Egypt's complaint/review of Francois Letexier and Collina's defence of officials are not a final appointment, and France's advancement is not an appointment. No shortlist was promoted to official status. Sources: July 9 FOX quarterfinal appointment https://www.foxsports.com/stories/soccer/france-morocco-referee-world-cup-quarterfinal-match-facundo-tello ; July 9 HT complaint/scrutiny report https://www.hindustantimes.com/sports/football/francois-letexier-under-fifa-scrutiny-after-egypt-outrage-france-result-could-decide-world-cup-future-101783578721004.html ; July 9 Al Jazeera Collina report https://www.aljazeera.com/sports/2026/7/9/argentina-egypt-world-cup-referee-var-bias-collina-salah-zico-hassan .

## Search and error ledger — all nine MCP searches

Every line below was one call with `from_date=2026-07-09`, `to_date=2026-07-09`, `max_results=10`. All result lists were inspected for pre-match/future-date errors and pending/completed status.

1. `France Morocco 2-0 July 9 2026 World Cup quarterfinal official result Mbappe Dembele goals assist semifinal Dallas July 14 schedule` — 7 chunks; actual result CBS/AP, Al Jazeera, NBC, Straits, schedule.
2. `FIFA World Cup quarterfinal schedule July 9 2026 Spain Belgium Los Angeles England Norway Miami next semifinals Seattle winners July 10 July 11 result completed` — 3 chunks; USA Today and ABC/GMA paths/dates. No completed Spain–Belgium or England–Norway result was supplied; the two games are future to July 9.
3. `World Cup 2026 Golden Boot standings after France Morocco Mbappe eight Messi eight Dembele five official goals assists tiebreak minutes July 9` — 6 chunks; AP/CBS actual totals, assists and match details; the conflicting AP-style five-goal Haaland-table copies were detected. Items displaying July 10 page-local timestamps were excluded from the evidence base.
4. `World Cup 2026 updated winner odds July 9 after France beat Morocco France Spain Argentina England semifinal betting odds` — 5 chunks; these were pre-quarterfinal outright prices, Bleacher Report schedules, Opta simulations and Italian odds pages, not verified post-match prices.
5. `World Cup 2026 Golden Ball Golden Boot updated odds July 9 after France Morocco Mbappe Messi Olise Dembele injury semifinal betting` — 7 chunks; pre-match Boot odds, team stats and Olise five-assist information. No current Golden Ball board after the match surfaced.
6. `FIFA announces referee World Cup final July 19 2026 appointment July 9 main referee official` — 3 chunks; only quarterfinal referee controversy/Tello appointment, no final referee appointment.
7. `July 9 2026 World Cup odds after France beat Morocco reached semifinals Golden Boot Golden Ball Mbappe Messi new tournament winner odds latest post match` — 9 chunks; again mostly pre-match odds/articles, with actual-match and late-ankle details in the Seven News item. No post-match quote was imported.
8. `FIFA official 2026 World Cup top scorers Mbappe Messi 8 goals assists 3 1 minutes played Golden Boot tiebreak July 9 Dembele 5 Haaland 7` — 1 chunk; AP `2026 World Cup Scoring Leaders`, exposing the five-versus-seven Haaland discrepancy rather than a FIFA official statistics page.
9. `Erling Haaland five or seven goals 2026 World Cup leading scorers July 9 official FIFA statistics Mbappe eight Dembele five assists minutes played tiebreaker` — 1 chunk; the same AP summary only. Established the discrepancy persists in search, not a confirmed official correction.

**MCP search errors: 0. Forecast tool errors: 0. Retries: 0. Duplicate calls: 0. Accepted changes: 5/5. Unchanged: 3.** All five acceptance tool results are quoted verbatim above. The separately maintained `all_submissions_latest.json` mirror was inspected after submission but had not yet refreshed from the previous collected state; it was not treated as a rejected-call signal and no repeat submission was made. The direct MCP acceptances above are the actual accepted record for this review.

## Free July 9 local archive discovery/read ledger

- Initial broad World Cup discovery scanned titles/descriptions/full text and produced a large persisted output with unrelated country-name false hits; none of those unrelated items was used. Focused headline/description discovery for match, award and referee phrases produced a large persisted result. A title-only country/World Cup index then returned **153** entries including duplicates and unrelated politics/other sports; actual relevant articles were selected by headline and read directly.
- Full/selected local reads included indices 408, 513, 533, 584, 619, 897, 1050, 1509, 2456; 513 Al Jazeera match report was fully read (2,077 characters); local live-blog index 619 had empty content, not used. Subsequent focused reads covered 264, 284, 533, 909, 973, 986, 988, 1026, 1050, 1059, 1414, 1425, 1905, 2456, plus referee/availability checks 268, 306, 563, 650, 681, 696, 894, 1509. A local exact-FIFA-domain scan returned no official scoring page. These were all archive rows dated July 9 and cost no MCP searches. No local command failed.

## Final coherence/uncertainty audit

- Only France, Spain or Belgium can win Dallas; only Argentina, England, Norway or Switzerland can win Atlanta; Argentina/Switzerland remain a normalized two-name pending QF.
- The champion field is seven live teams, with Belgium/Switzerland as its residual. Morocco is not present in any forecast or residual.
- The third-place calculation contains all seven live teams and sums to one before five-name capping. It is specifically based on reaching/losing a semifinal and a 50% third-place-game conversion assumption, not title odds masquerading as third-place odds.
- Boot uses actual counts, assists, tiebreak ordering, pending-game routes and live-only residual. Dembele stayed named; pending four-goal candidates retain residual access. The AP Haaland discrepancy is documented. Ball is separately calibrated and preserves judged-performance/live-team residuals.
- No official final referee, semifinal, final or third-place result was invented. No resolved/unassigned qid, no `next_day`, and no edit to market/prediction files.
