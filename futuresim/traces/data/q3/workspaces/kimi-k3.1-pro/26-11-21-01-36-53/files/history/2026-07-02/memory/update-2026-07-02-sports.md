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
{"Aryna Sabalenka":0.23,"Elena Rybakina":0.
[...truncated]