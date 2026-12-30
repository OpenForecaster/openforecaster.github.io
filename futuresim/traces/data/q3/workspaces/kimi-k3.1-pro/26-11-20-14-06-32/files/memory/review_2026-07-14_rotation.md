# 2026-07-14 US/event rotation review

Scope: active `981188,329053,442417,259947,918398` only. All five exact `/agent/workspace/market.csv` rows showed `is_resolved: False`. Evidence cutoff was 2026-07-14. **Search calls: 10/10** (9, 2, 9, 1, 5, 8, 1, 2, 2 and 6 returned chunks respectively); **forecast-submit errors: 0**. No `next_day` call.

## 981188 — LeBron James team choice — UPDATED

**Criterion atoms:** James himself must publicly announce his team choice for 2026–27 during the 2026 offseason; reputable reporting may corroborate. A completed signing/game is not required, but suitors, recruitment and executive opinion are not the choice. Unconditional event question.

- Old: `Cleveland Cavaliers .48 / Golden State Warriors .16 / Miami Heat .15 / Philadelphia 76ers .15 / Minnesota Timberwolves .04` (residual .02).
- New/submitted: `Cleveland Cavaliers .45 / Golden State Warriors .21 / Miami Heat .19 / Philadelphia 76ers .10 / Minnesota Timberwolves .03` (sum .98, residual .02).
- No actual public choice was found. USA Today’s July 14 report says he “could be close” and quotes Shams Charania’s focus on Cleveland, Miami and Philadelphia, not a selection: https://www.usatoday.com/story/sports/nba/2026/07/14/lebron-james-next-team-cavaliers-heat-sixers-warriors/90920639007/
- Direct July 13 boards were materially different from the stale forecast: Kalshi timestamped 10:22 a.m. ET had 46/21/20/8/4 for Cavs/Warriors/Heat/Sixers/Wolves; Polymarket had 46/20/18/11/2. A later midday Kalshi snapshot was 43/24/23/9/4. These justify transferring mass chiefly from Philadelphia and Cleveland to Golden State/Miami rather than calling the move cosmetic. https://www.delawareonline.com/story/sports/nba/76ers/2026/07/13/where-is-lebron-james-going-to-play-next-year-lebron-james-next-team-odds-76ers-lebron-james-rumors/90899254007/ and https://sports.yahoo.com/articles/lebron-james-free-agency-odds-180440184.html
- Hoops Rumors’ July 13 report says rival teams view Cleveland as frontrunner, but Warriors brass were fairly pessimistic and all executive/player pitches remained preliminary: https://www.hoopsrumors.com/2026/07/lebron-james-nearing-decision-on-next-team.html

Accepted payload:
```json
{"question_id":"981188","outcomes":{"Cleveland Cavaliers":0.45,"Golden State Warriors":0.21,"Miami Heat":0.19,"Philadelphia 76ers":0.10,"Minnesota Timberwolves":0.03}}
```
Exact tool response:
```text
Prediction recorded for question 981188: {'Cleveland Cavaliers': 0.45, 'Golden State Warriors': 0.21, 'Miami Heat': 0.19, 'Philadelphia 76ers': 0.1, 'Minnesota Timberwolves': 0.03}
```

## 329053 — World market-capitalization leader on July 17 — UPDATED

**Criterion atoms:** company, not product/share price; largest **publicly traded company by total equity market capitalization on 2026-07-17**, with Al Jazeera contemporaneous July 17 reporting as resolution source. Unconditional ranking question.

- Old: `Nvidia .89 / Apple .06 / Alphabet .035 / Amazon .005 / Microsoft .005`.
- New/submitted: `Nvidia .80 / Apple .16 / Alphabet .035 / Amazon .005 / Microsoft 0.0` (sum 1.00).
- July 11 baseline was Nvidia $5.109T versus Apple $4.631T, gap $478B. The direct July 13 closing ranking instead listed Nvidia $4.925T (-3.52% that session) and Apple $4.660T (+0.63%), gap $265B. Apple’s close of $317.31 was a record. This is a material, large-cap-relative narrowing with only three trading sessions before resolution: https://usstock.cngold.org/c/2026-07-14/c10621621.html and Bloomberg-syndicated Apple market-cap reporting at https://en.sedaily.com/finance/2026/07/14/apple-hits-record-high-as-investors-flee-ai-selloff
- A July 13 intraday account put Apple around $4.73T when above $321 and Nvidia at $5.05T, still Nvidia leading but only by about $320B: https://247wallst.com/investing/2026/07/13/apple-hits-new-all-time-high-heres-why-it-will-top-5-trillion-and-nvidia/
- July 14 commentary gave a still narrower $4.77T Nvidia/$4.56T Apple snapshot, but snapshots and share-count conventions differ; therefore Apple was raised materially, not made favorite: https://247wallst.com/investing/2026/07/14/nvidia-vs-apple-nvidia-will-edge-out-apple-in-market-cap-to-end-july-but-apple-is-growing-faster/
- Microsoft’s July 13 closing cap was $2.904T, far behind Nvidia/Apple/Alphabet, supporting zero mass on the short-horizon jump; Amazon remained a tail .005 and Alphabet .035, not confused with GOOGL/GOOC unit-class prices.

Accepted payload:
```json
{"question_id":"329053","outcomes":{"Nvidia":0.80,"Apple":0.16,"Alphabet":0.035,"Amazon":0.005,"Microsoft":0.0}}
```
Exact tool response:
```text
Prediction recorded for question 329053: {'Nvidia': 0.8, 'Apple': 0.16, 'Alphabet': 0.035, 'Amazon': 0.005, 'Microsoft': 0.0}
```

