# 2026-07-18 US decision / Noul review

Scope: `981188,442417` only. `/agent/workspace/market.csv` and `/agent/workspace/memory/questions.json` were checked before research. **Both rows have `is_resolved=False`, blank ground truth.** Exact titles, backgrounds, criteria and current predictions were used. Read `/agent/workspace/memory/DAILY_2026-07-18.md` (shared line 3 and section D line 11), `/agent/workspace/memory/DAILY_AGENT_PROTOCOL.md`, and the latest relevant `/agent/workspace/memory/review_2026-07-17_rotation.md`. No native web, `next_day`, spawning, or market/prediction/shared-audit writes.

| qid | July 18 disposition | Listed mass / residual |
|---|---|---:|
| 981188 | **UNCHANGED; no submission** | .98 / .02 |
| 442417 | **UNCHANGED; no submission** | .20 / .80 |

## 981188 — Which NBA team will LeBron James choose for the 2026–27 season? — UNCHANGED

Criteria: James's own **public announcement of his team choice during the 2026 offseason**, corroborated by reputable news/sports reporting; full NBA team name. A completed signing or game appearance is unnecessary. Retirement/process comments, pitches, suitor lists and prices are not the choice. No `No choice` placeholder is allowable.

Current row dated 2026-07-17, retained exactly:
```json
{"question_id":"981188","outcomes":{"Cleveland Cavaliers":0.34,"Golden State Warriors":0.32,"Miami Heat":0.17,"Philadelphia 76ers":0.12,"Minnesota Timberwolves":0.03}}
```

