# July 22 cricket review — q131869 and q988210

Official simulated date/evidence cutoff: **2026-07-22**. Scope was only these two qids. Read `DAILY_2026-07-22.md`, `DAILY_AGENT_PROTOCOL.md` and `TRANSITION_PROTOCOL.md` lines 1–8, `transition_2026-07-22.md`, both complete multiline `market.csv` records, and `review_2026-07-21_cricket.md`. Both rows remain `is_resolved=False` with blank ground truth: q131869 has resolution date July 23 and current prediction dated July 13; q988210 has resolution date July 29 and current prediction dated July 21. Runtime November 18 was not evidence.

Controls: no `next_day`, spawning, native web, market/prediction/shared-state edits, or other qids. All six news calls used `to_date=2026-07-22`, `max_results=10`, and explicit `from_date=2026-07-22`. Every evidentiary publication used below is dated July 22. No future or undated local page was used. One material update was accepted once; one valid baseline was carried. Only this report was written.

## q131869 — India's first individual T20I half-century in Zimbabwe: CARRIED

Contract: the first Indian batter to reach **50 in one innings** in the July 23/25/26 men's T20I series against Zimbabwe, from official scorecards/contemporaneous match reports. A probable XI, another format/opponent, or aggregate runs do not qualify. Full batter names are required.

Old = new carried: `{"Abhishek Sharma":0.38,"Ishan Kishan":0.15,"Shreyas Iyer":0.13,"Vaibhav Sooryavanshi":0.12,"Tilak Varma":0.08}`. Named sum **.86**; genuine unlisted-batter/nonoccurrence residual **.14**. **Zero submissions.**

- **Sportstar/PTI, July 22, updated 12:22 IST, Harare**: the series starts Thursday, and Vaibhav Sooryavanshi is reported **set to open all three matches alongside Abhishek Sharma**. Ishan Kishan has held the No. 3 role and Tilak Varma has looked uncomfortable at No. 5. This is a preview/role report, not an official scorecard or playing XI. https://sportstar.thehindu.com/cricket/india-vs-zimbabwe-series-preview-shreyas-iyer-captain-sooryavanshi-new-pace-attack/article71252403.ece
- **ICC, July 22**: Shreyas Iyer's eve-of-match press conference confirms preparation for the series beginning **July 23**, but supplies no official XI, new batter withdrawal, or innings. Its mention of Iyer's historical injuries is retrospective, not a fresh withdrawal. https://www.icc-cricket.com/news/iyer-raring-to-go-after-ireland-england-reality-check
- **Wisden, July 22**: expressly labels its lineup a **predicted XI**; it was not treated as selection evidence. https://www.wisden.com/cricket-news/mayank-yadav-to-return-after-almost-2-years-india-predicted-xi-for-first-t20i-vs-zimbabwe

Disposition: fresh reporting confirms the likely top order, but the central Abhishek/Vaibhav opening expectation was already in yesterday's reviewed baseline. There is no qualifying innings, official XI, or new batter injury/withdrawal sufficient for a noncosmetic change; carry the existing forecast unchanged.

## q988210 — first permanent England men's Test head coach successor: UPDATED

Contract: the first formal **permanent** successor to Brendon McCullum through an ECB appointment announcement or reliable contemporaneous reporting of it. Interim and white-ball-only appointments do not count; announcement, not start date, triggers resolution.

Old (July 21 accepted): `{"Justin Langer":0.42,"Jonathan Trott":0.15,"Stephen Fleming":0.12,"Kumar Sangakkara":0.05,"Richard Dawson":0.04}`. Named sum **.78**, residual **.22**.

New accepted: `{"Jonathan Trott":0.38,"Richard Dawson":0.34,"Stephen Fleming":0.08,"Tom Moody":0.035,"Justin Langer":0.025}`. Named sum **.86**, genuine omitted-candidate/no-timely-appointment residual **.14**.

