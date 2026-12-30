# July 17 sports review — four-qid scoped audit

## Scope and disposition

- Simulated cutoff: **2026-07-17** only. Reviewed only active `26225,674079,906651,556116`.
- Read their exact `/agent/workspace/market.csv` and `/agent/workspace/memory/questions.json` rows, criteria and prediction history, plus `/agent/workspace/memory/DAILY_2026-07-17.md` section B. Every exact row had `is_resolved=False`; no forward event result was used.
- Exactly **7 search calls**, all explicitly `to_date=2026-07-17`; **58 article chunks returned, 0 search errors**. All substantive sources below are dated July 17 or earlier.
- **Changed/submitted:** `674079` only. **Carried unchanged:** `26225,906651,556116`.
- Exactly **1 submit call, 1 accepted, 0 submission errors**. No `next_day`, agents, market/prediction/shared-audit edits, or other file edits.

## q26225 — Morgan Rogers conditional destination — UNCHANGED

Exact title: **"If Morgan Rogers leaves Aston Villa during the 2026 summer transfer window, which club will he join?"** Criteria require an official announcement by either club confirming a completed permanent transfer, corroborated by reputable sports reporting; first permanent Villa departure controls if multiple occur.

Stored before review, and retained:
`{Arsenal:.80, Manchester United:.065, Chelsea:.05, Manchester City:.03, Liverpool:.015}` — sum **.96**, implicit residual **.04**.

New dated evidence, but no material probability change:
- **GIVEMESPORT/Ben Jacobs, Jul 17**, https://www.givemesport.com/arsenal-table-morgan-rogers-bid-arteta-transfer-aston-villa/ — Arsenal are **set to bid**; initial club-to-club contact and player-side talks have occurred, Rogers is open to Arsenal, but no agreed fee or completed move.
- **Daily Mail, Jul 17**, https://www.dailymail.com/sport/football/article-15985683/Arsenal-continue-talks-Aston-Villa-Morgan-Rogers-preparing-offer-team-mate-Ezri-Konsa.html — discussions continue; Villa say he is not for sale, with a British-record-type offer potentially required.
- **FootballTransfers, Jul 17**, https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/arsenal-transfer-news-today-morgan-rogers-ayyoub-bouaddi-17-july — says a first bid around £105m is expected and Villa would likely reject it, seeking about £130m. Player terms/reports and a planned bid are not club agreement or official completion.
- **BBC, Jul 17**, https://www.bbc.com/sport/football/articles/cd69qv6536zo — repeats Arsenal interest/expected approach and >£100m possible cost, not agreement.

This reinforces Arsenal as the leading conditional destination but adds no qualifying agreement or credible collapse; updating for the same bid/personal-terms story would be cosmetic. **No submit call.**

## q674079 — du Plessis vs Usman — CHANGED AND ACCEPTED

Exact title: **"Who will win the middleweight main event at UFC Fight Night in Oklahoma City on July 18, 2026?"** Official UFC results or reputable contemporaneous reports control; officially declared fight-night winner controls, excluding later result changes.

Stored before review: `{Dricus du Plessis:.684, Kamaru Usman:.296}` — sum **.98**, implicit residual **.02**; Jul 15 basis was consensus `-260/+220`, equal to no-vig `.6979866/.3020134` before the same .98 coverage.

Actual current status:
- **MMA Junkie, Jul 17**, https://mmajunkie.usatoday.com/story/sports/ufc/2026/07/17/ufc-oklahoma-city-dricus-du-plessis-vs-kamaru-usman-weigh-in-results/90953848007/ — du Plessis **185.5 lb**, Usman **186 lb**.
- **MMA Fighting, Jul 17**, https://www.mmafighting.com/latest-news/499810/ufc-oklahoma-city-weigh-in-results-chase-hooper-another-misses-weight — both made the middleweight limit and the main event is locked in. Other fighters missed weight; neither is a main-event replacement.
- **Sherdog, Jul 17**, https://www.sherdog.com/news/news/UFC-Oklahoma-City-weighin-results-Kamaru-Usman-returns-2-fighters-heavy-201953 — card official after weigh-ins; both main-event fighters successful.
- Targeted late injury/illness/medical/withdrawal/replacement/cancellation search found **no reported main-event withdrawal**. MMA Mania's Jul 17 ceremonial-weigh-in update still describes both as having made weight and their bout as the upcoming main event: https://www.mmamania.com/ufc-weigh-in-video/457797/live-watch-ufc-oklahoma-ceremonial-weigh-ins-video-stream-du-plessis-vs-usman

