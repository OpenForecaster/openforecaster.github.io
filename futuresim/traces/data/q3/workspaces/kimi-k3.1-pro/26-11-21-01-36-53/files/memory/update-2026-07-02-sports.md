# Sports forecast review — 2026-07-02

## Scope, cutoff and actual submission ledger

Independent review only of **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 131869, 258607, 799550, 985440, 742225, 846335, 747581, 556116, 897546, 259947**, plus optional **988210/971366** only upon material news. Read all 21 exact titles, criteria and effective values from `market.csv`; read July 1 as authoritative for the ten persisted daily submissions (eight in this sports scope), reconciled all older snapshots latest-wins, and read the June 30 and July 1 sports handoffs. Parent-owned LeBron/transfer-record/cyclospora/other questions and the non-sports cohort were not reviewed or duplicated. No `next_day` call. `market.csv` and every prediction record were read only.

Null-safe isolated local filtering of `/agent/workspace/articles/2026/07/02/articles.jsonl` found **3,013 JSONL rows: 2,677 eligible (389 dated July 1 plus 2,288 dated July 2), and 336 future-dated rows excluded**. There were no parse errors and no empty eligible title/content records. Eligibility requires actual `date_publish <= 2026-07-02`; no visible July 3+ report was used, even where metadata could slip through. Preview/schedule pages and live pages without a completed score were not promoted to results.

**Five changed forecasts were submitted and accepted: 201629, 935518, 241292, 742225, 846335. Submission failures: none. No unchanged forecast was resubmitted.** The five literal API statuses were `Prediction recorded for question 201629`, `Prediction recorded for question 935518`, `Prediction recorded for question 241292`, `Prediction recorded for question 742225`, and `Prediction recorded for question 846335`, each followed by the exact distribution below. Every accepted payload has one to five real named outcomes, finite nonnegative values and sum at most 1. Unallocated mass remains live-field mass, not a placeholder.

## Accepted World Cup revisions — exact API payloads

### q201629 — Golden Boot, sum 0.915

```json
{"Lionel Messi":0.35,"Kylian Mbappe":0.31,"Harry Kane":0.105,"Erling Haaland":0.085,"Mikel Oyarzabal":0.065}
```

Literal return: `Prediction recorded for question 201629: {'Lionel Messi': 0.35, 'Kylian Mbappe': 0.31, 'Harry Kane': 0.105, 'Erling Haaland': 0.085, 'Mikel Oyarzabal': 0.065}`.

AP's July 1 scorer table put **Oyarzabal on two goals before Spain's match**. His completed two-goal game therefore moves him to **four**, two behind Messi/Mbappe and into the live chasing group. He enters explicitly as Spain's central scorer after the brace and confirmed continuation. Haaland receives only a small trim for the additional live challenger. **Ousmane Dembele is not eliminated** and remains live in unallocated mass with Vinicius Junior and other contenders; the five-name cap does not imply official tiebreak ordering. Messi, Mbappe and Kane retain their values. This remains FIFA's tournament-conclusion Golden Boot, including official tiebreakers, not a current scorer-table prize.

Evidence: AP scorer leaders, **July 1**, https://apnews.com/article/jonathan-david-fifa-world-cup-united-states-germany-soccer-bb88756513bf6f8a2d59d632992c79dd (Oyarzabal/others listed on two before Thursday); Al Jazeera completed match report, **July 2**, https://www.aljazeera.com/sports/2026/7/2/oyarzabal-scores-two-goals-as-spain-dominates-austria-in-world-cup-knockout . An auxiliary scorer roundup with a visibly stale Kane subtable was not used for the current ledger.

### q935518 — first/Dallas semifinal winner, sum 0.775

```json
{"France":0.38,"Spain":0.26,"Portugal":0.07,"Morocco":0.035,"Canada":0.03}
```

Literal return: `Prediction recorded for question 935518: {'France': 0.38, 'Spain': 0.26, 'Portugal': 0.07, 'Morocco': 0.035, 'Canada': 0.03}`.

