# July 12 other-sports review

Cutoff: **2026-07-12 only**. Runtime November 2026 was not used. Scope exactly active **24813, 259947, 26225, 32938, 906651, 674079**. Read all six exact multiline records, current predictions, backgrounds, resolution criteria and active flags in `/agent/workspace/market.csv`, `DAILY_AGENT_PROTOCOL.md`, `DAILY_2026-07-12.md`, July 10 `review_2026-07-10_midjuly.md`, July 11 `review_2026-07-11_wimbledon_motor_tour.md`, and the older June 29 mid-July baseline for UFC/London mile. All six assigned rows were `is_resolved=False`, blank ground truth. **Four material updates accepted once each; q24813 and q26225 unchanged with zero calls. No `next_day`.**

## 24813 — Tour de France stage 11: UNCHANGED, NO CALL

Criterion retained: rider officially classified winner of **stage 11**, after confirmed penalties. The event remains the **flat Vichy–Nevers 161.3 km stage on July 15**, not stage 9, the intervening mountain stage, or a general-classification question.

Retained exactly, named sum **0.80**, residual **0.20**:

```json
{"Tim Merlier":0.33,"Olav Kooij":0.17,"Jasper Philipsen":0.12,"Biniam Girmay":0.11,"Max Kanter":0.07}
```

Current evidence:

