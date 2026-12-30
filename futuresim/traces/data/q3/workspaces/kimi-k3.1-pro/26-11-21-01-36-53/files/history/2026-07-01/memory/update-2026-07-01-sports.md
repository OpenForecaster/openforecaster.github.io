# Sports forecast review — 2026-07-01

## Scope, cutoff and actual submission ledger

Assigned review only: **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 131869, 258607, 799550, 985440, 742225, 846335, 747581, 556116, 897546, 259947**, with **988210/971366** only upon material official news. Read all 21 current titles, criteria and effective `my_prediction` values, reconciled all seven persisted prediction files latest-wins against `market.csv`, and read the June 30 sports handoff. Market and prediction records were not modified. No `next_day` call.

The local JSONL contains **2,588 rows; exactly 2,318 have `date_publish=2026-07-01` and 270 are future-dated and excluded**. Null/empty content was excluded. Every accepted source below is publication-dated **2026-07-01**, even where the underlying match was played June 30. Search results whose visible article dateline/publication date was July 2 were excluded even if MCP metadata said July 1. Schedules, previews and intermediate live scores were not promoted to completed results.

**Eight changed forecasts submitted and accepted verbatim: 201629, 439898, 241292, 581542, 562262, 742225, 985440, 846335. Submission failures: none. Date-capped MCP news searches: 6 of the allowed 12. API submissions are logged separately. No unchanged forecast was resubmitted.** Every accepted payload has one to five real named outcomes and finite nonnegative probabilities summing to at most 1. The unallocated remainder is retained live-field mass, not a placeholder.

## Accepted World Cup award and title revisions — exact API payloads

### q201629 — Golden Boot, sum 0.930

```json
{"Lionel Messi":0.35,"Kylian Mbappe":0.31,"Harry Kane":0.105,"Erling Haaland":0.09,"Ousmane Dembele":0.075}
```

Kane's completed two-goal performance moves him to **five tournament goals**, level with Haaland and one behind Messi/Mbappe. He enters explicitly at 0.105. Haaland falls because another live five-goal challenger now exists and Norway next faces Brazil; Messi and Dembele receive small competitor-field trims. Vinicius Junior remains live on four goals in unlisted mass rather than being treated as eliminated. This remains the official award at tournament conclusion, including FIFA tiebreakers, not a current-scorer prize.

### q241292 — World Cup champion, sum 0.711

```json
{"France":0.23,"Argentina":0.163,"Spain":0.135,"England":0.102,"Brazil":0.081}
```

England receives a modest increase from 0.097 for confirmed advancement, tempered by its poor long stretches against DR Congo and a confirmed away R16 match against unbeaten, clean-sheet Mexico at Azteca. Mexico remains in unlisted live-field mass. No title probability is inferred for Argentina or other teams whose R32 fixture has not been played.

### q581542 — Golden Ball, sum 0.840

```json
{"Lionel Messi":0.34,"Kylian Mbappe":0.225,"Lamine Yamal":0.075,"Ousmane Dembele":0.13,"Harry Kane":0.07}
```

Kane enters for a match-deciding brace, five tournament goals and continued England platform. This is a smaller adjustment than Mbappe's previous dominant 3–0/two-goal revision because England needed two late goals in a difficult 2–1 match. Vinicius remains live and unlisted. This remains the tournament-wide award, not England's match award or a duplicate of the Golden Boot arithmetic.

### Decisive World Cup result and scorer evidence

- **England 2–1 DR Congo**, completed July 1. Brian Cipenga scored in the seventh minute; Harry Kane headed the 75th-minute equaliser and scored the 86th-minute winner. Kane now has **five tournament goals** and 13 career World Cup goals. England plays Mexico at Azteca on Sunday. Sources: Al Jazeera, **July 1**, https://www.aljazeera.com/sports/2026/7/1/kane-double-fires-england-to-comeback-win-over-dr-congo-at-world-cup-2026 ; Irish Times, **July 1**, https://www.irishtimes.com/sport/soccer/2026/07/01/harry-kane-double-rescues-england-after-dr-congo-threaten-huge-world-cup-shock-in-atlanta/ ; AP/CBS, **July 1**, https://www.cbsnews.com/atlanta/news/congo-leads-england-1-0-at-halftime-in-the-round-of-32-at-the-world-cup/ . The CBS URL retains an earlier halftime slug, but its current headline and body explicitly report the completed 2–1 result; no halftime score was used.
- **Mexico 2–0 Ecuador**, completed June 30 and reported July 1. Julian Quinones scored in the 22nd minute, his third of the tournament, and assisted Raul Jimenez in the 31st. Mexico won all three group games and still has not conceded in the tournament. Ecuador finished with ten men. Sources: Reuters/Irish Times, **July 1**, https://www.irishtimes.com/sport/soccer/2026/07/01/mariachi-time-as-mexico-end-world-cup-knockout-drought-with-last-32-win-over-ecuador/ ; Al Jazeera, **July 1**, https://www.aljazeera.com/news/2026/7/1/mexico-ecuador-fifa-world-cup-2026-score-jimenez-quinones-hincapie ; Khaleej Times, **July 1**, https://www.khaleejtimes.com/sports/fifa-world-cup/mexico-ecuador-world-cup-last-16-40-year-curse .
- Pre-England scorer ledger corroboration: **Mbappe 6 with two assists; Messi 6 with zero assists; Haaland 5; Dembele 4 with two assists; Vinicius Junior 4 with one assist**. Al Jazeera Golden Boot roundup, **July 1**, https://www.aljazeera.com/sports/2026/7/1/who-is-leading-the-race-for-the-fifa-world-cup-2026-golden-boot-award . Kane's subsequent completed match lifts him to five.
- **Argentina–Cape Verde is not complete.** Al Jazeera's July 1 preview explicitly schedules it for **Friday, July 3 in Miami**: https://www.aljazeera.com/news/2026/7/1/cape-verde-fifa-world-cup-2026-vozinha-argentina-round-of-32-knockouts . No Argentina result was invented.
- The England–Mexico result only directly affects the Miami-to-Atlanta route and tournament-wide markets. It does not reroute Boston, Kansas City or Dallas. The conditional advancement and difficult next opponent largely offset, so the title and Atlanta increases are deliberately modest.