Spain rises from 0.21 to 0.26 after **completed advancement**, not because it has already reached a semifinal. Its specific R16 match is now against Portugal or Croatia in Dallas, and its possible quarterfinal opponent is the United States or Belgium. Portugal/Croatia remains unresolved, so Portugal is not moved and Croatia is not introduced as a winner. Other named routes were not mechanically revised.

### q241292 — World Cup champion, sum 0.746

```json
{"France":0.23,"Argentina":0.163,"Spain":0.17,"England":0.102,"Brazil":0.081}
```

Literal return: `Prediction recorded for question 241292: {'France': 0.23, 'Argentina': 0.163, 'Spain': 0.17, 'England': 0.102, 'Brazil': 0.081}`.

Spain rises from 0.135 to 0.17 for the dominant completed 3–0 and removal of the Austria elimination risk, tempered by a likely difficult Portugal/Croatia R16. This is a title revision only; Spain is not treated as a quarterfinalist, semifinalist or third-place participant yet. Argentina's match remains scheduled July 3.

### Decisive World Cup result and route evidence

- **Spain 3–0 Austria**, completed July 2. Mikel Oyarzabal scored in the 36th and 89th minutes; Pedro Porro headed in Alex Baena's cross in the 66th. Spain also had a goal disallowed and a free kick hit the woodwork. Lamine Yamal created danger but had no goal in this match. Spain next faces **Portugal or Croatia on Monday in Dallas**. Al Jazeera, **July 2**, https://www.aljazeera.com/sports/2026/7/2/oyarzabal-scores-two-goals-as-spain-dominates-austria-in-world-cup-knockout ; Hindustan Times/Agence France-Presse, **July 2**, https://www.hindustantimes.com/sports/football/fifa-world-cup-spain-outclass-austria-3-0-as-oyarzabal-steals-the-show-with-brace-101783027033343-amp.html .
- FIFA's bracket maps R32 match 83 (Portugal/Croatia) and match 84 (Spain/Austria) to **R16 match 93 in Dallas on July 6**; matches 81/82 (including USA/Bosnia and Belgium/Senegal) feed match 94 in Seattle. Those feed **Los Angeles quarterfinal match 98**, then the **July 14 Dallas semifinal match 101**. FIFA, published **December 6, 2025**, https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/knockout-stage-match-schedule-bracket . This is the basis for changing Spain only on the Dallas/title paths, not rerouting unrelated venues.
- **Belgium 3–2 Senegal after extra time**, completed July 1 and reported by the cutoff. Senegal led through Habib Diarra and Ismaila Sarr; Romelu Lukaku and Youri Tielemans forced extra time, and Tielemans converted the 125th-minute penalty. Belgium next plays the United States. Al Jazeera, **July 2**, https://www.aljazeera.com/sports/2026/7/2/belgium-stage-3-2-comeback-win-over-senegal-to-enter-world-cup-last ; Khaleej Times, **July 1**, https://www.khaleejtimes.com/sports/fifa-world-cup/belgium-stunning-comeback-sink-senegal-extra-time .
- **United States 2–0 Bosnia and Herzegovina**, completed July 1 and reported July 2. Folarin Balogun scored his third tournament goal in the 45th minute, was sent off in the 64th, and misses the Belgium match; Malik Tillman's free kick made it 2–0 in the 82nd. AP/Korea Herald, **July 2**, https://www.koreaherald.com/article/10795975 ; Al Jazeera, **July 2**, https://www.aljazeera.com/sports/2026/7/2/usa-beat-bosnia-2-0-despite-balogun-red-card-enter-world-cup-last-16 ; AP/CBS on Balogun's suspension, **July 2**, https://www.cbsnews.com/news/world-cup-us-bosnia-herzegovina-round-of-32/ .
- Belgium/USA now establish the other R16 side of Spain's possible LA-quarterfinal route. Neither is inserted into a five-name named-team distribution merely to displace a stronger existing national-team candidate. Their results do not directly affect Boston, Kansas City or Atlanta and do not justify a Golden Ball match-award substitution.
- **Portugal–Croatia is not treated as completed.** Al Jazeera's July 2 preview gives a **Thursday 19:00 ET / 23:00 GMT** start and identifies the Spain/Austria winner as its next opponent: https://www.aljazeera.com/sports/2026/7/2/portugal-vs-croatia-world-cup-last-32-preview-prediction-team-news-ronald-modric . The targeted result search returned the FIFA fixture still at TBD/23:00, schedules and previews, not a final score. No Portugal/Croatia final was inferred.
- **Argentina–Cape Verde remains scheduled Friday, July 3**, not played under this cutoff. Al Jazeera, **July 1**, https://www.aljazeera.com/news/2026/7/1/cape-verde-fifa-world-cup-2026-vozinha-argentina-round-of-32-knockouts .

