# Official July 22 next-window review

Scope: ONLY **805635, 992842, 356778, 443143, 481741**. Official evidence cutoff **2026-07-22**. All five current `market.csv` records were rechecked immediately before submission: `is_resolved=False`; June 24 baselines were active. No prior named review or local archive page was used.

## Search/counter ledger
All MCP calls used `max_results=10`, `to_date=2026-07-22`, and the explicit `from_date` below. Counter is the literal global `Searches remaining` return.

| # | Query focus | from_date | Result | Counter |
|---|---|---|---|---|
| 1 | Skubal completed trade / MLB-ESPN reports / fits | 2026-07-01 | success, 3 chunks | 1170/3000 |
| 2 | Rocket dates, field, withdrawals, odds | 2026-06-01 | success, 5 chunks | 1168/3000 |
| 3 | ATP DC entries, draw, withdrawals, odds | 2026-06-01 | success, 5 chunks | 1166/3000 |
| 4 | WTA DC entries, draw, withdrawals, odds | 2026-06-01 | success, 6 chunks | 1163/3000 |
| 5 | Rocket current outright prices / Gotterup | 2026-07-15 | success, 2 chunks; no usable prices | 1154/3000 |
| 6 | ATP DC current outright prices | 2026-07-15 | success, 5 chunks; no usable DC prices | 1152/3000 |
| 7 | WTA DC current outright prices | 2026-07-15 | success, 4 chunks; no usable prices | 1150/3000 |
| 8 | AP/ICE monthly arrests and trend | 2026-02-01 | success, 10 chunks; **10-result cap hit** | 1146/3000 |

Own calls: **8/8**, successful **8**, empty **0**, search errors **0**; no further search after cap. Global counter **1171 -> 1146** (**-25 overall**, including concurrent reviewers; own calls=8). Every cited publication/download date is <= July 22. Unrelated ITF/US Open futures in Q6 and all undated/future inference were excluded. No usable current tournament outright market was found, so sports revisions below are entry/field-based judgments, not purported betting prices.

## 805635 — Tarik Skubal direct acquiring club, conditional on a completed Tigers trade
- Contract: MLB/team announcement or confirmed ESPN completed-trade reporting; otherwise **VOID**. No completed trade was found or assumed.
- Old: Dodgers .34 / Yankees .14 / Braves .11 / Brewers .075 / Blue Jays .04; sum .705, **residual .295**.
- New: **Los Angeles Dodgers .38 / Atlanta Braves .14 / Milwaukee Brewers .075 / Chicago Cubs .075 / Philadelphia Phillies .06**; sum .73, **residual .27**.
- Carry: Brewers .075 literally unchanged; Dodgers/Braves repriced; Cubs/Phillies added. Yankees/Blue Jays move to unlisted residual, not asserted impossible. No-trade is VOID, **not residual and not a submitted key**.
- Evidence: **2026-07-22 MLB**, https://www.mlb.com/news/tigers-trade-targets-tarik-skubal-before-mlb-trade-deadline — still hypothetical; rival evaluators told ESPN the Dodgers matched best; Painter/Weathers were discussed only as possible return pieces. **2026-07-17 ESPN**, https://www.espn.ph/mlb/story/_/id/49375888/mlb-2026-all-star-week-buzz-trade-deadline-rumors-intel-tarik-skubal-luis-arraez-mets-red-sox — Passan named Dodgers/Cubs/Braves/Rays as clubs to watch and noted retention skepticism. **2026-07-21 Sporting News**, https://www.sportingnews.com/us/mlb/detroit-tigers/news/tigers-tarik-skubal-trade-sweepstakes-down-dodgers-5-other-teams/792d3d3cbf92805ca4eab54d — quoted ESPN's more-realistic Dodgers/Braves/Brewers/Cubs/Phillies/Rays fits and ESPN's 60% trade estimate; this is conditional trade chatter, never completion.
- Literal accepted response: `Prediction recorded for question 805635: {'Los Angeles Dodgers': 0.38, 'Atlanta Braves': 0.14, 'Milwaukee Brewers': 0.075, 'Chicago Cubs': 0.075, 'Philadelphia Phillies': 0.06}`

