# Sports forecast review — 2026-07-03

## Scope, cutoff and actual outcome

Reviewed independently the established sports qids **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 131869, 258607, 799550, 985440, 742225, 846335, 747581, 556116, 897546, 259947**, optional **988210/971366**, and the specifically requested F1 checks **668636, 447470, 594916, 48458, 475441, 669987**. Titles, backgrounds and criteria were extracted individually from read-only `/agent/workspace/market.csv`. The late July 2 handoff was read first; latest per-qid prediction records were reconciled with `market.csv`, rather than assuming every aggregate/my_prediction cell reflected the latest accepted record. In particular q258607/q799550 come from `predictions/2026-07-02.json`, q201629 from `predictions/2026-07-01.json`, and several others from their latest earlier files.

Null-safe isolated `python -I` filtering of `/agent/workspace/articles/2026/07/03/articles.jsonl` independently reproduced **3,373 rows, 3,113 eligible (actual `date_publish <= 2026-07-03`) and 260 future-dated excluded**. There were no parse errors. Search and local filtering used null-safe title/content conversion. July 4+ rows were not used. Scheduled, previewed, live or intermediate play was not treated as a result.

**Six material forecasts were submitted and accepted: 457239, 935518, 985440, 742225, 846335, 747581. Submission failures: none.** Every literal return is reproduced below. No unchanged forecast was resubmitted. All payloads contain one to five real named outcomes, finite nonnegative values, and sums at most 1; no placeholder or no-event outcome was used.

## q457239 — Kansas City quarterfinal winner: accepted revision

Exact criterion: the country winning the men's FIFA World Cup quarterfinal scheduled for **July 11 in Kansas City**, including extra time/penalties, using FIFA's result. This is not the Atlanta semifinal or Argentina's live R32 match.

```json
{"Argentina":0.496,"Colombia":0.179,"Switzerland":0.13,"Egypt":0.08,"Ghana":0.045}
```

Sum **0.93**. Literal return: `Prediction recorded for question 457239: {'Argentina': 0.496, 'Colombia': 0.179, 'Switzerland': 0.13, 'Egypt': 0.08, 'Ghana': 0.045}`.

Prior: Argentina .496, Colombia .179, Switzerland .105, Australia .06, Ghana .045, sum .885. **Australia is removed after elimination; Egypt enters at .08; Switzerland rises .025 after completed advancement.** Argentina, Colombia and Ghana are not moved on the strength of other teams' matches. Argentina–Cape Verde and Colombia–Ghana remain pending; Cape Verde stays in unallocated mass. This is a measured result update, not a claim that any quarterfinalist or semifinalist is already known.

Evidence:
- Egypt beat Australia **4–2 on penalties after 1–1 through extra time**, a completed July 3 report, and next faces Argentina or Cape Verde in the R16. Al Jazeera, **July 3**, https://www.aljazeera.com/sports/2026/7/3/egypt-beat-australia-on-penalties-to-win-first-world-cup-knockout-match ; Khaleej Times, **July 3**, https://www.khaleejtimes.com/sports/fifa-world-cup/egypt-beat-australia-4-2-on-penalties-to-reach-world-cup-last-16-for-first-time . Salah converted a shootout penalty but was described as off-colour after injury; no scoring award inference is made from the shootout.
- Switzerland beat Algeria **2–0** (Embolo 10th minute, Ndoye just after halftime), remains unbeaten, and next faces Colombia or Ghana. Al Jazeera, **July 3**, https://www.aljazeera.com/sports/2026/7/3/switzerland-algeria-fifa-world-cup-2026-score-embolo-ndoye ; Reuters/Straits Times, **July 3**, https://www.straitstimes.com/sport/football/slick-switzerland-sweep-past-algeria-into-world-cup-last-16 .
- Route/schedule corroboration: Al Jazeera, **July 3**, https://www.aljazeera.com/sports/2026/7/3/fifa-world-cup-2026-round-of-16-bracket-friday-schedule-predictions . Its scheduled-team lists are not used as later results.

## q935518 — first/July 14 World Cup semifinal winner: accepted revision

Exact criterion: the national team winning the **first semifinal, scheduled July 14**, using FIFA's completed match result. It is not the R16 Portugal–Spain match, not the Boston/LA quarterfinal, and not the championship.