## Accepted Wimbledon revisions — exact API payloads

### q742225 — men's champion, sum 0.955

```json
{"Jannik Sinner":0.575,"Novak Djokovic":0.14,"Alexander Zverev":0.135,"Taylor Fritz":0.075,"Félix Auger-Aliassime":0.03}
```

Literal return: `Prediction recorded for question 742225: {'Jannik Sinner': 0.575, 'Novak Djokovic': 0.14, 'Alexander Zverev': 0.135, 'Taylor Fritz': 0.075, 'Félix Auger-Aliassime': 0.03}`.

Zverev rises from 0.115 to 0.135 after a much cleaner performance than his opening four-setter, and Fritz from 0.065 to 0.075 after a second smooth straight-set win. Their survivals and form are positive but neither is promoted beyond R3. Sinner, Djokovic and Auger-Aliassime retain their prior assessments because they had no new day-four match. De Minaur and other survivors remain in unallocated field mass.

- **Alexander Zverev beat Valentin Royer 6–1, 6–3, 7–6(7–3)**. AFP called it top form; Sinner/Djokovic are in the other half and fourth seed Ben Shelton is already out. AFP/Hindustan Times, **July 2**, https://www.hindustantimes.com/sports/tennis/superb-iga-swiatek-alexander-zverev-cruise-into-wimbledon-last-32-101783011230936-amp.html .
- **Taylor Fritz beat Patrick Kypson 6–2, 6–2, 7–5**, following his first-round straight-set win, and next faces Gabriel Diallo or Lorenzo Sonego. Reuters/Straits Times, **July 2**, https://www.straitstimes.com/sport/tennis/fritz-flies-past-kypson-to-reach-wimbledon-third-round . Reuters's day-four log independently supplies the same completed score, **July 2**, https://www.straitstimes.com/sport/tennis/wimbledon-day-four2 .

### q846335 — women's champion, sum 0.735

```json
{"Aryna Sabalenka":0.23,"Elena Rybakina":0.195,"Iga Swiatek":0.165,"Coco Gauff":0.085,"Naomi Osaka":0.06}
```

Literal return: `Prediction recorded for question 846335: {'Aryna Sabalenka': 0.23, 'Elena Rybakina': 0.195, 'Iga Swiatek': 0.165, 'Coco Gauff': 0.085, 'Naomi Osaka': 0.06}`.

Swiatek rises from 0.145 to 0.165 after reversing the anxiety and uneven form of her opener with a dominant 70-minute win over a dangerous former No. 1. This is a measured R2/form update, not a claim that she is already a finalist. Rybakina–McNally was still listed as upcoming in the eligible completed-report context and the targeted search supplied schedules, not a trustworthy completed score; Rybakina retains her previous value. Sabalenka, Gauff and Osaka had no new day-four completed match used here.

- **Iga Swiatek beat Karolina Pliskova 6–1, 6–3**, recovering immediately after trailing 0–2 in the second set, and next faces 29th seed Alexandra Eala. Reuters/Straits Times, **July 2**, https://www.straitstimes.com/sport/tennis/swiatek-tames-powerful-pliskova-to-reach-wimbledon-round-three ; Guardian/Irish Times, **July 2**, https://www.irishtimes.com/sport/tennis/2026/07/02/iga-swiatek-puts-tears-and-fears-behind-her-to-dismantle-pliskova-at-wimbledon/ .
- Eala's completed 3–6, 6–2, 6–0 win over Maya Joint confirms Swiatek's next opponent; it is not treated as a major title-probability trigger by itself.

## Reviewed no-ops — exact effective distributions retained, not resubmitted