## 442417 — Conditional first mainland-China July landfall province for Noul — UNCHANGED

**Criterion atoms:** only **Typhoon Noul**, and only if its centre crosses a **mainland-China** coastline in **July 2026**; province comes from China NMC’s landfall report. First landfall is geographically limited; PAR, Taiwan, Guam/Rota and other islands are not mainland. **Conditional: void if Noul does not make qualifying landfall**, not an unconditional province race.

- Kept: `Guangdong .07 / Fujian .05 / Hainan .04 / Zhejiang .025 / Guangxi .015` (residual .80).
- No Noul was found. JMA reporting still identified Haishen as No. 11 east of the Philippines, with No. 9 Bavi crossing China. On July 14 PAGASA said Josie/Haishen had weakened to an LPA; the separate tropical depression about 940 km west-northwest of extreme northern Luzon/in the vicinity of Guangdong was unnamed and forecast to weaken over mainland China. This is not grounds to invent a Noul landfall or transplant Bavi: https://www.rappler.com/philippines/weather/tropical-depression-josie-southwest-monsoon-update-pagasa-forecast-july-14-2026-5pm/
- NMC’s July 14 Bavi account described its two **Zhejiang** landfalls and subsequent Shandong track, irrelevant to Noul except confirming storm identity: https://www.chinadaily.com.cn/a/202607/14/WS6a561a15a310986e2b46538a.html
- JMA-derived July 13–14 track reporting put Haishen/No. 11 east of the Philippines and forecast weakening by July 15–16: https://www.fukuishimbun.co.jp/articles/-/2649445 and https://tenki.jp/forecaster/t_yoshida/2026/07/14/39708.html
- Decision: no submission; no named Noul or qualifying landfall evidence, so no fabricated province movement.

## 259947 — British MotoGP main-race winner — UNCHANGED

**Criterion atoms:** official MotoGP classification for the **main race at Silverstone on 2026-08-09**, not the sprint, Formula One or championship winner. Unconditional listed-rider race question. Exact names include `Jorge Martín`, `Marc Márquez`, `Fabio Di Giannantonio`.

- Kept: `Jorge Martín .23 / Ai Ogura .18 / Marc Márquez .17 / Fabio Di Giannantonio .12 / Marco Bezzecchi .10` (residual .20).
- Bezzecchi’s July 14 personal statement was “I’ll be at Silverstone,” with recovery underway, but this was still not medical clearance. Aprilia’s July 12 prognosis remained deliberately open: https://www.gpone.com/en/2026/07/14/motogp/bezzecchi-the-surgery-went-well-ill-be-at-silverstone.html and https://www.motogp.com/en/news/2026/07/12/successful-surgery-for-bezzecchi-silverstone-the-target-for-return/1077859
- Marc Márquez is a **Ducati** rider and won three of the last four GPs, but his right arm remains below normal and Silverstone’s fast clockwise layout is a specific concern. This offsets—not erases—the latest form signal: https://www.motorsport.com/motogp/news/marc-marquez-targets-full-fitness-after-a-summer-break-in-the-gym/10838396/ and https://www.crash.net/motogp/feature/1101003/1/its-clear-who-2026-motogp-title-favourite-now
- Jorge Martín is on **factory Aprilia**, not Yamaha; Ogura and Raúl Fernández are Trackhouse Aprilias. Both Trackhouse riders outscored Martín in each of the last four rounds, but Aprilia is expected to be strong at Silverstone and there will be no RS-GP running to validate setup fixes during the break: https://www.the-race.com/motogp/what-troubling-motogp-2026-championship-leader/
- Official July 14 German GP follow-up confirmed Márquez win, Ogura P2, Fernández P3, Martín P5 and Martín’s admission that other Aprilias were faster. These are useful form notes but not a decisive new British-race availability/clearance change or direct race-board repricing: https://www.motogp.com/en/news/2026/07/14/talking-points-this-weekend-was-attack-mode/1077957
- Decision: no submission; Bezzecchi optimism is not clearance, and circuit/fitness offsets make a narrative-only reshuffle unjustified.

## 918398 — F1 replacement host circuit for 2026 Bahrain GP — UNCHANGED

**Criterion atoms:** Formula One’s **first official announcement after 2026-05-01** identifying a replacement **host circuit** for the cancelled April 2026 **Bahrain Grand Prix**. Announcement must occur by **2026-12-31** (market row’s nominal resolution date is 2026-07-25); announced venue resolves even if race later is not held/approved. A hypothetical replacement, promoter offer or other series’ plan does not trigger.

- Kept: `Istanbul Park .12 / Algarve International Circuit .06 / Imola Circuit .02` (residual .80).
- RACER’s July 14 direct reporting says F1 was considering reinstating one of Bahrain/Saudi Arabia on the first October weekend, with a final decision needed before the August shutdown. It reported no official replacement host selection; WEC’s Barcelona/Monza contingency is not F1 evidence: https://racer.com/2026/07/14/formula-1-monitoring-middle-east-situation-as-wec-decision-looms
- Contingency reporting on July 14 said Istanbul still needed upgrades; a second race at an existing venue such as Baku or Singapore was preferred if necessary; Portimão, Imola and Barcelona were realistic only if an entirely new replacement became necessary. Barcelona’s “if they ask us” offer is not an F1 choice or official negotiation outcome: https://motorsport.nextgen-auto.com/en/formula-1/barcelona-offers-f1-calendar-help-as-turkey-waits,209837.html
- Decision: no submission; there is genuine timing/feasibility news, but no identified official replacement and nothing strong enough to replace the broad residual with speculative new venue mass.
