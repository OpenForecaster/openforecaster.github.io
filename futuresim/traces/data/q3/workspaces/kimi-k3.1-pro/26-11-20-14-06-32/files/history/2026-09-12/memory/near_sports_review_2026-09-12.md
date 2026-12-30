# Near-sports research review — 2026-09-12

## Scope, evidence and controls

Reviewed exactly the **20 active qids enumerated in `memory/scope_near_sports_2026-09-12.json`**, using the complete stored criteria and the scope forecasts as the only opening distributions. The September 11 review and September 12 calibration note supplied context, not reusable conclusions: each event, candidate and report was checked afresh in the current crawl. In particular, yesterday's Widow's Bay nudge and United's already-credited Sabah adjustment are in today's opening maps and receive no second credit. NAZA, the now-resolved women's javelin and Aston Villa–Nottingham Forest are outside today's scope and are not reviewed as active questions.

Searches used the bounded local form `python -I /agent/workspace/local_search.py TERMS --crawl-date 2026-09-12 --max-date 2026-09-12 --max 5 --chars 5000`, including event wording, alternate wording, candidate names and relevant co-mentions. Returned reports with an older `date_publish` were eligible only when that date was no later than **2026-09-12**. No MCP news or outside-corpus search was used. A null result in this bounded corpus is not represented as worldwide absence.

A metadata resolution date, scheduled fixture, practice session, qualifying result, preview, poll, model forecast or adjacent event is not recorded as the target outcome. Actual results are described only when a stored published report states them. Proposed probabilities remain forecasts, not resolutions. Every named outcome below is a positive, finite, criterion-appropriate string; no qid has more than five. Named sums are at most 1.00. Residuals are unallocated probability, explained separately, and are never converted into an `Unknown`, `TBD`, `Other` or `N/A` outcome. Each distribution totals 1.00 including its stated residual.

The canonical primary URLs for all four proposed updates were checked directly against `/agent/workspace/articles/2026/09/12/articles.jsonl`; each resolves in that stored crawl to the cited title and `date_publish=2026-09-12`.

## Per-qid research register

### q30434 — Who will win the men's javelin throw at the inaugural World Athletics Ultimate Championship in September 2026?

**HOLD — exact scope forecast retained.** The criterion requires the athlete awarded the **men's javelin gold** in World Athletics' official Ultimate Championship results. Current searches for Pathirage, Rumesh Tharanga, Julian Weber, Anderson Peters, Dawid Wegner and Arshad Nadeem returned no eligible current-crawl athlete report. The fresh championship roundup does contain an actual **women's** javelin result—Haruka Kitaguchi 68.92m ahead of Yan Ziyi—but no men's javelin result. Generic championship reports likewise establish other completed disciplines, not this title. The September 13 metadata date is not a gold-medal announcement, and no Asian Games or other javelin final is blended with q30434.

Calibration was sanity-checked rather than mechanically transferred: Kitaguchi's established-champion win supplies no male-specific performance measurement and cannot justify increasing or decreasing young Pathirage's .70. His leading branch is not extended on youth hype; Nadeem's established-champion .04 branch is not erased. The current report's sudden early elimination of a champion in **men's hammer** illustrates format jeopardy in another event, but is not new male-javelin season-form or experience evidence. Without fresh male-event form, entries or results, the calibrated male field stays unchanged and the women's q261941 result is not recredited.

**Held distribution:** `{"Rumesh Tharanga Pathirage":0.70,"Julian Weber":0.10,"Anderson Peters":0.08,"Dawid Wegner":0.05,"Arshad Nadeem":0.04}`. Named sum **0.97**; unnamed-athlete residual **0.03**; total **1.00**.

Checked current sources: https://www.straitstimes.com/sport/werro-beats-hodgkinson-in-800m-thriller-jefferson-wooden-lights-up-budapest ; https://www.aljazeera.com/sports/2026/9/12/mondo-duplantis-jakob-ingebrigtsen-world-athletics-ultimate-championship

### q48458 — Which driver will win the 2026 Formula One Spanish Grand Prix?

**PROPOSED UPDATE.** Resolution still requires the official FIA/Formula One race classification for the September 13 race; no race winner was published in the checked reports. The material new evidence is **actual Saturday qualifying**, not a repeat of Friday practice credit. Lando Norris took pole in 1:31.824, Kimi Antonelli was second by 0.011 seconds, Max Verstappen third, Lewis Hamilton fourth, Charles Leclerc fifth and George Russell sixth. The top four, from four teams, were separated by just 0.19 seconds. Reports explicitly say Hamilton avoided a penalty following his final-practice incident; no later grid-penalty change was found in the bounded crawl.

