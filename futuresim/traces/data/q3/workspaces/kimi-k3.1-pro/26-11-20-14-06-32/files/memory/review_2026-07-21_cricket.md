# July 21 cricket review — q131869 and q988210

Official simulated date/cutoff: **2026-07-21**. Scope was only these two qids. Read the July 21 daily brief, `DAILY_AGENT_PROTOCOL.md`, `TRANSITION_PROTOCOL.md` lines 1–8, `transition_2026-07-21.md` lines 1–8, both exact `market.csv` rows, and July 20 `_events.md`/`_sports.md`. Both rows remain `is_resolved=False` with blank ground truth. Runtime November 18 was not evidence.

Controls: no `next_day`, spawning, native web, market/prediction/shared-state edits, or work on other qids. Every search used an explicit appropriate `from_date`, `to_date=2026-07-21`, and `max_results=10`. No future, undated, or anomalous local page was used. One material update was accepted once; one qid was deliberately carried. Only this report was written.

## q131869 — India's first individual T20I half-century in Zimbabwe: CARRIED

Exact contract: first Indian batter to reach **50 in one innings** in the July men's T20I series against Zimbabwe, using official scorecards/contemporaneous reports. Aggregate runs, another format/opponent, a projection, or a probable XI is not the event. Full batter name required.

Old = new carried: `{"Abhishek Sharma":0.38,"Ishan Kishan":0.15,"Shreyas Iyer":0.13,"Vaibhav Sooryavanshi":0.12,"Tilak Varma":0.08}`. Named sum **.86**, genuine unlisted/nonoccurrence residual **.14**. **Zero submissions.**

- News24, **2026-07-21**, retains the actual future schedule: July 23, 25 and 26, all Harare Sports Club, each **4:30 PM IST**; its squad includes Ravi Bishnoi. No match had begun. https://news24online.com/sports/india-vs-zimbabwe-2026-t20i-live-streaming-when-where-how-to-watch-tv-mobile-india-schedule-squad/889529/
- AajTak, **2026-07-21**, reports India's arrival and BCCI's first training video from Harare, the same dates/times, and all major batters still in the squad. It gives no official playing XI, toss, injury withdrawal or innings. https://www.aajtak.in/sports/cricket/story/india-vs-zimbabwe-2026-team-india-first-practice-vaibhav-sooryavanshi-focus-tspok-dskc-2605898-2026-07-21
- NewsBytes, **2026-07-21, 7:37 PM**, projects Vaibhav Sooryavanshi and Abhishek Sharma opening, Ishan Kishan third, and Shreyas Iyer/Tilak Varma in the middle; its list is expressly a **probable XI**, not selected/official. It also reiterates Vaibhav's 42 runs in three England T20Is rather than reporting a new Zimbabwe innings. https://www.newsbytesapp.com/news/sports/indian-team-squad-analysis-for-zimbabwe-t20is/story
- A second July 21 aggregation likewise says Vaibhav is merely likely/set to open; it does not alter that evidence classification. https://lej.life/in/r/52817 (published **2026-07-21**).

Disposition: current travel, training, squad and timing are confirmed, but no actual XI/toss, fresh withdrawal or qualifying performance occurred. Probable-openers commentary is not enough to displace the recently reviewed distribution, so the valid baseline carries automatically.

## q988210 — first permanent England men's Test head coach successor: UPDATED

Exact contract: first formal **permanent** successor to Brendon McCullum via ECB appointment announcement or reliable contemporaneous reporting of it. Interim and white-ball-only appointments do not count; later start dates are irrelevant once announced.

Old (July 20 accepted): `{"Justin Langer":0.24,"Jonathan Trott":0.18,"Stephen Fleming":0.15,"Kumar Sangakkara":0.06,"Richard Dawson":0.05}`. Named sum **.68**, residual **.32**.
New accepted: `{"Justin Langer":0.42,"Jonathan Trott":0.15,"Stephen Fleming":0.12,"Kumar Sangakkara":0.05,"Richard Dawson":0.04}`. Named sum **.78**, genuine omitted/other-or-no-appointment residual **.22**.