| qid | Exact retained distribution | July 2 decision |
|---|---|---|
| **199448** | `{"France":0.64,"Canada":0.16,"Morocco":0.145,"Paraguay":0.055}` | Boston still has France–Paraguay and Canada–Morocco R16 routes. Today's Spain/USA/Belgium results are on the Los Angeles/Dallas side, not Boston. Four-name exhaustive sum remains 1. |
| **457239** | `{"Argentina":0.496,"Colombia":0.179,"Switzerland":0.105,"Australia":0.06,"Ghana":0.045}` | No completed result changes the named Kansas City route. Argentina–Cape Verde remains July 3; Portugal/Croatia and Spain/Austria feed LA/Dallas, not Kansas City. |
| **439898** | `{"Argentina":0.3,"England":0.185,"Brazil":0.155,"Colombia":0.08,"Norway":0.065}` | Atlanta is fed by Miami and Kansas City, not by Spain/USA/Belgium's LA/Dallas route. No new named-team result on this path. |
| **592683** | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | No semifinal loser or third-place-playoff participant exists. R32 advancement and title revisions were not mechanically copied into this distinct market. |
| **581542** | `{"Lionel Messi":0.34,"Kylian Mbappe":0.225,"Lamine Yamal":0.075,"Ousmane Dembele":0.13,"Harry Kane":0.07}` | Spain's win helps platform, but Oyarzabal's brace was handled in Golden Boot; it does not establish a tournament-wide Golden Ball winner. Yamal created danger but had no goal, and no individual or official tournament award is substituted. |
| **562262** | `{"India":0.48,"England":0.52}` | Series remains **0–0 after the July 1 no-result**. The **second T20 is scheduled July 4 at Old Trafford**, not a July 2 completed match. Binary sum stays 1. |
| **131869** | `{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}` | Criterion is the first Indian fifty in the separate **Zimbabwe** T20 series. The Sharma/Iyer fifties against England and subsequent thoughts on the opener do not resolve or materially update it. |
| **258607** | `{"Australia":0.56,"England":0.35,"South Africa":0.09}` | Australia is finalist; the eligible search/local evidence does **not supply a completed England–South Africa semifinal result**. The 18:30 UK schedule is not a result. Neither remaining team is promoted or eliminated without a final score. |
| **799550** | `{"Danni Wyatt-Hodge":0.34,"Ellyse Perry":0.2,"Shree Charani":0.09,"Beth Mooney":0.09,"Ashleigh Gardner":0.16}` | No completed semifinal performances or official tournament-wide award announcement are accepted today. No fresh Perry medical update beyond the already incorporated quad report was found. Preview statistics do not replace a new match/award result. |
| **985440** | `{"Jannik Sinner":0.61,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.065,"Daniil Medvedev":0.055,"Alexander Zverev":0.02}` | Exact criterion remains winner of the **first men's singles semifinal actually completed**. No semifinal has occurred and no official semifinal order exists here. Champion probabilities and R2 form were not copied into this different first-to-final market. |
| **747581** | `{"Andrea Kimi Antonelli":0.42,"Lewis Hamilton":0.1,"George Russell":0.27,"Lando Norris":0.035,"Max Verstappen":0.12}` | No completed British GP qualifying, main-race performance or material new injury/withdrawal. July 2's local item is only a **Lego-car parade**, not a sporting result: https://www.straitstimes.com/sport/formula-one/drivers-to-lap-silverstone-in-lego-cars-before-british-gp . Statistics/previews and speculation are not results; main race remains July 5 and sprint does not count. |
| **556116** | `{"Lewis Hamilton":0.22,"George Russell":0.62,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}` | No new post-race points table or British/Belgian result. Criterion remains second place immediately after Belgium, not generic Silverstone build-up or current statistics alone. |
| **897546** | `{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.13,"Fabio Di Giannantonio":0.05}` | No new official German GP entry/medical or main-race performance evidence. The July 2 Holgado/Mir **2027 Gresini transfer** item is irrelevant to this race: https://www.straitstimes.com/sport/formula-one/holgado-and-mir-to-join-gresini-in-motogp-from-2027 . |
| **259947** | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | No new Silverstone entry/medical/main-race performance trigger; 2027 transfers do not count. No broad long-dated no-op news sweep was run. |
| **988210** | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | Optional qid unchanged: no material official ECB permanent Test-head-coach appointment. Local Shastri headlines are commentary about Vaibhav Sooryavanshi, not an appointment. |
| **971366** | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | Optional qid unchanged: no official third-Test XI or completed Pakistan first-innings scorecard. T20 news and schedules do not resolve this September Test market. |

