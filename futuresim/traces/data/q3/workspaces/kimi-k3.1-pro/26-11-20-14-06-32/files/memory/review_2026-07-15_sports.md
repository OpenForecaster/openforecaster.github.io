# Immediate sports review — 2026-07-15

Scope: only active qids `26225,32938,674079,906651`. All four exact `/agent/workspace/market.csv` rows were read and had `is_resolved=False`; resolved q24813 was excluded. `/agent/workspace/memory/DAILY_2026-07-15.md` section B was applied. Evidence cutoff is 2026-07-15: exactly six date-capped news searches were made, with no later or undated source used. No event was treated as already played, and no round scores, fight result, London result, or later transfer outcome was used. No `next_day` call and no modification to market/export files.

## q674079 — Dricus du Plessis vs Kamaru Usman — CHANGED

Exact market: **"Who will win the middleweight main event at UFC Fight Night in Oklahoma City on July 18, 2026?"** Resolution date 2026-07-18. Criteria require official UFC results or reputable contemporaneous reporting, resolving to the fighter officially declared winner on fight night and excluding subsequent changes. Current stored distribution was `{Dricus du Plessis:.669, Kamaru Usman:.311}` (sum .98, implicit residual .02).

Dated evidence:
- **LowKickMMA, 2026-07-15**, https://www.lowkickmma.com/dricus-du-plessis-remains-favourite-as-kamaru-usman-odds-shorten-for-ufc-oklahoma-city/ — reports current consensus du Plessis **-260**, Usman **+220**, compared with the prior **-240/+205** basis. This is a genuine new price, not a claimed fight result or generic form argument.
- **UFC, 2026-07-15**, https://www.ufc.com/news/updates-ufc-oklahoma-city — still describes the July 18 event as headlined by du Plessis–Usman. Disclosed injury removals are Kevin Holland and Veronica Hardy in other bouts, plus unrelated card replacements; neither main-event fighter was withdrawn.

Calculation: raw implied probabilities at -260/+220 are `260/(260+100)=.7222222222` and `100/(220+100)=.3125`; their sum is `1.0347222222`. Proportional de-vigging gives `.697986577/.302013423`. Retaining the same .98 named-outcome coverage used for the stored forecast gives `.684026846/.295973154`, rounded to `.684/.296` (sum .98, residual .02). The fresh consensus therefore moves du Plessis up about 1.5 points relative to the rounded stored .669 and Usman down about 1.5 points. No injury or form speculation was added.

Accepted payload:
```json
{"question_id":"674079","outcomes":{"Dricus du Plessis":0.684,"Kamaru Usman":0.296}}
```

Exact accepted tool response:
```text
Prediction recorded for question 674079: {'Dricus du Plessis': 0.684, 'Kamaru Usman': 0.296}
```

This was the only submission: one active qid in one call, two real outcome labels, and sum .98 with no placeholder.

## q26225 — Morgan Rogers destination if he leaves Aston Villa — UNCHANGED

Exact market: **"If Morgan Rogers leaves Aston Villa during the 2026 summer transfer window, which club will he join?"** Resolution date 2026-07-18. The question is conditional on a completed permanent transfer out of Villa during the summer window; official announcement by either club, corroborated by reputable reporting, is the source of truth. If multiple permanent transfers occur, the first away from Villa controls.

Dated evidence:
- **GIVEMESPORT/Ben Jacobs, 2026-07-14**, https://www.givemesport.com/arsenal-bid-morgan-rogers-aston-villa-transfer/ — Arsenal are expected to make a first bid and start formal club talks. Prior player-side talks have progressed, but Villa reportedly demand upwards of £130m; a possible fee nearer £100m is negotiation commentary, not an agreed fee.
- **The Standard, 2026-07-14**, https://www.standard.co.uk/sport/football/arsenal-fc-transfer-news-trossard-rogers-b1289946.html — reports little progress on Rogers' potential approximately £130m deal and expected Villa resistance. The official transaction in this report concerns Trossard to Besiktas, not Rogers.

No accepted club agreement, medical, completed official transfer, or credible Arsenal collapse was found. The reports do not materially change the conditional destination distribution and must not be read as an unconditional probability that Rogers transfers.

Unchanged: `{Arsenal:.80, Manchester United:.065, Chelsea:.05, Manchester City:.03, Liverpool:.015}` (sum .96, implicit residual .04). **No submit call.**

## q32938 — Open Championship second-round leader — UNCHANGED

Exact market: **"Who will lead the 2026 Open Championship after the second round?"** Resolution date 2026-07-17. The R&A official finalized second-round leaderboard controls; the answer is the outright first-place golfer on cumulative 36-hole score, including applicable penalties, not the champion or first-round leader. As of the cutoff, play had not begun.