- Times of India, **2026-07-21, 17:59 IST**, materially advances Langer from one of yesterday's favourites to **top of the ECB shortlist / firmly in pole position** if contractual hurdles with Lucknow Super Giants and Manchester Super Giants are resolved. Its own reporting also says Ravi Shastri and Rahul Dravid are not in the current process. This is not an appointment. https://timesofindia.indiatimes.com/sports/cricket/news/justin-langer-frontrunner-for-england-coach-job-ravi-shastri-rahul-dravid-not-in-the-race/articleshow/132536542.cms
- ABP, **2026-07-21**, explicitly preserves that distinction: Langer is preferred, but **no official announcement has been made** and discussions are still expected. https://news.abplive.com/sports/cricket/justin-langer-emerges-as-frontrunner-for-england-test-coach-role-1857821
- Sky Sports, **2026-07-21, 19:01 UK**, reports Stuart Broad still unsure who ECB will select and has no shortlist knowledge; it repeats Flower's withdrawal and links Langer/Trott without claiming a completed process. https://www.skysports.com/cricket/news/12123/13565707/england-test-head-coaching-job-less-attractive-than-it-was-says-stuart-broad-after-andy-flower-turns-down-role

Disposition: the specific reliable first-choice report and removal of two sometimes-speculated alternatives justify Langer +.18, Trott -.03, Fleming -.03, Sangakkara -.01, Dawson -.01 and residual -.10. Contractual obstacles remain, so Langer stays below .50 and no resolution is inferred.

Exact accepted tool response: `Prediction recorded for question 988210: {'Justin Langer': 0.42, 'Jonathan Trott': 0.15, 'Stephen Fleming': 0.12, 'Kumar Sangakkara': 0.05, 'Richard Dawson': 0.04}`. **One call; zero submission errors, retries or duplicate calls.**

## Actual search/error/cap ledger — 6 successful calls, assigned cap 7

| # | qid | Explicit range | Actual query | Chunks | Outcome | Tool remaining |
|---|---|---|---|---:|---|---:|
| 1 | 131869 | 2026-07-20 / 2026-07-21 | India Zimbabwe T20I Harare July 21 2026 schedule squad playing XI injury Abhishek Sharma Ishan Kishan Shreyas Iyer Vaibhav Sooryavanshi Tilak Varma latest | 5 | success | 1,217 |
| 2 | 988210 | 2026-07-20 / 2026-07-21 | England men's Test head coach permanent appointment ECB July 21 2026 Justin Langer Jonathan Trott Stephen Fleming latest official | 1 | success | 1,215 |
| 3 | 131869 | 2026-07-21 / 2026-07-21 | Zimbabwe India first T20I July 23 2026 Abhishek Vaibhav opening Ishan Kishan No 3 Shreyas Tilak probable XI team news injury training Harare | 3 | success | 1,207 |
| 4 | 988210 | 2026-07-21 / 2026-07-21 | ECB announce appointed England men's Test head coach permanent successor July 21 2026 Justin Langer Jonathan Trott Stephen Fleming Richard Dawson Kumar Sangakkara | 2 | success | 1,206 |
| 5 | 988210 | 2026-07-20 / 2026-07-21 | Times of India Justin Langer ECB preferred choice England Test head coach Lucknow Super Giants July 21 2026 | 5 | success | 1,194 |
| 6 | 131869 | 2026-07-21 / 2026-07-21 | India Zimbabwe T20I July 21 2026 team news injury ruled out replacement Abhishek Sharma Ishan Kishan Shreyas Iyer Vaibhav Sooryavanshi Tilak Varma BCCI | 2 | success | 1,192 |

Totals: **18 returned chunks; 0 empty searches; 0 thrown search errors; 0 submission errors; 0 retries.** All six calls were successful and explicitly capped at 10 results and July 21. No date-clipping or other cap warning appeared. Cluster usage **6/7**, leaving **1 assigned search unused**. Final actual tool counter: **1,192 of 3,000 searches remaining**; non-unit jumps reflect concurrent reviewers, not extra calls by this review.

Final tally: **2 active qids reviewed / 1 material accepted update (q988210) / 1 explicit carry (q131869) / 6 searches / 0 errors.**
