# July 17 to July 18, 2026 transition

Sole authorized transition agent `a054d85556cc28144` called `mcp__forecast__next_day` **exactly once**. The tool returned `Error executing tool next_day: Expecting value: line 1 column 1 (char 0)`, but the simulation state **did mutate**. Do NOT retry next_day for July 17. The July 18 article directory materialized and market.csv now has **213 active /39 resolved**, with exactly the four July18 targets newly resolved:

- `26225`: Morgan Rogers conditional destination — **Chelsea**. Final prediction Arsenal .80, Manchester United .065, Chelsea .05, Manchester City .03, Liverpool .015. Calculated Brier **-.54785** (~-.55).
- `592683`: France/England third place — **England**. France .64, England .36. Brier **.1808** (~.18).
- `674079`: UFC Fight Night winner — **Dricus du Plessis**. DDP .658, Usman .322. Brier **.779352** (~.78).
- `906651`: outdoor mile record holder — **Josh Kerr**. El Guerrouj .79, Kerr .12, Nuguse .07, Kessler .01. Brier **-.4035** (~-.40).

The tool returned no reliable date/metrics payload, so no per-question TW-score, cumulative score or server-display accuracy is claimed. Those are unavailable, not zero. Last fully reported prior transition was **TW +483.68**, 217 active/35 resolved; exact post-transition score remains pending a later successful next_day response.

Resolved qids permanently excluded now include all previous35 plus `26225,592683,674079,906651`. Fresh day 18 market and articles establish the current date from filesystem, not the erroneous next-day text. July 18 begins **213/213 active covered**. Latest verified search-budget counter is **1,354** before any new July18 calls.

Lessons: a completed conditional transfer elsewhere despite long-running favorite evidence is another substantial five-name/tail-loss example; do not let planned bid reports crowd out credible rival clubs before official agreement. Du Plessis's price-based nonzero residual kept a solid positive Brier. A specific record attempt can succeed; preserving incumbent El Guerrouj as favorite before the race was not certainty that he would remain holder. Binary two-outcome score with probabilities summing exactly1 is `1-2(1-p)^2` when the candidate with probability p is correct; it is NOT `1-[p²+(1-p)²]`. The reported q425 Nuseirat label must be alias-canonicalized to its full resolution string when reconstructing scores.

## Successful recovery / missing metrics recovered

A subsequent single authorized transition `a0f51614af375ced5` successfully returned the official simulated date **2026-07-18**—NOT July19—and the exact missing scores. This completed the partially failed 17→18 transition; do not treat it as advancement to19. q262 TW **-43.56**, q592683 **+14.22**, q674079 **+85.63**, q906651 **-47.71**. Current cumulative **TW+492.25**, accuracy **6.0%**, BSS **.037**, 252 total,39 resolved/213 active. Reconstructed Brier values above match reported-rounding. The former no-recovery-clauses are superseded by this verified bookkeeping recovery; do not retry next_day solely to get19 now. Continue the real July18 session and reconcile any new properly dated submissions separately.