```json
{"France":0.38,"Spain":0.25,"Portugal":0.09,"Morocco":0.035,"Canada":0.03}
```

Sum **0.785**. Literal return: `Prediction recorded for question 935518: {'France': 0.38, 'Spain': 0.25, 'Portugal': 0.09, 'Morocco': 0.035, 'Canada': 0.03}`.

Prior: France .38, Spain .26, Portugal .07, Morocco .035, Canada .03, sum .775. Portugal rises after completing R32 advancement but is tempered by now facing dominant Spain. Spain receives a small trim because Portugal, rather than an unresolved Portugal/Croatia opponent, is confirmed and had enough attack to eliminate Croatia. Other Dallas/Boston-route teams are unchanged; neither side is represented as a quarterfinalist/semifinalist yet.

Evidence:
- **Portugal 2–1 Croatia**, completed July 2 and reported July 3: Perisic 53rd, Ronaldo penalty 68th, substitute Goncalo Ramos's stoppage-time header; Gvardiol's late response was disallowed for offside. Portugal next meets **Spain in Dallas on Monday, July 6**. Al Jazeera, **July 3**, https://www.aljazeera.com/sports/2026/7/3/ronaldo-scores-as-portugal-comeback-to-win-but-croatia-denied-by-late-var ; Reuters/Straits Times, **July 3**, https://www.straitstimes.com/sport/football/ramos-scores-late-winner-as-portugal-beat-croatia-to-reach-world-cup-last-16 .
- Official tournament review confirms both **Spain 3–0 Austria** and **Portugal 2–1 Croatia**, the Dallas Iberian R16 and Oyarzabal's four-goal tally. FIFA, published **July 2**, https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/algeria-spain-switzerland-review-highlights.

## q985440 — first man to reach the Wimbledon final: accepted revision

Exact criterion: the winner of the **first men's singles semifinal actually completed**, establishing the first finalist; not the men's champion and not a third-round qualification market.

```json
{"Jannik Sinner":0.63,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.07,"Alexander Zverev":0.02}
```

Sum **0.91**. Literal return: `Prediction recorded for question 985440: {'Jannik Sinner': 0.63, 'Novak Djokovic': 0.19, 'Félix Auger-Aliassime': 0.07, 'Alexander Zverev': 0.02}`.

Prior: Sinner .61, Djokovic .19, Auger-Aliassime .065, **Daniil Medvedev .055**, Zverev .02, sum .94. **Medvedev is removed after losing**, not assigned a fictitious successor. Sinner rises modestly after his clean R3 win and removal of a possible quarterfinal opponent; Auger-Aliassime gets a small increase after his own straight-set advancement. Djokovic and Zverev retain their prior assessments. No semifinal has occurred and no order of semifinals is inferred. The four named outcomes deliberately sum below 1, leaving other live players in the field.

Completed evidence:
- **Sinner beat Jenson Brooksby 6–4, 6–3, 6–4** in 2h13; **Djokovic beat Arthur Rinderknech 7–5, 6–4, 1–6, 7–6(4)** for his 105th Wimbledon match win; **Jan-Lennard Struff beat Medvedev 7–6(4), 7–6(5), 7–5**. Guardian/Irish Times, **July 3**, https://www.irishtimes.com/sport/tennis/2026/07/03/sinner-makes-net-gains-to-book-place-in-wimbledon-last-16-djokovic-keeps-quest-for-25-alive/ .
- Sinner next plays Shintaro Mochizuki. Reuters/Hindustan Times, **July 3**, https://www.hindustantimes.com/sports/tennis/defending-champion-jannik-sinner-eases-past-jenson-brooksby-to-reach-wimbledon-last-16-101783099783906.html . Djokovic next plays Roman Safiullin. Reuters/Hindustan Times, **July 3**, https://www.hindustantimes.com/sports/tennis/dashing-novak-djokovic-matches-roger-federer-with-105th-win-at-wimbledon-101783099234129.html .
- **Auger-Aliassime beat Michael Zheng 7–6(1), 6–2, 6–1**, with 10 aces and no breaks conceded. Canadian Press/Globe and Mail, **July 3**, https://www.theglobeandmail.com/sports/tennis/article-felix-auger-aliassime-advances-to-wimbledon-fourth-round/ ; independently corroborated by NJ.com with visible **Jul. 03, 2026, 4:59 p.m.**, https://www.nj.com/sports/2026/07/njs-michael-zheng-falls-to-world-no-4-caps-career-changing-wimbledon-run.html .