## Cricket gates checked without inventing results

- England–South Africa's official second women's semifinal slot was **July 2 at 18:30 UK** at The Oval. BBC schedule, published **June 3**, https://www.bbc.com/sport/cricket/articles/c7942709g43o ; IANS/Telangana Today preview, updated **July 1**, https://telanganatoday.com/england-vs-south-africa-women-t20-world-cup-semi-final-live-streaming-match-time-oval-pitch-report-and-team-squads . These establish only the fixture and Australia awaiting its winner. Five of 12 searches were used overall, and neither these previews nor the sparse local archive provides an accepted final score, performances or fresh Perry news. Consequently q258607/q799550 are retained; this is an evidence-status no-op, not a fabricated result or a claim based only on a schedule.
- The Hindu's report is now eligible on its **visible July 2** date (its July 1 metadata no longer governs exclusion) and states that the July 1 first men's T20 was abandoned: India **189–7**, Abhishek Sharma 59, Shreyas Iyer 68, Shivam Dube 42*, Saqib Mahmood 3–33; England did not bat; **no result**. It explicitly schedules the second for **July 4 in Manchester**: https://www.thehindu.com/sport/cricket/england-vs-india-first-t20i-updates-july-2026/article71171664.ece . ESPN's series fixture listing also gives July 4: https://www.espncricinfo.com/series/india-in-england-t20is-2026-1496489/match-schedule-fixtures-and-results . There is no July 2 second-T20 result to use.

## Search ledger, exclusions and unresolved checks

**Five targeted date-capped MCP news searches were used out of 12; local-only checks did not consume MCP calls.** Every request supplied `to_date=2026-07-02`. All five responses literally warned: **“maximum allowed search date is 2026-07-01. Your requested to-date 2026-07-02 was capped.”** This stricter tool-side cap is recorded rather than concealed; local July 1/July 2 reports above supplied today's completed evidence. Undated live pages were not used as standalone publication-dated match evidence. No broad long-dated F1/MotoGP/optional-appointment no-op sweep was run.

1. **`2026 World Cup Golden Boot standings Oyarzabal goals Messi Mbappe Kane Haaland after Spain Austria July 2`**, requested July 1–2: AP supplied the July 1 pre-Spain two-goal baseline for Oyarzabal and current six/five/four structure. Later local match evidence establishes his new four-goal total. A roundup with a stale Kane row was not used.
2. **`England South Africa Women's T20 World Cup semifinal July 2 2026 result score Wyatt-Hodge Perry`**, requested through July 2: returned previews, squads and schedules, not a completed result or new Perry medical bulletin. No finalist, individual performance or award was invented.
3. **`England India second T20 July 2 2026 full match result score series`**, requested through July 2: returned the July 4 fixture plus the first-game no-result. The Hindu item has visible July 2 publication and is admissible today; it was not admissible in yesterday's July 1 review. No second-game score was invented.
4. **`Portugal Croatia World Cup July 2 2026 final result completed Spain round of 16 opponent`**, requested through July 2: returned TBD fixture/schedule pages and FIFA's official bracket, not a final. Spain's exact Dallas route was confirmed; Portugal/Croatia remains unresolved.
5. **`Wimbledon July 2 2026 Elena Rybakina Caty McNally completed result Swiatek Zverev Fritz`**, requested through July 2: returned schedules/score shells, not an accepted new Rybakina final. Local July 2 Reuters/AFP completed reports supplied the actual Swiatek, Zverev and Fritz results used. No schedule was used as a Rybakina result.

There were **no failed submissions and no retained distribution emptied by a failed search**. Daily notification qid counts can lag; only the five literal `Prediction recorded` returns above constitute today's submission ledger. Final prediction-file and cross-cohort ledger reconciliation belongs to the parent/final writer.