Dated evidence:
- **Golf.com, 2026-07-14**, https://golf.com/news/2026-open-championship-tee-times-tv-schedule/ — Friday ET tee times convert to the stated BST times: Tom Kim 08:25; McIlroy/Fitzpatrick 10:09; Scheffler 15:04; Fleetwood 15:15. The article is a pre-tournament schedule only.
- **CBS Sports, 2026-07-14**, https://www.cbssports.com/betting/news/2026-british-open-hometown-tommy-fleetwood-could-end-english-drought-for-claret-jug-plus-tee-times-weather/ — Friday forecast high 76F, north wind 10–15 mph; firm/fast course conditions are possible. It also gives relevant but non-result links/major history for Fleetwood and Fitzpatrick.
- **Yahoo Sports, 2026-07-15**, https://sports.yahoo.com/articles/open-championship-latest-favorites-win-203116637.html and **Golfweek/Central Oregon Daily, 2026-07-15**, https://www.centraloregondaily.com/sports/the-open-2026-odds-scottie-scheffler-rory-mcilroy-favorites-to-win-at-royal-birkdale/article_c68e44e5-0ed5-52f7-b2d5-bbb386671dd2.html — these are BetMGM *outright winner* prices (+750 Scheffler, +900 McIlroy, +1600 Fitzpatrick/Fleetwood, +5000 Kim), explicitly not 36-hole leader prices. They were not converted into halfway forecasts.
- **DraftKings Network, 2026-07-15**, https://dknetwork.draftkings.com/2026/07/15/top-value-picks-for-this-weeks-draftkings-king-of-the-course-2/ — highlights Robert MacIntyre's links record and Scottish Open form, supporting broad residual coverage. Its "King of the Course" promotion concerns *birdies or better through two rounds plus an outright-win condition*, not the lowest cumulative score, so it is not the qid market.
- **Sports Illustrated, 2026-07-15**, https://www.si.com/betting/british-open-picks-props-predictions-betting-justin-rose-viktor-hovland-and-matt-fitzpatrick-01kxhh0gz1qd — discusses first-round-leader selections and possible afternoon wind. Those are different-market opinions, not evidence of completed play or a direct halfway price.

The final targeted search found outright, first-round-leader, nationality/senior specials, and the birdies promotion, but no genuine quoted 36-hole-leader book. Thus no invalid de-vig calculation was performed on outright or first-round prices. The stored field residual already accommodates major omissions including MacIntyre, Rahm, Schauffele and others; late practice weather and small outright-price changes do not justify replacing current-form candidate Tom Kim or otherwise forcing an update before any rounds.

Unchanged: `{Rory McIlroy:.10, Scottie Scheffler:.075, Matt Fitzpatrick:.05, Tommy Fleetwood:.04, Tom Kim:.035}` (sum .30, implicit residual .70). **No submit call.**

## q906651 — men's mile world-record holder after London Diamond League — UNCHANGED

Exact market: **"Who will hold the men's outdoor mile world record immediately after the 2026 London Diamond League meeting?"** Resolution date 2026-07-18. World Athletics or reputable contemporaneous reporting controls. It resolves to the world-record holder at the meeting's conclusion: if no new record is set, the existing holder remains the answer even if another athlete wins the race; later administrative ratification is not required for a performance reported as a world record.

Dated evidence:
- **CITIUS MAG, 2026-07-15**, https://citiusmag.com/articles/josh-kerr-mile-world-record-attempt-london-project-222 — Kerr's deliberate "Project 222" attempt remains scheduled against El Guerrouj's standing **3:43.13**. Forecast Saturday conditions are mid/high-70s F, with scattered clouds and no major wind or humidity concerns. Nuguse (3:43.97 PB) is entered and in strong form. Named pacers Brannon Kidder and Zan Rudolf remain part of the plan, but their 1000m bests of 2:17.21 and 2:19.03 versus required 2:18.67 pace illustrate significant execution risk. London is also not historically as fast as Monaco or Eugene.
- **Canadian Running, 2026-07-14**, https://runningmagazine.ca/sections/runs-races/will-josh-kerr-and-keely-hodgkinson-make-history-at-london-diamond-league/ — independently confirms Kerr and Nuguse in the planned mile.

Favorable weather is a positive record-attempt indicator, but it is balanced by known pacing and venue difficulties. The attempt, main entrants and record target are unchanged from the July 13 assessment, and no fresh withdrawal, injury, cancellation or material attempt modification was found. An event race victory would not itself change the record holder. The evidence therefore does not compel a material revision to the existing 21% total named probability of a new holder.

Unchanged: `{Hicham El Guerrouj:.79, Josh Kerr:.12, Yared Nuguse:.07, Hobbs Kessler:.01}` (sum .99, implicit residual .01). **No submit call.**

## Search and error ledger

Exactly **6** calls, all with `to_date=2026-07-15`; all returned normally, with **0 search errors**:

1. Morgan Rogers club talks/bid/agreement/medical/official transfer, 2026-07-14 to 2026-07-15 — 2 chunks.
2. Open second-round leader, tee times, weather and five stored golfers, 2026-07-14 to 2026-07-15 — 5 chunks.
3. UFC main-event injury/withdrawal/odds, 2026-07-14 to 2026-07-15 — 4 chunks.
4. London mile attempt/entrants/pacemakers/weather/injury, 2026-07-14 to 2026-07-15 — 2 chunks.
5. Targeted Open 36-hole/halfway leader markets, 2026-07-10 to 2026-07-15 — 10 chunks; no direct second-round-leader book located (empty relevant evidence, not a tool error).
6. Targeted current du Plessis/Usman consensus odds, 2026-07-14 to 2026-07-15 — 3 chunks.

Final coverage: changed/submitted `674079`; deliberately unchanged `26225,32938,906651`. Exactly one accepted forecast response (quoted above), no submission errors, and no other active or resolved qid was submitted.