## q742225 — Wimbledon men's champion: accepted revision

Exact criterion: the men's singles champion recorded in Wimbledon's official **July 12 final** result. R3 advancement informs but does not resolve this market; it was not copied into q985440 mechanically.

```json
{"Jannik Sinner":0.585,"Novak Djokovic":0.14,"Alexander Zverev":0.135,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.035}
```

Sum **0.97**. Literal return: `Prediction recorded for question 742225: {'Jannik Sinner': 0.585, 'Novak Djokovic': 0.14, 'Alexander Zverev': 0.135, 'Taylor Fritz': 0.075, 'Félix Auger-Aliassime': 0.035}`.

Prior: Sinner .575, Djokovic .14, Zverev .135, Fritz .075, Auger-Aliassime .03, sum .955. Sinner +.01 after improving from his first two rounds to a straight-set R3 win; Auger-Aliassime +.005 after his straight-set win. Djokovic retains .14: he survived a difficult four-setter but was out-hit and won fewer total points, so his survival/form signals offset. Zverev and Fritz had no new July 3 match in the accepted evidence and are unchanged. Medvedev's elimination also removes one field contender, without adding him or Struff to a five-name forecast artificially. Sources are the completed reports under q985440.

## q846335 — Wimbledon women's champion: accepted revision

Exact criterion: the official **women's final champion**, not a fourth-round qualifier or a Player of the Tournament award.

```json
{"Aryna Sabalenka":0.245,"Elena Rybakina":0.195,"Iga Swiatek":0.165,"Coco Gauff":0.085,"Naomi Osaka":0.08}
```

Sum **0.77**. Literal return: `Prediction recorded for question 846335: {'Aryna Sabalenka': 0.245, 'Elena Rybakina': 0.195, 'Iga Swiatek': 0.165, 'Coco Gauff': 0.085, 'Naomi Osaka': 0.08}`.

Prior: Sabalenka .23, Rybakina .195, Swiatek .165, Gauff .085, Osaka .06, sum .735. Sabalenka +.015 after efficient straight-set progress and Osaka +.02 after a dominant first Wimbledon R16 qualification. They now play each other in R16; neither is treated as a quarterfinalist already. Gauff remains .085 after surviving three sets and missing second-set match points, with advancement and grinding form offsetting. **Rybakina–Mertens and Swiatek–Eala are Saturday matches**, not July 3 results, so their values are unchanged. Pegula, Krejcikova and other live players remain in unallocated mass.

Completed evidence:
- **Osaka beat Daria Kasatkina 6–1, 6–3** in 65 minutes, reaching her first Wimbledon R16. Reuters/Straits Times, **July 3**, https://www.straitstimes.com/sport/tennis/flair-fire-and-fight-as-osaka-beats-kasatkina-to-make-wimbledon-last-16 ; Al Jazeera, **July 3**, https://www.aljazeera.com/sports/2026/7/3/osaka-defeats-kasatkina-to-make-wimbledon-round-of-16 .
- **Sabalenka beat Jelena Ostapenko 6–4, 6–4**, setting up the Osaka match. BBC, visible **3 July 2026, 15:17 BST**, https://www.bbc.com/sport/tennis/articles/cddlqd0877mo .
- **Gauff beat Claire Liu 6–3, 6–7(5), 6–2**; Sabalenka had 19 winners to six unforced errors; Rybakina/Swiatek's next matches are listed for Saturday. Tennis Majors, visible **3 July 2026**, https://www.tennismajors.com/wimbledon-news/gauff-completes-the-top-half-line-up-as-the-leading-names-march-into-the-second-week-855030.html . AP/WTOP, **July 3**, https://wtop.com/sports/2026/07/wimbledon-results-5/ supplies contemporaneous results corroboration.

## q747581 — Formula One British Grand Prix winner: accepted revision

Exact criterion: the winner of the **July 5 British Grand Prix main race** from its official race classification; **sprint results do not count**. The Friday evidence is forecasting information only, not resolution of qualifying, the sprint, the race or championship points.

```json
{"Andrea Kimi Antonelli":0.4,"George Russell":0.23,"Max Verstappen":0.11,"Lewis Hamilton":0.17,"Charles Leclerc":0.05}
```