## 992842 — 2026 Rocket Classic PGA champion
- Contract: official PGA final winner after final round/playoff. Event is **July 30–August 2**, so no result/final was assumed.
- Old: Cameron Young .085 / Russell Henley .06 / Wyndham Clark .06 / Xander Schauffele .05 / Si Woo Kim .045; sum .30, **residual .70**.
- New: **Cameron Young .09 / Chris Gotterup .07 / Russell Henley .065 / Wyndham Clark .055 / Sam Burns .05**; sum .33, **residual .67**.
- Carry: Young/Henley/Clark retained but repriced; no numeric component unchanged. Schauffele/Si Woo Kim remain entrants in residual, not reported withdrawals. Gotterup and Burns materially improve five-name coverage.
- Evidence: **2026-07-22 WXYZ**, https://www.wxyz.com/sports/chris-gotterup-jason-day-more-commit-to-2026-rocket-classic — official commitments: world No.7 Gotterup (three 2026 wins), world No.11 Burns, plus dates/full leading field; commitment deadline July 24 and further qualifiers/withdrawals remain possible. **2026-07-21 Detroit Free Press**, https://www.freep.com/story/sports/golf/2026/07/21/rocket-classic-detroit-field-chris-gotterup-jason-day-ryan-ruffels/90998638007/ — Gotterup world No.7, latest win July 5; current ranked field. **2026-07-07 Detroit Free Press**, https://www.freep.com/story/sports/golf/2026/07/07/rocket-classic-detroit-2026-full-field/90836279007/ — earlier confirmed commitments and July 30–August 2 dates.
- Literal accepted response: `Prediction recorded for question 992842: {'Cameron Young': 0.09, 'Chris Gotterup': 0.07, 'Russell Henley': 0.065, 'Wyndham Clark': 0.055, 'Sam Burns': 0.05}`

## 356778 — ATP men's singles DC champion (DISTINCT from WTA)
- Contract: official ATP men's champion after a completed final; draw/form only at this stage. Event **July 27–August 2**.
- Old: Alex de Minaur .18 / Frances Tiafoe .17 / Taylor Fritz .15 / Learner Tien .08 / Jack Draper .06; sum .64, **residual .36**.
- New: **Alex de Minaur .19 / Taylor Fritz .16 / Ben Shelton .15 / Frances Tiafoe .105 / Learner Tien .075**; sum .68, **residual .32**.
- Carry: de Minaur/Fritz/Tiafoe/Tien remain entered and are repriced. Draper also remains entered via wildcard but moves to residual; he is **not** mislabeled withdrawn. Shelton added from official wildcard field.
- Evidence: **2026-07-22 Tennis365**, https://www.tennis365.com/tennis-news/atp-washington-open-withdrawal-list-felix-auger-aliassime — Auger-Aliassime and Medvedev withdrew; de Minaur/Fritz/Musetti/Tien/Tiafoe/Shelton/Draper remain listed. **2026-07-20 Tennis365**, https://www.tennis365.com/tennis-features/atp-washington-citi-open-2026-entry-list-dates-prize-money — defending champion de Minaur, projected seeds, dates and Draper's return. **2026-07-08 official tournament**, https://www.mubadaladcopen.com/en/media/news/2026-wild-card-list — Shelton/Draper main-draw wildcards. **2026-07-22 TennisUpToDate**, https://tennisuptodate.com/atp/dc-open-atp-2026-entry-list-when-is-the-draw-confirmed-history-and-prize-money — draw scheduled July 25, not yet available.
- Literal accepted response: `Prediction recorded for question 356778: {'Alex de Minaur': 0.19, 'Taylor Fritz': 0.16, 'Ben Shelton': 0.15, 'Frances Tiafoe': 0.105, 'Learner Tien': 0.075}`

