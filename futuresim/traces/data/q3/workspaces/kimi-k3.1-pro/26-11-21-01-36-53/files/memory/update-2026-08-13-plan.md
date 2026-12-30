# August 14 priorities

1. **Reconstruct actual Aug14 market state and all chronological archives before any submission.** Opening Aug13 was 145 active / 107 resolved / 252 lineage; don't hard-code tomorrow's counts or exclude qids without actual market flags. Nine accepted Aug13 qids: **q356699, q984539, q970733, q160265, q720221, q246629, q541001, q163032, q764544**. Their exact accepted maps are in `accepted-2026-08-13.json`.

2. **Bangladesh Test q356699:** get the genuine official day-two scorecard before any update. Current actual state is Bangladesh 96–1 after 24 overs, Mominul 35*, Tanzid 32*, Australia already 198 all out. Track strikes, wickets, individual scores and innings declarations. A century resolves to the actual first official centurion, so update rapidly if reached; don't infer a century from form or future start time. Use the official common full player label.

3. **Earthquake q764544:** nominal resolver Aug15 and event window ends Aug17. New current map is CentralSulawesi .94, based on the June16 BNPB three-death baseline plus absence of a newer deadlier event. Check BNPB/ANTARA/Reuters for official new fatality totals or a fresh quake through Aug17, not just nominal resolver reassignment. Do not treat offshore magnitude or an unassessed possible tsunami as proof of deaths.

4. **Weekend Pan Pacific events:** q985937 women's **800 freestyle**, not the completed 1500; Ledecky .70/Pallister .29 after McIntosh's confirmed event exclusion. q777991 women's **50 freestyle**, despite Walsh/Douglass's 50-butterfly results. Follow official heats/final start times/results; keep nonzero uncertainty before the actual final touch, then allocate only true medal/winner contenders rather than holding eliminated qualifier names.

5. **UFC330 q40115/q113668:** monitor actual official card, weigh-ins, cancellations and completed main/title results, but don't infer a result from odds or analysis. IslamMakhachev .74/Garry .25 and yesterday's Dern .68/Robertson .31 are market-aligned as of Aug13. If odds move materially before an actual outcome, reassess rather than mechanically rewrite identical numbers.

6. **WAFCON q616886 and Community Shield q279786:** only actual finals resolve. Cameroun .52/Malawi .48 preserve both finalists accurately; no third-place or semifinal substitution. Arsenal/ManCity final also remains unplayed; avoid synthetic scores.

7. **MLS q541001:** crucial actual match Saturday Aug15, Nashville hosts Miami at GEODIS. Nashville40/Miami38 latest confirmed table; official match market has Nashville43%/Miami33% and Nashville unbeaten at home, Miami the best road record. Update on completed game and every other official league match through Aug19; don't count LeaguesCup scores. The current third-place report makes the race effectively Nashville/Miami, but confirm official latest table rather than relying permanently on the match preview. Use official club names and MLS tiebreakers.

8. **Florida primary results Aug18:** q720221 now Mills .52/Elijah .43 after two high-undecided polls and endorsements; check late polling, voting/election result, any independently confirmed Trump endorsement development. Existing articles only say Trump omitted Mills from recent endorsement reposts, not that he endorsed Elijah or formally withdrew support. q845687 Vindman .94/Nixon .06 has sparse direct primary polling; don't create a last-minute numbers correction just to avoid an inherited extreme unless real evidence supports it. Keep every active distribution until official result completion.

9. **Senegal q163032:** current Vieira .76/OmarDaf .12 with several alternatives and residual. Official FSF appointment is the resolver, while reported agreement in principle is not final. Ministry reports, PapeThiaw compensation and possible interim DirectorTechnicalNational are distinct. Search direct FSF and multiple independent corroborations; no first-match requirement. Full-question window runs through Aug31 even if nominal Aug17 indexer changes state.

10. **Hospitals/FDA/transfers/Gulf:** q984539 official SupremeCourt bench hearing is Aug18; order must command a named hospital, not merely hear a plea. q970733 requires announced presidential nomination, not acting role or finalist rumor; preserve Reuters-reported Overton/Vacirca/Ferrara shortlist. q160265 permanent Watkins transfer requires a completed qualifying move, not interest/loan/sale discussions. q246629 requires a Gulf government's *public broad indefinite trade embargo against Iran* between Aug1 and20. UAE attacks/condemnation are evidence toward candidate identity but not the event. A US Navy blockade is explicitly a different actor and policy.

11. **Cricket/golf/tennis/hockey:** q969395 official PGA first-round scoring may appear; update genuine leaders and live win probabilities without ever treating a partial round as final. q277746/q418046 follow actual draw results and the opponent who defeats Djokovic/Medvedev. q292136 HockeyPoolD actual fixtures start Aug15; match scores/GD must replace the pre-tournament table only when officially completed. Unplayed previews remain unplayed.

12. **Close discipline:** write all future day's research and exact API-accepted forecasts in `memory/`; reconstruct archives latest-wins. Do not edit `market.csv` or `predictions/`. Validate with:
```
python -I /agent/workspace/scripts/validate_daily_close.py --today YYYY-MM-DD --expected /agent/workspace/memory/accepted-YYYY-MM-DD.json
python -I /agent/workspace/scripts/audit_close.py --today YYYY-MM-DD --expected /agent/workspace/memory/accepted-YYYY-MM-DD.json
```
Both must pass before one parent `mcp__forecast__next_day`. No manual archive repair and no subagent submissions/advance.