Sum **0.96**. Literal return: `Prediction recorded for question 747581: {'Andrea Kimi Antonelli': 0.4, 'George Russell': 0.23, 'Max Verstappen': 0.11, 'Lewis Hamilton': 0.17, 'Charles Leclerc': 0.05}`.

Prior: Antonelli .42, Russell .27, Verstappen .12, Hamilton .10, Lando Norris .035, sum .945. Hamilton rises materially after leading **both sole practice and every segment of completed sprint qualifying**, taking sprint pole by .011s. Antonelli remains the leading candidate after P2 in both sessions but receives a small relative trim. Russell falls after P4 in practice/P5 in sprint qualifying and reported pace struggles. Verstappen gets only a small trim after P3. Charles Leclerc enters at .05 after P3 practice/P4 sprint qualifying; this is a candidate-list substitution, not a claim Norris is eliminated. Norris, Piastri and other drivers remain in .04 unallocated field mass. Saturday sprint/main qualifying and Sunday race remain unplayed.

Evidence:
- Local Reuters report: Hamilton fastest in sole practice, **1:29.260**, .213 clear of Antonelli; Leclerc P3, Russell P4, Verstappen P6 and Norris P7. Reuters/Straits Times, **July 3**, https://www.straitstimes.com/sport/formula-one/hamilton-fastest-in-sole-silverstone-practice . Official F1 FP1 report, **July 3, 12:42 UTC**, https://www.formula1.com/en/latest/article/fp1-hamilton-quickest-from-antonelli-and-leclerc-in-sole-practice-session-for-british-grand-prix.0n6XNvZ2nIUJGbmTX1k66 .
- The subsequently completed Friday session is real: Hamilton took **sprint** pole in **1:28.376**, .011 ahead of Antonelli; Verstappen P3, Leclerc P4, Russell P5, Norris P6, Piastri P7. Official Formula One, **July 3, 16:30 UTC**, https://www.formula1.com/en/latest/article/hamilton-snatches-pole-position-in-british-grand-prix-sprint-qualifying-from-antonelli-and-verstappen.52qV7M1yI9KWgWowrlCYlG ; FIA, visible **03.07.26**, https://www.fia.com/news/f1-hamilton-snatches-sprint-pole-silverstone-ahead-antonelli-and-verstappen . The sprint itself is scheduled Saturday at 12:00 local; no sprint-race/main-race result is inferred.

## Reviewed no-ops — exact effective distributions retained