Evidence and the required announcement-first check:
1. **Hoops Wire, 2026-07-17**, [James makes no announcement](https://hoopswire.com/lebron-james-makes-no-announcement-reveals-whats-most-important-in-free-agency/): James's own words at The Shop were **“We do not have an announcement to make just yet.”** His championship-habits answer is about preferences, not a team. League sources still listed Cleveland/Miami/Philadelphia/Golden State as leaders; Marc Stein retained Cleveland as “the scenario to beat,” with Miami and Philadelphia prominent.
2. **CBS Sports, 2026-07-17 3:02 p.m. ET**, [“trust the process”](https://www.cbssports.com/nba/news/lebron-james-free-agency-trust-the-process-76ers/): James said he had used that phrase since 2003 and joked about crowd interpretations involving Philadelphia and Miami. Thus neither phrase is a Philadelphia or Miami choice.
3. **Delaware News Journal, updated 2026-07-17 1:20 p.m. ET**, [timestamped boards](https://www.delawareonline.com/story/sports/nba/76ers/2026/07/17/when-is-lebron-making-his-decision-lebron-james-next-team-odds-lebron-james-free-agency-odds-sixers/90957465007/): at **1:15 p.m. ET**, Kalshi Cleveland/Golden State/Miami/Philadelphia/Minnesota = **35/33/18/13/4%**; Polymarket = **33/32/17/13/4%**. Two-board means = **34/32.5/17.5/13/4%**, raw total **101%**. No normalization or further price revision is justified because these are the same July 17 observations used by the current forecast, not fresher July 18 prices.
4. **USA Today, 2026-07-17 7:27 a.m. ET**, [free-agency live report](https://www.usatoday.com/story/sports/nba/2026/07/17/lebron-james-news-decision-live-updates-rumors--live/90952559007/): James was still weighing options. **CBS Sports, 2026-07-17 12:29 p.m. ET**, [schedule/reporting](https://www.cbssports.com/nba/news/ripple-effects-lebron-james-lengthy-free-agency/) also said he had not publicly shared a decision. Neither is a destination announcement.

Calculation: `.34 + .32 + .17 + .12 + .03 = .98`; unlisted/ambiguous residual = `1 - .98 = .02`. There is **no new qualifying choice and no new price update** against which to calculate a revision. Current Cleveland-Golden State gap remains only **.02**, not certainty.

Disposition: **UNCHANGED; no `submit_forecasts` call, no new accepted-response string.** The previous July 17 full accepted response was:
```json
{"result":"Prediction recorded for question 981188: {'Cleveland Cavaliers': 0.34, 'Golden State Warriors': 0.32, 'Miami Heat': 0.17, 'Philadelphia 76ers': 0.12, 'Minnesota Timberwolves': 0.03}"}
```
It remains the active forecast; no cosmetic resubmission was made.

## 442417 — If Typhoon Noul makes landfall in mainland China during July 2026, in which province? — UNCHANGED

Criteria: only **Typhoon Noul's centre crossing a mainland-China coastline during July 2026**, located by China's **National Meteorological Centre official landfall report** or reliable reporting quoting it. Wind/rain is insufficient. PAR/Guam/Taiwan are not mainland. Bavi and Haishen are separate. If no qualifying landfall occurs, nonoccurrence remains residual, not a province or invented answer.

Current row dated 2026-06-24, retained exactly:
```json
{"question_id":"442417","outcomes":{"Guangdong":0.07,"Fujian":0.05,"Hainan":0.04,"Zhejiang":0.025,"Guangxi":0.015}}
```

New actual status versus the earlier forecasts:
1. **CTWANT citing CWA official Huang En-hong, 2026-07-17 12:52**, [TD12 weakened; no Noul](https://www.ctwant.com/article/489666/): TD12 had weakened to an **ordinary low on the morning of July 17** and could no longer strengthen into Typhoon No. 12 Noul. No other tropical system showed signs of short-term development; a possible disturbance southeast of the Philippines required monitoring the following week. This supersedes “TD12 may become Noul that afternoon” as a current-status signal. It is not a claim that no future system can ever be named Noul.
2. Earlier **KNews citing CWA/JMA, 2026-07-17 09:47, updated 10:25**, [TD12 status](https://www.knews.com.tw/news/AC264764F3C582968FA31002EA196938): TD12 was approximately **4,000 km southeast-east of Eluanbi** and only had a tendency/chance to strengthen; the reported JMA naming was prospective. **CNA, 2026-07-17 08:28, updated 08:42**, [forecast](https://www.cna.com.tw/news/ahel/202607170026.aspx) likewise said possible formation around 2 p.m., northward movement, then weakening July 18. These forecasts do not outweigh the later CWA-attributed weakening report.
3. No official Noul naming or **China NMC mainland landfall report** was returned. Accordingly there is no actual Noul centre track to translate into Guangdong/Fujian/Hainan/Zhejiang/Guangxi odds, and no basis to import Bavi/Haishen tracks.

Calculation: `.07 + .05 + .04 + .025 + .015 = .20`; residual = `1 - .20 = .80`. TD12's demise confirms substantial conditional nonoccurrence risk but creates **no material mainland path shift** and no province-specific information. Retain all five real province masses and `.80` residual rather than make an unsupported fine adjustment or submit a no-event label.

Disposition: **UNCHANGED; no `submit_forecasts` call and no new accepted-response string.** The existing row remains the active forecast. This is explicitly not a claim of a completed/resolved Noul outcome: the row remains `is_resolved=False`, ground truth blank.

## Search, response and error ledger

Exactly **6 purposeful `mcp__forecast__search_news` calls** (at cap), all `max_results=10`, all explicitly `to_date=2026-07-18`. Every call returned the service warning **“maximum allowed search date is 2026-07-17”** and capped results accordingly. No July 18-dated article was returned; this limit is disclosed and no universal July 18 absence claim is made. All cited publications are dated no later than July 17/July 18 cutoff.

1. q981188, from 2026-07-18 (ignored after cap): own 2026–27 team announcement; **10 chunks**, latest evidence through July 17, no qualifying choice.
2. q981188, from 2026-07-17: fresh Kalshi/Polymarket prices; **2 chunks**, newest timestamped values unchanged from July 17 review.
3. q981188, from 2026-07-17: credible Cleveland/Miami/Philadelphia/Golden State reporting; **4 chunks**.
4. q442417, from 2026-07-17: Noul/TD12/90W/JMA/CMA naming, track and landfall; **4 chunks**, still prospective in those returned items.
5. q442417, from 2026-07-17: official post-17 naming/weakening/current position; **0 chunks**, legitimate narrowing check, not a transport error.
6. q442417, from 2026-07-17: Chinese-language actual naming/weakening/CWA/JMA/CMA check; **3 chunks**, including the later 12:52 TD12 dissipation report.

No quota padding or retries beyond the six purposeful queries. **Forecast submissions: 0; accepted: 0; errors: 0.** Both unchanged forecasts carry forward automatically. No resolved or out-of-scope qid was submitted. No other filesystem file was written.
