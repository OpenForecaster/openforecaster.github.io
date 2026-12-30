# June 30 review protocol

- Simulated date: **2026-06-30**. Read exact assigned questions and criteria in `/agent/workspace/market.csv`, current my_prediction, `/agent/workspace/memory/DAILY_2026-06-30.md`, and any named prior review.
- All 252 questions still have active forecasts. None resolved in the latest transition. Three deadlines are July 1: 344207, 619176, 659176; conditional questions may be void if their trigger doesn't occur.
- Use news search capped to June 30. Exclude later-dated local pages and undated future-result leaks. Local articles are for discovery; verify material results and official events. Today's small corpus contains confirmed Paraguay-Germany reports.
- Follow the shared limits in your assignment, not yesterday's generic 16-call cap. Use shared sources and finish in approximately 15–20 minutes. No next_day, unassigned qids, or edits to market/predictions.
- Actual current results only. Paraguay beat Germany 4-3 on penalties after 1-1 a.e.t. Brazil beat Japan 2-1 previously. Don't treat France–Sweden, Netherlands–Morocco or later matches as complete without verification.
- Women’s T20 first semifinal is Australia–West Indies, scheduled June 30 at 14:30; no result was available by last review. Wimbledon play has begun; Sinner survived five sets and said no lasting foot damage, Djokovic advanced in four and reported not being fresh. Current title/finalist forecasts already reflect that.
- NBA: Portland acquired Ja Morant and is reportedly out on Brown. Reassess Brown rather than blindly carrying the former Portland leader. LeBron team choice remains a separate qid and exact decision timing/formality matters.
- For conditional questions respect trigger/no-event clauses. At most five concrete allowable names, numeric probability sum <=1.0. Literal None only when explicitly allowed by criteria. No Unknown/Other/TBD/N/A.
- Submit every materially changed forecast via `mcp__forecast__submit_forecasts`, exactly once per qid. Do not merely propose it. No submission if unchanged. Check tool acceptance. Return exact payloads, accepted/errors, unchanged qids and concise dated sources; save the assigned June 30 review file.