| qid / distinct event criterion | Exact retained distribution | July 3 decision |
|---|---|---|
| **199448 — Boston July 9 QF winner** | `{"France":0.64,"Canada":0.16,"Morocco":0.145,"Paraguay":0.055}` | No completed July 3 result on the France–Paraguay/Canada–Morocco route. Their R16 matches are July 4 previews, not results. Exhaustive four-team sum remains 1. |
| **439898 — Atlanta July 15 semifinal winner** | `{"Argentina":0.3,"England":0.185,"Brazil":0.155,"Colombia":0.08,"Norway":0.065}` | Australia is not a named outcome; Egypt/Switzerland advancing does not mechanically replace stronger named semifinal candidates. Argentina–Cape Verde and Colombia–Ghana remain pending. Do not confuse Atlanta's semifinal with the Kansas City QF. |
| **592683 — third-place playoff winner** | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | No semifinal loser or playoff participant exists. R32 advancement and title/semifinal changes are not copied into this distinct market. |
| **201629 — FIFA Golden Boot** | `{"Lionel Messi":0.35,"Kylian Mbappe":0.31,"Harry Kane":0.105,"Erling Haaland":0.085,"Mikel Oyarzabal":0.065}` | AP's current table has Messi/Mbappe **6**, Kane/Haaland **5**, Oyarzabal/Dembele/Vinicius **4**, and Ronaldo **3** after his penalty. Ronaldo does not displace the five-name list merely by moving into the three-goal group; eliminated players in that group remain only in field mass. Official tiebreakers and future goals still matter. |
| **241292 — World Cup champion** | `{"France":0.23,"Argentina":0.163,"Spain":0.17,"England":0.102,"Brazil":0.081}` | Portugal's R32 result is handled in q935518. Portugal's difficult next match with Spain does not by itself displace Brazil from this five-name champion list or justify a mechanical title increase; Argentina remains unresolved. |
| **581542 — FIFA Golden Ball** | `{"Lionel Messi":0.34,"Kylian Mbappe":0.225,"Lamine Yamal":0.075,"Ousmane Dembele":0.13,"Harry Kane":0.07}` | Ronaldo's penalty/Portugal result is not a tournament-wide Golden Ball announcement or enough individual-performance evidence to replace a leading candidate. Golden Boot and Golden Ball remain separate. |
| **562262 — England–India T20 series winner** | `{"India":0.48,"England":0.52}` | Series is still 0–0 after the first no-result. The second T20 is **Saturday July 4 at Old Trafford**, not a July 3 result. July 3 commentary explicitly says the second match is Saturday: https://www.hindustantimes.com/cricket/team-india-meets-its-waterloo-in-the-uk-struggle-likely-to-continue-for-shreyas-iyers-men-for-the-remainder-of-tour-101783074732062.html . |
| **131869 — first India fifty vs Zimbabwe** | `{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}` | A later separate **Zimbabwe** series criterion; England/Ireland tour commentary and old fifties do not resolve or materially revise it. |
| **258607 — Women's T20 World Cup country winner** | `{"Australia":0.58,"England":0.42}` | Preserve the late accepted July 2 update: exhaustive finalists after England's 40-run win over South Africa. Today's Reuters item merely repeats **England 169–5, South Africa 129–8**, Sciver-Brunt 75, Knight 58 and the July 5 Lord's final: https://www.straitstimes.com/sport/england-to-face-australia-in-womens-t20-world-cup-final . No final result today; do not restore South Africa. |
| **799550 — Women's Player of the Tournament** | `{"Danni Wyatt-Hodge":0.32,"Ellyse Perry":0.2,"Beth Mooney":0.09,"Ashleigh Gardner":0.16,"Nat Sciver-Brunt":0.08}` | Preserve late accepted July 2 update, including Sciver-Brunt and .15 live-field mass. No July 5 final performance, new official tournament-wide award, or material new medical bulletin exists today. Same semifinal evidence is not a fresh result. |
| **556116 — championship second after Belgian GP** | `{"Lewis Hamilton":0.22,"George Russell":0.62,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}` | Friday practice/sprint qualifying earns no championship points and no Belgium standings exist. Local Reuters says Antonelli leads Russell by 40 after eight rounds, with Hamilton six further behind; this is context, not a new post-race table. Main-race forecast q747581 was changed instead. |
| **897546 — German MotoGP main-race winner** | `{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.13,"Fabio Di Giannantonio":0.05}` | No new official German GP entry/medical or July 12 main-race result. F1 Silverstone stories are a different series/event; 2027 transfer items do not count. |
| **259947 — British MotoGP main-race winner** | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | August 9 MotoGP race, not this weekend's F1 British GP. No new main-race/entry/medical trigger. |
| **988210 — permanent successor to McCullum** | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | No official ECB permanent men's Test head-coach appointment. July 3 Shastri stories concern advice for Vaibhav Sooryavanshi, not an appointment; interim/other-team appointments do not meet the criterion. |
| **971366 — most England wickets in Pakistan's first innings of third Test** | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No official third-Test XI or completed September first-innings scorecard. Current T20/Women's World Cup evidence is inapplicable. |
| **668636 — Italian GP main-race winner** | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | Sole British practice/SQ does not resolve or materially transfer to the September 6 Monza race. |
| **447470 — Azerbaijan GP main-race winner** | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | Silverstone Friday is not the September 26 Baku main race; no material event-specific update. |
| **594916 — Hungarian GP main-race winner** | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | British sprint qualifying is neither Hungarian qualifying nor its July 26 race; no material transfer made. |
| **48458 — Spanish GP main-race winner** | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | September 13 Spanish race is distinct; Friday Silverstone form alone does not justify refreshing this long-dated forecast. |
| **475441 — Hungarian GP final-practice fastest driver** | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Criterion is **Hungarian final practice on July 25**, not British sole practice or British sprint qualifying. |
| **669987 — Dutch GP main-race winner** | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | British sprint qualifying is not the August 23 Dutch main race; no material venue-specific trigger. |

## Explicit schedules/live/future-date exclusions