- **CricketAddictor, July 22, 11:01 AM**, citing The Telegraph: Justin Langer has been omitted from the initial interview shortlist; **Richard Dawson and Jonathan Trott** are the leading candidates. Trott has held ECB talks and is on a short-term Ireland assignment; Glamorgan is willing to release Dawson. Marcus Trescothick is only the possible **interim**, so he is not a qualifying named outcome. Fleming and Tom Moody remain overseas possibilities. This is a shortlist report, **not an appointment**. https://cricketaddictor.com/cricket-news/justin-langer-out-of-england-test-coach-race-richard-dawson-jonathan-trott-lead-report-461691/
- **Fox Sports, July 22, 2:37 PM**, also citing The Telegraph: independently published but not an independent underlying source; it confirms that Langer is not among those currently interviewed, Trott/Dawson lead, Fleming has not yet been approached, and interviews have begun. The ECB hopes to appoint before the Pakistan Test on August 19. https://www.foxsports.com.au/cricket/cricket-2026-england-coaching-updates-justin-langer-out-of-race-tom-moody-still-in-mix-leading-contenders/news-story/2e473991ca4c153dd99129e2375e7e3b
- **CREX, July 22, updated 10:13 AM**: describes Trott as the front-runner, Dawson as also strongly contending, and Langer as outside present consideration. https://crex.com/cricket-news/justin-langer-suddenly-slips-out-of-england-head-coach-role-shocking-name-leapfrogs-6a604a1010112ce4ec765d74

Disposition: today's Telegraph-derived shortlist reporting directly contradicts yesterday's Langer-pole report and materially reallocates probability to Trott and Dawson. Trott is slightly above Dawson because the fresh coverage specifically calls him front-runner and reports ECB discussions; both retain substantial probability because the reports do not establish a completed choice. Langer is cut to .025 rather than zero because exclusion from an initial shortlist is not an official permanent bar. Fleming is reduced because he has not yet been approached; Moody is added at low probability as a newly named overseas option, while Sangakkara moves into residual. Because these reports share an underlying source and no ECB appointment was found, candidates are not made near-certain.

Exact accepted tool response: `Prediction recorded for question 988210: {'Jonathan Trott': 0.38, 'Richard Dawson': 0.34, 'Stephen Fleming': 0.08, 'Tom Moody': 0.035, 'Justin Langer': 0.025}`. **One submission; accepted; zero submission errors, retries, or duplicate calls.**

## Actual search/error/cap ledger — 6 successful calls, assigned cap 7

| # | qid | Explicit range | Query focus | Chunks | Outcome | Tool remaining |
|---|---|---|---|---:|---|---:|
| 1 | 131869 | 2026-07-22 / 2026-07-22 | India actual XI/team/travel/injury news | 4 | success | 1,169 |
| 2 | 988210 | 2026-07-22 / 2026-07-22 | ECB appointment and latest candidates | 3 | success | 1,167 |
| 3 | 988210 | 2026-07-22 / 2026-07-22 | Telegraph shortlist/Langer omission | 4 | success | 1,157 |
| 4 | 131869 | 2026-07-22 / 2026-07-22 | Iyer press conference/actual XI/injury | 7 | success | 1,155 |
| 5 | 988210 | 2026-07-22 / 2026-07-22 | Shortlist/interview/candidate corroboration | 2 | success | 1,135 |
| 6 | 988210 | 2026-07-22 / 2026-07-22 | Specific official permanent appointment check | 3 | success | 1,134 |

Totals: **23 returned chunks; 0 empty searches; 0 search errors; 0 submission errors; 0 retries.** Cluster cap **7**, filled **6**, unused **1**. Last actual tool counter **1,134 of 3,000 searches remaining**; non-unit counter drops reflect concurrent reviewers and are not claimed as this review's calls.

Final tally: **2 active qids reviewed / 1 material accepted update (q988210) / 1 explicit carry (q131869) / 6 searches / 0 errors.**