## Accepted Atlanta semifinal revision — exact API payload

### q439898 — Atlanta semifinal winner, sum 0.785

```json
{"Argentina":0.3,"England":0.185,"Brazil":0.155,"Colombia":0.08,"Norway":0.065}
```

England rises from 0.18 for completed R32 survival. Mexico is now its specific R16 opponent, and Mexico's perfect group record/four straight clean sheets plus home venue cap the uplift. Other named routes were not mechanically moved. Mexico retains real unlisted probability on the Miami-to-Atlanta branch.

## Accepted England–India T20 series revision — exact API payload

### q562262 — series winner, exhaustive binary sum 1.000

```json
{"India":0.48,"England":0.52}
```

The first T20I was **abandoned with no result**, series **0–0**, after India made **189–7 in 20 overs** and England did not bat. Shreyas Iyer made 68 off 47, Abhishek Sharma 59 off 24 and Shivam Dube 42 not out off 21; Saqib Mahmood took 3–33. India gains from its recovery after 6–2 and its improved batting display, but England retains a small home-series edge because 189 was reported around par and there was no chase or match win. Four playable fixtures remain at most. Source: BBC, **July 1**, https://www.bbc.com/sport/cricket/articles/cjegnjq72yqo . The Hindu report was excluded because its visible publication time was July 2 despite MCP metadata.

This fifty is in the **England series**, not the separate July Zimbabwe series. It therefore does not resolve or revise q131869.

## Accepted Wimbledon men's revisions — exact API payloads

### q742225 — men's champion, sum 0.925

```json
{"Jannik Sinner":0.575,"Novak Djokovic":0.14,"Alexander Zverev":0.115,"Taylor Fritz":0.065,"Félix Auger-Aliassime":0.03}
```

Djokovic receives the largest upward revision after his dominant straight-set win; Sinner receives a smaller increase for a much cleaner second-round performance than his opening five-setter. Third seed Auger-Aliassime enters the five-name distribution after his own completed straight-set advance. Zverev and Fritz did not play new day-three matches and retain their previous values. Medvedev and other live players remain in unallocated mass.

### q985440 — first player to reach the men's final, sum 0.940

```json
{"Jannik Sinner":0.61,"Novak Djokovic":0.19,"Félix Auger-Aliassime":0.065,"Daniil Medvedev":0.055,"Alexander Zverev":0.02}
```

Today's exact market title is **“Who will be the first player to reach the men's singles final at Wimbledon in 2026?”** The criteria operationalize this as the **winner of the first men's singles semifinal completed**, according to official results. This title phrasing was not silently replaced with “first semifinal winner” as an independent scheduling assumption, and no court schedule was treated as semifinal order. The distinction is not by itself a material forecast change without an official semifinal order. This payload therefore updates only completed match advancement/form: Djokovic +0.03, Sinner +0.01 and Auger-Aliassime +0.005. Medvedev's laboured four-set survival leaves him unchanged, and Zverev did not play. Champion odds were not copied.

### Completed men's evidence

- **Novak Djokovic beat Stefanos Tsitsipas 6–3, 6–4, 6–2** in 1h38 and next plays Arthur Rinderknech. The Standard called it his best performance of the Championships so far. The Standard, **July 1**, https://www.standard.co.uk/sport/tennis/wimbledon-2026-djokovic-vs-tsitsipas-result-b1288416.html . An ABC article visibly published July 2 and July 2 liveblog updates were not used.
- **Jannik Sinner beat Nuno Borges 7–6(4), 7–6(2), 6–4**, avoiding another long match after his opening five-setter. Reuters/Straits Times, **July 1**, https://www.straitstimes.com/sport/tennis/sinner-stays-clear-of-trouble-against-borges-to-reach-round-three .
- **Felix Auger-Aliassime beat Dino Prizmic 7–6(2), 6–3, 7–5** and next plays qualifier Michael Zheng. **Daniil Medvedev beat Daniel Merida 3–6, 6–3, 7–5, 6–2** after lacking rhythm early. Reuters full day-three results via SRN News, **July 1**, https://srnnew
[...truncated]