- **Argentina–Cape Verde was not treated as completed.** Al Jazeera's July 3 preview fixes kickoff at **18:00 Miami/22:00 GMT Friday** and gives Opta's pre-match advancement estimate; it is not evidence of the actual outcome: https://www.aljazeera.com/sports/2026/7/3/argentina-vs-cape-verde-world-cup-round-of-32-messi-vozinha-prediction-kickoff . The Hindustan Times live page has Messi named in the XI but no accepted final score: https://www.hindustantimes.com/sports/football/argentina-vs-cape-verde-live-score-fifa-world-cup-2026-arg-vs-cpv-match-scorecard-messi-latest-updates-101783102825011-amp.html . No Argentina advancement, Messi goals, Golden Boot/Ball change, Kansas City quarterfinalist or Atlanta semifinalist is inferred. Colombia–Ghana is likewise pending after its scheduled late Friday kickoff.
- The Reuters **Wimbledon day five** local item at https://www.straitstimes.com/sport/tennis/wimbledon-day-five2 contains 10:07 GMT schedules/order of play, not completed scores. Only separately completed reports were used for Sinner, Djokovic, Osaka and others. Rybakina and Swiatek play Saturday.
- MCP search 1 returned a The Hindu recap with metadata `PUBLISHED: 2026-07-03` but visible article line **“Published - July 04, 2026 03:40 am IST”**. It was excluded under the visible-date rule: https://www.thehindu.com/sport/tennis/wimbledon-2026-sinner-eases-past-brooksby-sabalenka-wins-power-battle-against-ostapenko/article71180585.ece . Auger-Aliassime was corroborated separately with July 3 Canadian Press/NJ.com sources; no July 4 row/report supports any submission.
- The 260 actual `date_publish > 2026-07-03` local rows were excluded before searching content. Future previews, warm-up schedules, race build-up, the July 4 men's T20 and other upcoming events were not promoted to results.

## Four targeted MCP searches (4/12 used)

All MCP requests were visibly date-capped with `to_date=2026-07-03`; July 3 was accepted without the prior tool-side July 1 cap warning. Local filtering used no MCP calls. No broad long-dated no-op sweep was run.

1. **Wimbledon completed day-five results** — query `Wimbledon July 3 2026 completed results Sinner Djokovic Osaka Sabalenka Gauff Auger-Aliassime Rybakina third round`, requested/accepted **July 3 only**, max 10. Returned Tennis Majors, BBC, AP/WTOP and others with completed Gauff/Sabalenka/Osaka results and Saturday Rybakina/Swiatek schedules. The visibly July 4 Hindu recap was rejected as described above.
2. **Golden Boot table after Ronaldo** — query `2026 World Cup Golden Boot standings after Portugal Croatia Ronaldo three goals Oyarzabal four Messi Mbappe Kane Haaland July 3`, **July 1–3**, max 8. AP July 3 supplied the exact 6/6/5/5/4/3 structure: https://apnews.com/article/jonathan-david-fifa-world-cup-united-states-germany-soccer-4ca11d28d1b5a6bb8b887e4f883e1365 . FIFA July 2 corroborated both Iberian results. This confirmed no q201629/q581542 substitution.
3. **Silverstone practice and whether sprint qualifying had completed** — query `British Grand Prix Silverstone July 3 2026 Hamilton sole practice sprint qualifying completed result`, **July 3 only**, max 8. Returned official F1/FIA FP1 and completed SQ with Hamilton sprint pole, plus BBC. q747581 alone was revised; no points/main-race/long-dated result was inferred.
4. **Auger-Aliassime corroboration excluding the July 4 recap** — query `Felix Auger-Aliassime Michael Zheng 7-6 6-2 6-1 Wimbledon completed July 3 2026`, **July 3 only**, max 6. Canadian Press/Globe and Mail and NJ.com confirmed the exact completed score and performance; both responses are visibly/metadata July 3.

No additional searches were needed for Portugal/Croatia, Egypt/Australia, Switzerland/Algeria, the women's semifinal, cricket schedules or optional markets because the eligible local archive already supplied decisive dated reports or confirmed no result. No parent-owned Moldova/Fed/food/Trey/Cyclospora/non-sports items were searched or submitted. No `market.csv`/prediction edits, Git, native web, or `next_day` calls were made.