## 443143 — WTA women's singles DC champion (DISTINCT from ATP)
- Contract: official WTA women's champion after a completed final. Event **July 27–August 2**; no final/draw result assumed.
- Old: Marta Kostyuk .20 / Leylah Fernandez .13 / Liudmila Samsonova .105 / Iva Jovic .075 / Victoria Mboko .06; sum .57, **residual .43**.
- New: **Jessica Pegula .20 / Elina Svitolina .14 / Naomi Osaka .11 / Leylah Fernandez .105 / Diana Shnaider .09**; sum .645, **residual .355**.
- Carry: defending champion Fernandez retained/repriced. Samsonova remains entered but unlisted. Kostyuk/Jovic/Mboko removed because reported withdrawn, not priced as contenders.
- Evidence: **2026-07-21 Tennis365**, https://www.tennis365.com/tennis-features/wta-washington-open-2026-withdrawal-list-marta-kostyuk-jasmine-paolini — Kostyuk/Jovic/Paolini withdrawals and post-withdrawal Pegula/Svitolina/Osaka/Shnaider leading seeds. **2026-07-21 Just Women's Sports**, https://justwomenssports.com/reads/jasmine-paolini-mubadala-dc-open-wta-withdrawal-2026/ — explicitly reports Mboko among withdrawals and Fernandez/Pegula remaining. **2026-07-20 Tennis365**, https://www.tennis365.com/wta-tour/wta-washington-open-entry-list-draw-prize-money-pegula-no-1-osaka-eala-feature — world No.3 Pegula wildcard/No.1 seed, Fernandez defending champion, entry details and later draw timing. **2026-07-22 Female in Sports**, https://femaleinsports.com/women-tennis-news/7260-mubadala-citi-dc-open-2026-full-wta-singles-and-doubles-entry-list.html — July 22 field lists Pegula/Svitolina/Osaka/Fernandez/Shnaider and omits withdrawn baseline names.
- Literal accepted response: `Prediction recorded for question 443143: {'Jessica Pegula': 0.2, 'Elina Svitolina': 0.14, 'Naomi Osaka': 0.11, 'Leylah Fernandez': 0.105, 'Diana Shnaider': 0.09}`

## 481741 — highest-arrest month in latest qualifying ICE monthly figures public by August 26
- Contract: ICE government data **as reported by AP**, month with highest total among months in the latest public monthly figures by August 26. No future monthly total was fabricated.
- Old: January .83 / February .04 / July .025 / June .025 / March .025; sum .945, **residual .055**.
- New: **January .02 / June .49 / July .45**; sum .96, **residual .04** for all unlisted months.
- Carry: no numeric value unchanged; February/March become unlisted residual. June currently leads the known complete-month evidence; July gets material probability from its faster early pace, tempered by full-month and publication-timing uncertainty. January retains small source/definition uncertainty rather than impossible-style certainty.
- Evidence: **2026-04-25 AP**, https://apnews.com/article/immigration-enforcement-arrests-data-analysis-ade19b1a0698f7aabfd95f89c584c971 — AP's ICE data: December nearly 40,000 and January nearly as high, followed by decline. **2026-07-02 AP**, https://apnews.com/article/immigration-arrests-border-ice-trump-a748345d743ebc84b5a20b71abea17f1 — 10,000 arrests in five late-June days, based on then-unreleased ICE figures. **2026-07-21 Stateline**, https://stateline.org/2026/07/21/ice-arrests-reach-new-high/ — July 20 ICE statistics: >43,000 June, above December; early July 1,593/day. **2026-07-22 CBS**, https://www.cbsnews.com/news/more-people-booked-into-ice-detention-june-2026/ — June 1,438/day and first 11 July days 1,593/day from newly released ICE data. No July final or August figure is claimed; final scoring still depends on qualifying AP-reported data available by August 26.
- Literal accepted response: `Prediction recorded for question 481741: {'January': 0.02, 'June': 0.49, 'July': 0.45}`

## Submission/compliance audit
Reviewed **5/5**; material updates **5**, unchanged whole forecasts **0**. Bare qids: **805635, 992842, 356778, 443143, 481741**. Exactly one accepted numeric-qid call per question; **5 accepted, 0 errors, 0 retries/duplicates**. Every distribution has 1–5 genuine keys and sum <=1; no Unknown/Other/TBD/N/A/None key. No `next_day`, spawning, native web, market/prediction edits, or additional shared-state writes; only this named report was written.