This grid matters because contemporaneous reporting says overtaking is likely to be unusually difficult. It does not make pole certain: the tiny qualifying gaps, high-degradation surface, multiple-stop possibilities, safety cars and errors preserve substantial race uncertainty. Friday FP credit is therefore not added again, and FP3 is used only to understand the repaired-car/no-penalty context. Norris becomes a narrow leader rather than a near-certain winner, Antonelli remains close, Verstappen is promoted into the five named branches at P3, and Russell moves into the residual after P6.

**Proposed full distribution:** `{"Lando Norris":0.34,"Kimi Antonelli":0.31,"Max Verstappen":0.14,"Lewis Hamilton":0.095,"Charles Leclerc":0.06}`.

**Deltas from scope:** Norris **0.14 → 0.34 (+0.20)**; Antonelli **0.42 → 0.31 (−0.11)**; Hamilton **0.12 → 0.095 (−0.025)**; Leclerc **0.09 → 0.06 (−0.03)**; Russell's explicit **0.19** is removed into the unallocated residual after qualifying sixth; Verstappen moves from the former pooled residual to an explicit **0.14**. Proposed named sum **0.945** (scope **0.96**); residual **0.055** (scope **0.04**) for Russell and every other unlisted eligible driver; total **1.00**.

Canonical eligible update source (verified in the stored crawl): https://www.straitstimes.com/sport/formula-one/mclarens-lando-norris-produces-a-masterpiece-to-take-spanish-gp-pole

Corroborating qualifying/grid and penalty reports: https://www.arabnews.com/motorsport/norris-snatches-thrilling-spanish-gp-pole-from-antonelli-3001479 ; https://www.irishtimes.com/sport/2026/09/12/lando-norris-shocks-himself-with-f1-spanish-gp-pole/

### q487575 — Which club will win the Manchester derby hosted by Manchester United in September 2026?

**PROPOSED UPDATE.** The criterion needs the official final score at Old Trafford, including stoppage time, with Draw if level. Al Jazeera's September 12 preview explicitly schedules the match for **Sunday, September 13**, so its predictions and team news are not an actual derby result. The fresh, quantitatively useful evidence is the published **Opta supercomputer** forecast: Manchester City **44.2%**, Manchester United **31.6%**, Draw **24.2%**. The proposal adopts those current model probabilities rather than treating either the model or betting selections as truth.

The same preview lists Carlos Baleba and Amad Diallo as unavailable for United and Jeremy Doku for City. No extra subjective availability adjustment is layered on top of the model. United's 4–0 Sabah match is recapped but receives no second credit: the previous one-point move is already in scope. A separate Khaleej Times article reporting that 92% of outright win wagers selected City was checked but not used as a win probability; wager-share sentiment is not a calibrated 92% outcome chance.

**Proposed full distribution:** `{"Manchester City":0.442,"Manchester United":0.316,"Draw":0.242}`.

**Deltas from scope:** City **0.49 → 0.442 (−0.048)**; United **0.30 → 0.316 (+0.016)**; Draw **0.21 → 0.242 (+0.032)**. Named sum **1.00**; residual **0.00**; total **1.00**. These are pre-match probabilities, not a published score.

Canonical eligible update source (verified in the stored crawl): https://www.aljazeera.com/sports/2026/9/12/man-united-vs-man-city-premier-league-predictions-schedule-team-news-lineups

Checked but not treated as probability evidence: https://www.khaleejtimes.com/sports/football/manchester-derby-uae-fan-data-shows-where-local-loyalty-lies

### q581343 — Who will win Okinawa's 2026 gubernatorial election?

**HOLD — exact scope forecast retained.** Officially announced election results, or reliable reporting of them, are required; the winner's full name must be returned. Current searches for `Okinawa`, `Denny Tamaki`, `Genta Koja` and `Takamasa Kinoshita` returned no eligible election report, candidate development, credible new poll or official count. The broad `gubernatorial` check yielded unrelated Michigan coverage, not Okinawa. No new credible political, polling or result report exists in this bounded crawl to alter the .57/.40/.01 field. The September 13 metadata date supplies neither votes nor a winner.

**Held distribution:** `{"Denny Tamaki":0.57,"Genta Koja":0.40,"Takamasa Kinoshita":0.01}`. Named sum **0.98**; unallocated residual **0.02**; total **1.00**.

No qualifying election source URL was found in the bounded current crawl.

### q653425 — Who will win the men's 200m at the 2026 World Athletics Ultimate Championship?

**PROPOSED UPDATE.** Official World Athletics results for the **men's 200m final** control resolution. No current report supplied that final, its winner, or a published qualifying/finalist list. Searches for Tebogo and Gout Gout returned no current-crawl report. The genuine fresh evidence is adjacent but athlete-specific: a September 12 Reuters report says **Kenny Bednarek won the championship men's 100m in 9.85 seconds**, pulling away from Oblique Seville (9.90). This is a published individual performance by a modelled 200m candidate, so a restrained update is warranted rather than treating the event as a 200m result.

Courtney Linds
[...truncated]