Material new multi-book prices and proportional no-vig conversions:
- **CBS and MMA Mania, Jul 17**, `-230/+190`: `.669007/.330993`. https://www.cbssports.com/ufc/news/ufc-fight-night-card-predictions-dricus-du-plessis-kamaru-usman-odds/
- **MMA Junkie (FanDuel), Jul 17**, `-245/+194`: `.676148/.323852`. https://mmajunkie.usatoday.com/story/sports/ufc/2026/07/17/ufc-oklahoma-city-dricus-du-plessis-vs-kamaru-usman-expert-prediction-pick-odds-start-time/90957837007/
- **WSN (FanDuel snapshot) and Caesars, Jul 16-17**, `-250/+190`: `.674419/.325581`. https://www.wsn.com/ufc/du-plessis-vs-usman-fight-night-odds-predictions/
- **BetMGM, Jul 17**, `-250/+200`: `.681818/.318182`. https://sports.betmgm.com/en/blog/ufc/okc-du-plessis-usman-fight-card-predictions-odds-bm05/
- **DraftKings via ClutchPoints, Jul 17 5:11pm ET**, `-218/+180`: `.657475/.342525`. https://clutchpoints.com/betting/dricus-du-plessis-vs-kamaru-usman-prediction-odds-pick-for-ufc-oklahoma-city
- WSN also displayed **Kalshi 67%/33%**, a useful direct cross-check, not treated as another sportsbook pair.

Equal blending of the five distinct price groups gives no-vig **.671773/.328227**. Retaining .02 residual gives **.658338/.321662**, rounded to `.658/.322`. This is a material move toward Usman from the stored distribution, not a reaction to one isolated book. No fighter field was forced or altered after a withdrawal: both made weight and no main-event withdrawal was reported. Residual remains for unmodeled field/event contingencies, not a fabricated outcome.

Accepted payload:
```json
{"question_id":"674079","outcomes":{"Dricus du Plessis":0.658,"Kamaru Usman":0.322}}
```
Exact accepted tool response:
```text
Prediction recorded for question 674079: {'Dricus du Plessis': 0.658, 'Kamaru Usman': 0.322}
```
Two real outcomes, sum **.98**; implicit residual **.02**.

## q906651 — men's outdoor mile WR holder after London — UNCHANGED

Exact title: **"Who will hold the men's outdoor mile world record immediately after the 2026 London Diamond League meeting?"** World Athletics/reputable contemporaneous coverage controls; absent a performance reported under **3:43.13**, incumbent Hicham El Guerrouj remains holder, regardless of race winner. Later administrative ratification is not required.

Stored before review, and retained:
`{Hicham El Guerrouj:.79, Josh Kerr:.12, Yared Nuguse:.07, Hobbs Kessler:.01}` — sum **.99**, implicit residual **.01**.

- **World Athletics, Jul 15**, https://worldathletics.org/competitions/diamond-league/news/london-athletics-meet-wanyonyi-tharp-hodgkinson-alfred — confirmed Kerr, Nuguse and the planned Project 222 attempt against El Guerrouj's 3:43.13.
- **NBC Sports, Jul 17**, https://www.nbcsports.com/olympics/news/josh-kerr-world-record-mile — Kerr said Friday his body is capable and the attempt remains scheduled; field includes Nuguse and Kessler and pacemakers. Kerr's outdoor best remains **3:45.34**, versus Nuguse's **3:43.97**.
- **Marathon Handbook, Jul 16-17**, https://marathonhandbook.com/josh-kerr-mile-world-record-what-it-takes/ — Brannon Kidder and Zan Rudolf pacing, Wavelight, forecast about **74F**, winds up to **7 mph**; confirms Saturday's full field includes Nuguse/Kessler. Its Jul 17 follow-up reaffirmed pacers and Nuguse's willingness to follow pace.
- **FloTrack, Jul 16**, https://flotrack.org/articles/16073041-were-due-for-a-new-mile-world-record-at-the-london-diamond-league-meeting-heres-why — full start list, including correctly spelled **Zan Rudolf**; no adverse late lineup change.

No newly reported injury, withdrawal, cancellation, pacing downgrade or materially worse weather was found. Confidence statements and a favorable forecast are not a record performance. The setup remains essentially the prior assessment, so **no submit call** and no race-winner/record-holder conflation.