- Actual completed **stage 9 on July 12**: Mathieu van der Poel won the heat-shortened Malemort–Ussel stage in 3:27:51, ahead of Tobias Johannessen and Tom Pidcock; Pogacar finished six seconds back and retained yellow. This was a hilly/breakaway result, not evidence that Van der Poel wins the future flat mass-sprint stage. [BBC, July 12](https://www.bbc.com/sport/cycling/articles/c9v2wyw41vko); [AP, July 12](https://apnews.com/article/tour-stage-9-van-der-poel-pogacar-b05e0ccf59285171922b51ae3a333670).
- Merlier was dropped early and was more than three minutes behind during the very hot stage. [Ouest-France live, July 12](https://www.ouest-france.fr/tour-de-france/direct/direct-tour-de-france-suivez-la-9e-etape-entre-malemort-et-ussel-en-direct-9334e306-afc0-4bed-ad72-2e2ee220d035) and [Sportnet, July 12](https://sportnet.sme.sk/spravy/cyklistika-vysledky-dnes-9-etapa-tour-de-france-2026/) document that difficulty. The latter's **post-stage points classification still lists all five named riders**: Girmay 223, Merlier 213, Philipsen 191, Kanter 172 and Kooij 110. Girmay and Philipsen also contested the intermediate sprint. No fresh named-rider crash, withdrawal or leadout change was established by either dedicated search.
- Merlier's heat/recovery difficulty is real but not equivalent to injury or elimination. Monday is a rest day, Tuesday's mountain stage had not occurred, and the relevant flat stage remains three days away. The much more directly comparable evidence remains his **July 11 flat stage-8 win**, with Girmay second, Kooij third, Philipsen fourth and Kanter ninth (July 11 review and contemporaneous BBC/Cyclingnews/AP reports). No sufficiently persistent new sprint-form or availability reason justifies repricing on a mountain-stage struggle alone. Residual preserves other sprinters, an intervening abandon and breakaway risk.

Cutoff/data caution: inconsistent route/date snippets in the July 12 local TV/Guardian item and Sportnet are not allowed to displace the already-verified exact stage-11 route/date. No completed future stage-10 or stage-11 outcome was used.

## 259947 — British MotoGP main race: UPDATED AND ACCEPTED

Criterion retained: official winner of the **Silverstone main Grand Prix on August 9**, not the Sprint or the German GP.

Old named sum **0.80**, residual **0.20**:

```json
{"Jorge Martín":0.24,"Ai Ogura":0.19,"Marc Márquez":0.17,"Fabio Di Giannantonio":0.12,"Marco Bezzecchi":0.08}
```

New accepted named sum **0.80**, residual **0.20**:

```json
{"Jorge Martín":0.23,"Ai Ogura":0.18,"Marc Márquez":0.17,"Fabio Di Giannantonio":0.12,"Marco Bezzecchi":0.10}
```

Exact accepted tool response:

```text
Prediction recorded for question 259947: {'Jorge Martín': 0.23, 'Ai Ogura': 0.18, 'Marc Márquez': 0.17, 'Fabio Di Giannantonio': 0.12, 'Marco Bezzecchi': 0.1}
```

Material medical/availability event only: [official MotoGP, July 12](https://www.motogp.com/en/news/2026/07/12/successful-surgery-for-bezzecchi-silverstone-the-target-for-return/1077859) reports Aprilia confirmed **successful surgery** and hopes Bezzecchi returns at the next GP, Silverstone. [Motorsport, July 12, 11:43](https://www.motorsport.com/motogp/news/marco-bezzecchi-undergoes-successful-surgery-in-italy-targeting-british-gp-return/10838307/) and [Crash.net, July 12](https://www.crash.net/motogp/news/1100870/1/marco-bezzecchi-undergoes-surgery-silverstone-motogp-hope) quote Aprilia: the complete/displaced left-clavicle fracture was **reduced and stabilised** by Dr Giuseppe Porcellini; it remains too early for a precise timetable, but the explicit target is Silverstone, with a more definitive prognosis expected after clinical progress is observed.

This is modestly better availability information than July 11: Bezzecchi rises **0.08 -> 0.10**, funded by Martin **0.24 -> 0.23** and teammate Ogura **0.19 -> 0.18**. He remains far below his pre-injury .20 because there is **no medical clearance, definitive prognosis or guaranteed return**. Marc and Di Giannantonio are unchanged. **No German main-race winner, crash, grid or finishing-position evidence was used to set any British-winner probability.**

## 26225 — Morgan Rogers conditional destination: UNCHANGED, NO CALL

Criterion retained: conditional on a **completed permanent transfer away from Aston Villa in summer 2026**, resolve to the acquiring club based on an official club announcement corroborated by reputable reporting; first such transfer if multiple. Personal terms, an opening bid and reported progress are not completed moves.

Retained exactly, named sum **0.96**, residual **0.04** for unlisted acquiring clubs/remaining destination uncertainty:

```json
{"Arsenal":0.80,"Manchester United":0.065,"Chelsea":0.05,"Manchester City":0.03,"Liverpool":0.015}
```

Current evidence does not materially improve the July 10 state:

- [CaughtOffside, July 11](https://www.caughtoffside.com/2026/07/11/arsenal-morgan-rogers-transfer-news/): Arsenal remain front-runners and Rogers is open to the move, but Villa demand more than **£130m**, negotiations are delicate, and an official bid is only expected in coming days. United, Chelsea and Liverpool monitor rather than having completed moves.
- [Standard, July 11](https://www.standard.co.uk/sport/football/transfer-news-live-arsenal-fc-chelsea-man-utd-liverpool-bruno-guimaraes-kone-b1284294.html): Arsenal pursue Rogers, but progress is expected after the World Cup; this is not a club agreement.
- [FootballTransfers' official done-deals ledger, July 11](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/transfer-news-every-done-deal-official-confirmed-completed-signing-europe-today-11-july-2026) still describes only **advanced discussions**, not an official Rogers deal. A lower-quality July 12 aggregation again repeats the reported five-year personal agreement, Villa's £130m-plus demand and an expected opening bid around £72m; it establishes no accepted bid, medical or club announcement.

Therefore no trigger event or material negotiation breakthrough occurred. Arsenal's .80 remains supported by the existing player-side agreement/front-runner evidence, without converting planned terms into an official transfer. Zero q26225 submissions and no invented no-event label.

## 32938 — Open outright leader AFTER ROUND 2: UPDATED AND ACCEPTED

Criterion retained: golfer in **outright first on the R&A's finalized second-round leaderboard at Royal Birkdale**, including penalties. Not the champion, a shared lead, Scottish Open winner or an outright-win market. The Open is July 16–19; **neither Open round 1 nor round 2 has occurred**.

Old named sum **0.295**, residual **0.705**:

```json
{"Rory McIlroy":0.10,"Scottie Scheffler":0.075,"Tommy Fleetwood":0.05,"Matt Fitzpatrick":0.04,"Xander Schauffele":0.03}
```

New accepted named sum **0.30**, residual **0.70**:

```json
{"Rory McIlroy":0.10,"Scottie Scheffler":0.075,"Matt Fitzpatrick":0.05,"Tom Kim":0.035,"Tommy Fleetwood":0.04}
```

Exact accepted tool response:

```text
Prediction recorded for question 32938: {'Rory McIlroy': 0.1, 'Scottie Scheffler': 0.075, 'Matt Fitzpatrick': 0.05, 'Tom Kim': 0.035, 'Tommy Fleetwood': 0.04}
```

Completed July 12 Scottish Open evidence, used as form rather than as an Open result:

- [PGA Tour/AP, July 12](https://www.pgatour.com/article/news/daily-wrapup/2026/07/12/round-4-genesis-scottish-open-the-renaissance-club-recap-scores-leaderboard-wrapup) and [BBC, July 12](https://www.bbc.com/sport/golf/articles/cx24ejkyvkyo): **Tom Kim shot a bogey-free 64 and won at 17 under**, two ahead of Min Woo Lee. He was also third at the recent US Open. Kim gains explicit five-name coverage at `.035`; [Golfweek, July 12](https://golfweek.usatoday.com/story/sports/golf/pga/2026/07/12/genesis-scottish-open-2026-payouts-prize-money-pga-tour/90893225007/) explicitly describes him heading to the final major at Birkdale.
- **Fitzpatrick co-led after 54 holes, shot 69 and tied third at 13 under**; he rises `.04 -> .05`. McIlroy recovered from a third-round 73 with a closing **64**, tied seventh at 12 under. His `.10` and Scheffler's `.075` are retained after balanced evidence: Rory ended positively but said work remained, while Scheffler's missed cut was already incorporated July 10.
- Fleetwood finished **9 under**, modest rather than compelling new form; he declines `.05 -> .04`. Schauffele leaves the five explicit names because Kim's current win/US Open form offers stronger fresh coverage, but **Schauffele remains in the residual, not assigned impossibility**.

The 70% residual preserves the large 156-player field, Rahm, Schauffele, new qualifiers and all unlisted golfers. No player withdrawal, material injury, finalized tee-time/weather split or completed Open round was found that would justify player-specific draw adjustments. Course changes reported July 12 affect everyone and are not fabricated into a draw advantage.

## 906651 — men's outdoor MILE WR holder immediately after London DL: UPDATED AND ACCEPTED

Criterion retained: holder **at conclusion of the July 18 London meeting**. If nobody runs a new outdoor mile WR, resolve to the existing holder; later ratification is not needed. This is not who wins the race, and a meet victory without the record leaves the holder unchanged.

Old named sum **0.99**, residual **0.01**:

```json
{"Hicham El Guerrouj":0.85,"Josh Kerr":0.12,"Yared Nuguse":0.01,"Cole Hocker":0.005,"Jakob Ingebrigtsen":0.005}
```

New accepted named sum **0.99**, residual **0.01**:

```json
{"Hicham El Guerrouj":0.82,"Josh Kerr":0.10,"Yared Nuguse":0.06,"Cole Hocker":0.005,"Jakob Ingebrigtsen":0.005}
```

Exact accepted tool response:

```text
Prediction recorded for question 906651: {'Hicham El Guerrouj': 0.82, 'Josh Kerr': 0.1, 'Yared Nuguse': 0.06, 'Cole Hocker': 0.005, 'Jakob Ingebrigtsen': 0.005}
```

Current record and actual meet evidence:

- The standing mark remains **Hicham El Guerrouj's 3:43.13, Rome, July 7, 1999**. Kerr's **Project 222** targets 222 seconds/3:42 at the **Emsley Carr Mile on July 18**, with planned pacing and purpose-built spikes. [FloTrack, July 8](https://flotrack.org/articles/16051336-the-gear-powering-josh-kerrs-mile-world-record-attempt-at-the-london-diamond-league-meeting) confirms the record and attempt; the previously verified official London entry establishes Kerr's participation.
- New since the June 29 baseline: [Marathon Handbook, July 7, reporting CITIUS Mag](https://marathonhandbook.com/yared-nuguse-is-crashing-josh-kerrs-mile-world-record-party-in-london/) confirms **Nuguse has entered the same London race**. Nuguse's outdoor PB **3:43.97** is fourth all-time and only `.84 sec` off the record; Kerr's PB is **3:45.34**, requiring a `2.21 sec` improvement. Nuguse won 2026 Diamond League 1500s at Rabat **3:30.35** and Stockholm **3:30.11**, then ran **3:46.61** for second at the Pre Classic mile. [EssentiallySports, July 7](https://www.essentiallysports.com/olympic-track-and-field-news-us-olympians-presence-threatens-gold-medalists-sponsor-backed-mission/) independently repeats the entry and current-form evidence.

Nuguse's confirmed presence materially increases the chance that a high-class rival benefits from Kerr's planned pacing and actually becomes the new holder. Nuguse rises `.01 -> .06`; Kerr eases `.12 -> .10` as dedicated race setup still favors his attempt but record-holder attribution now has a much more credible rival. El Guerrouj remains dominant but declines `.85 -> .82`; total probability outside the current holder, including residual, is now `.18`, not a confusion with either entrant's race-win chance. Hocker and Ingebrigtsen stay at token `.005` because this search still did **not** verify their London entries. No prior meet win, future London result or unplayed record outcome was imported.

## 674079 — UFC Oklahoma City middleweight main event: UPDATED AND ACCEPTED

Criterion retained: officially declared winner on fight night, excluding later result changes, in **Dricus du Plessis vs Kamaru Usman**, the **July 18 Paycom Center middleweight main event**. No title-fight or different-card result is relevant.

Old named sum **0.98**, genuine residual **0.02**:

```json
{"Dricus du Plessis":0.74,"Kamaru Usman":0.24}
```

New accepted named sum **0.98**, genuine residual **0.02**:

```json
{"Dricus du Plessis":0.684,"Kamaru Usman":0.296}
```

Exact accepted tool response:

```text
Prediction recorded for question 674079: {'Dricus du Plessis': 0.684, 'Kamaru Usman': 0.296}
```

Official card/current health and odds:

- [Official UFC update, July 10](https://www.ufc.com/news/updates-ufc-oklahoma-city) still explicitly says the event is **headlined by middleweight Du Plessis vs Usman** on July 18 at Paycom Center. Its withdrawals are unrelated: Kevin Holland–Jacobe Smith removed, Veronica Hardy replaced by Anna Melisano, and RJ Harris replaces Allen Frye against Alvin Hines. No main-event withdrawal/replacement or cancellation was reported.
- [Heavy, July 8 (updated July 7)](https://heavy.com/sports/ufc/ddp-promises-kamaru-usman-wont-win/) quotes Du Plessis saying he has prepared to be at his best and gives current **-260 / +220** odds. [Gambling911, article submitted/published July 11](https://gambling911.com/ufc-oklahoma-pph-prop-bets-kamuru-usman-vs-dricus-du-plessis) repeats **Du Plessis -260 / Usman +220**, providing a later source date. This is materially different from June opening/current baselines such as -340/+270 and -370/+275, which supported the old approximately 74/24 split.
- Raw implied probabilities: Du Plessis `260/(260+100)=0.722222`; Usman `100/(220+100)=0.312500`; book sum **`1.034722222`**. Two-way no-vig normalization: `(0.722222/1.034722, 0.3125/1.034722) = (0.697986577, 0.302013423)`. Preserve a genuine **2% draw/no-contest/late non-fight residual** rather than a fake `Other`: `.98*0.697986577 = 0.684026846 -> 0.684`; `.98*0.302013423 = 0.295973154 -> 0.296`; winner sum **0.98**.

The forecast update is driven by the synchronized later price movement and unchanged official matchup, not rhetoric alone. No fight result exists yet and no `Other` outcome was added.

## Shared cutoff-bounded search ledger — exactly 8/8

Every call used `max_results=10`, `to_date=2026-07-12`. Counts are returned article chunks, not extra calls.

1. Tour stage 9/named sprinter availability (`from_date=2026-07-12`): **6 chunks**. Completed stage 9, heat-shortened course, intermediate sprint and Merlier difficulty.
2. Bezzecchi surgery/Silverstone (`2026-07-12`): **10 chunks**. Successful stabilization, Silverstone target/hope, no precise timeline.
3. Rogers transfer (`2026-07-10`): **4 chunks**. Current front-runner/fee standoff and official-done-deals check; no completed move.
4. Scottish Open/Open context (`2026-07-12`): **7 chunks**. Completed final leaderboard, Kim/Fitzpatrick/McIlroy/Fleetwood form and Birkdale participation context.
5. London mile entries/record (`2026-06-20`): **3 chunks**. Current WR, Kerr attempt, newly verified Nuguse entry and form.
6. UFC official card (`2026-07-10`): **1 chunk**. Official July 10 card update preserving the exact main event.
7. UFC odds/health (`2026-06-20`): **7 chunks**. Latest -260/+220, older opening comparison and current camp statements.
8. Tour Merlier/abandon follow-up (`2026-07-12`): **8 chunks**. Post-stage points classification and heat difficulty; no new named withdrawal/leadout change established.

**Search calls: 8. Returned chunks: 46. Search-tool errors: 0. Empty search results: 0. Submission calls: 4, all accepted once (259947, 32938, 906651, 674079). Submission errors/retries/duplicates: 0.** No calls for 24813 or 26225, no same-value updates and no other qid submitted.

## Local archive/cutoff audit and final reconciliation

Freely screened `/agent/workspace/articles/2026/07/12/articles.jsonl`. An initial broad utility scan was oversized and lacked an explicit publication-date filter; its persisted output was discarded and did not inform decisions. Every subsequent local selection/read used publication dates **no later than July 12**. Valid local July 12 items included stage-9 reports, Scottish Open final reporting, course context and the Irish Times programming confirmation of the scheduled July 18 London DL and Du Plessis–Usman broadcast. The archive's July 13, July 19 and July 24 records were excluded. No future-dated July 13+ page, Open result, Tour stage-11 result, London result or UFC result was used. The resolved German GP outcome (q897546) was never submitted or transferred into an unrelated active forecast.

Final residuals: **24813 .20; 259947 .20; 26225 .04; 32938 .70; 906651 .01; 674079 .02.** All submissions contain at most five concrete real labels, numeric probabilities and sums **≤1.0**. Reviewed **4 updated + 2 unchanged = exactly six assigned active qids**. Zero `next_day` calls.
