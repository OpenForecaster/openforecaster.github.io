# Shared research budget and review cadence

## Actual accounting
- 3,000 news searches shared across all agents over the entire run; the baseline agent-log count included failed calls.
- 914 calls logged before June 28 reviews.
- June 28: 60 (12 + 16 + 16 + 16).
- July 7: **35** (World Cup 9; Wimbledon/cricket 9; officials 7; near-window rotation 7; parent-authorized q985440 correction 3). Cumulative **1,334**, remaining **1,666**. Fourteen material group updates plus the q985440 correction accepted with no tool submission errors. Correction was necessary: no official semifinal order never justifies retaining eliminated Struff/FAA. New vector uses live candidates only, allowing legitimate 50/50 order uncertainty rather than incorrectly treating pending order as a reason for a stale forecast.- Cumulative count after June 29 reviews: **1,041**. Remaining budget at that point: **1,959** (slight errors/duplicate agent-log searches may make this conservative).
- June 30: 35 (10 + 10 + 8 + 7). Cumulative **1,076**, remaining **1,924**.
- July 1: 34 (9 + 10 + 7 + 8). Cumulative **1,110**, remaining **1,890**.
- July 2: 27 (9 + 10 + 8). Cumulative **1,137**, remaining **1,863**.
- July 3: 44 (9 + 10 + 7 + 9 + 9), including a sixth-question near-term rotation covering Trey Alexander, Cyclospora, the university disciplinary investigation, foreign-firm IPO, and Typhoon Bavi. Cumulative **1,181**, remaining **1,819**. Actual shared-tool calls from the five agents' structured logs; no search-tool errors observed.
- July 5: 37 (9 + 8 + 7 + 6 + 7). Cumulative **1,262**, remaining **1,738**. No search/forecast-submission errors; one nonforecast local file error in motor review did not affect its exact accepted q556116 call.
- July 6: **37** (World Cup 9; Wimbledon/cricket 8; motor 4; immediate officials 9; rotation 7). Cumulative **1,299**, remaining **1,701**. All 10 material submissions accepted with no tool errors. Immediate-officials reviewer exceeded its eight-call cap by one extra historical trade check; no ninth-call result justified a change, so document and tighten rather than hide it. Parent qid typos 607343/91462/927797 were corrected to exact market records 607314/26225/927657 before any forecast; never send an unverified numeric qid.
- July 8: **36** (World Cup 7; Wimbledon/cricket 9; officials/near-window 8; motor/Tour 5; event rotation 7). Cumulative **1,370**, remaining **1,630**. Fourteen material updates accepted without errors and exactly reconciled to the 14-record July 8 export; active coverage 240/240. All five reviewers used their actual reported search counts, with no assumption that unused caps were consumed.
- July 9: **34** (World Cup 9; Wimbledon/Bavi 10; near-window sports approvals 7; officials 8). Cumulative **1,404**, remaining **1,596**. Thirteen accepted submissions, no submission/search errors. A no-results search and a blocked direct-fetch attempt (no external data used) were documented separately from tool failures.
- Local `articles/` searches are free and useful for discovery. Use current-date-capped news searches to verify material claims.

## Cadence from June 30
- Do not fill a cluster's search cap just because it exists. One adequate recent authoritative source or corroborating pair suffices for a no-change check. Reuse results across qids in the same cluster.
- Target roughly **32 shared searches per active day through the World Cup/Wimbledon climax**, then roughly **16** when those frequent-event clusters finish. This preserves capacity for later market questions without missing actual results.
- Most frequent checks: World Cup actual knockout outcomes (through July 19); Wimbledon actual rounds (through July 12); Women's T20 semifinals/final (through July 5); verge-of-event appointments/releases in current criteria windows. Motor sport: verification after a session or credible injury/penalty/announcement, not speculative weekday re-reporting.
- Rotate two or three less-imminent question groups with 6–10 shared searches instead of repeatedly giving every political question a separate full search. Questions with no qualifying event in a future window do not necessarily need a daily full refresh. Carry-forward forecasts remain active.
- If cumulative usage reaches 2,400: focus fresh searches on actual completed results, qualifying official events, imminent releases, and credible material-source changes. Keep 200 calls for contingencies. No uncovered qid receives a bogus `Unknown` or `Other` merely to economize: its last substantive forecast remains active.
- Avoid using post-cutoff undated pages even during the simulated later months. A mid-July agent correctly excluded an undated PGA page exposing future Open scores on June 29.