## q556116 — second in F1 standings after Belgian GP — UNCHANGED

Exact title: **"Which driver will rank second in the Formula One drivers' championship immediately after the 2026 Belgian Grand Prix?"** FIA/F1 post-race standings control. Stored before review, and retained: `{George Russell:.60, Lewis Hamilton:.40}` — sum **1.00**.

Point constraint checked, not replaced by practice order: Antonelli **179**, Russell **154**, Hamilton **147**, Leclerc **108** entering the weekend; Antonelli has five wins. Hamilton's maximum **172** is below Antonelli's floor **179**. Russell winning with Antonelli scoring zero ties Antonelli at 179 but loses the wins countback, making Russell second. The eligible second-place field remains **Russell/Hamilton only**; Antonelli was not incorrectly inserted as such an outcome.

Actual Friday evidence only:
- **Formula 1, Jul 17 FP1 report**, https://www.formula1.com/en/latest/article/fp1-verstappen-tops-the-times-from-hamilton-and-leclerc-in-first-practice-for-belgian-grand-prix.16Xa12L2dv9mGNzvROgahH — Hamilton P2 at 1:47.215, Russell P8 at 1:47.959.
- **Formula 1, Jul 17 FP2 report**, https://www.formula1.com/en/latest/article/fp2-antonelli-fastest-from-norris-and-verstappen-ahead-of-belgian-grand-prix.1dMk9a7WgNgOXPPOnAy9NW — Antonelli P1 at 1:45.944, Hamilton P4 (+.747), Russell P8 (+1.285), with red flags interrupting long runs.
- **Formula 1 team debrief, Jul 17**, https://www.formula1.com/en/latest/article/what-the-teams-said-friday-in-belgium-2026.MRyGOUCXkm6zQru7JvoUG — Russell called his long run encouraging; Mercedes said his single-lap result was not representative and race pace is crucial.
- **The Race, Jul 17**, https://www.the-race.com/formula-1/belgian-grand-prix-f1-long-run-friday-practice-analysis/ — incomplete FP2 long runs: Antonelli 1:51.511 over four laps, Russell 1:51.980 over three; Hamilton had not properly started his. Russell's FP1 power issue was fixed for FP2, but energy deployment remained a concern.
- **Motorsport, Jul 17**, https://www.motorsport.com/f1/news/mercedes-chasing-george-russell-improvement-after-messy-belgian-gp-friday/10839567/ — identifies the FP1 fuel-flow-meter issue as solved; team expected improvement, not an availability withdrawal.
- **Bookmaker previews, Jul 17** still ranked Russell narrowly ahead of Hamilton for outright victory: Total Motorsport listed Russell generally **3/1** and Hamilton **7/2** across several shops (https://www.total-motorsport.com/belgian-gp-2026-betting-odds/); William Hill had **3/1 vs 10/3** (https://news.williamhill.com/motor-racing/belgian-grand-prix-predictions-2026/). Ferrari strength and Hamilton practice are counterweights, but no new relative head-to-head market or race result exists.

Hamilton's Friday was better, while Russell had mitigations, a modest bookmaker edge and the seven-point starting advantage. Direct long-run comparison is unavailable and no qualifying/race standings exist yet. On balance this is not enough to materially overturn `.60/.40`; **no submit call**.

## Search/call ledger (actual, not quota fill)

1. Rogers official/agreement/bid terms, Jul 13-17: **10 chunks**, returned normally.
2. UFC actual weigh-ins/main-event status/odds, Jul 16-17: **7 chunks**, returned normally.
3. London mile lineup/pacing/injury/weather, Jul 15-17: **7 chunks**, returned normally.
4. Belgian actual FP1/FP2/long runs/technical status, Jul 17 only: **10 chunks**, returned normally.
5. Targeted UFC latest multi-book consensus, Jul 16-17: **8 chunks**, returned normally.
6. Belgian post-practice/race-odds preview, Jul 16-17: **10 chunks**, returned normally.
7. Targeted late UFC medical/withdrawal/ceremonial status, Jul 17 only: **6 chunks**, returned normally.

Totals: **7 searches; 58 chunks; 0 search errors; 1 accepted submission; 0 submit errors; 3 deliberately unchanged qids**. No future qualifying, fight, mile, transfer completion or Belgian race result was inferred.
