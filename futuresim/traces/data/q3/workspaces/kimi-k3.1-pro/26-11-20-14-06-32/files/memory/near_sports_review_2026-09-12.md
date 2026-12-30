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

Courtney Lindsey also appeared in the winning US mixed 4x100m relay, but that shared, different-discipline result is not given an additional 200m adjustment. Bednarek gains only two percentage points: 100m speed is evidence of current sprint condition, not proof of 200m victory. Most of that small transfer comes from leader Tebogo, with half a point from Gout; Lindsey and the residual stay fixed.

**Proposed full distribution:** `{"Letsile Tebogo":0.5325,"Kenny Bednarek":0.2245,"Gout Gout":0.17,"Courtney Lindsey":0.051}`.

**Deltas from scope:** Tebogo **0.5475 → 0.5325 (−0.015)**; Bednarek **0.2045 → 0.2245 (+0.020)**; Gout **0.175 → 0.17 (−0.005)**; Lindsey **0.051 → 0.051 (0.000)**. Named sum remains **0.978**; unnamed-runner residual remains **0.022**; total **1.00**.

Canonical eligible update source (verified in the stored crawl): https://www.straitstimes.com/sport/werro-beats-hodgkinson-in-800m-thriller-jefferson-wooden-lights-up-budapest

Adjacent-event context only: https://www.aljazeera.com/sports/2026/9/12/mondo-duplantis-jakob-ingebrigtsen-world-athletics-ultimate-championship

### q216881 — Which television series will win Outstanding Comedy Series at the 2026 Primetime Emmy Awards?

**HOLD — exact scope forecast retained.** The Television Academy's formal 78th Primetime Emmy announcement is required, resolving to the programme title. Current `Emmy`, `Emmys`, `Comedy Series`, `Hacks` and `Widow's Bay` checks produced no September 12 category forecast, voting evidence or winner announcement. The one Comedy Series co-mention concerns Leslie Jones's historical supporting-actress nominations, not this award. The one-point Hacks-to-Widow's Bay move described on September 11 is already represented by the .52/.18 opening values and is not credited again.

**Held distribution:** `{"Hacks":0.52,"Widow's Bay":0.18,"Shrinking":0.10,"Abbott Elementary":0.075,"Margo's Got Money Troubles":0.055}`. Named sum **0.93**; unnamed-series residual **0.07**; total **1.00**.

Checked unrelated current co-mention, not award evidence: https://www.thedailybeast.com/obsessed/why-snl-star-leslie-jones-would-rather-roast-houses-than-people/

### q440552 — Who will win Outstanding Lead Actress in a Drama Series at the 2026 Primetime Emmy Awards?

**HOLD — exact scope forecast retained.** The criterion requires the Television Academy's formal announcement and the **actress's full name**, not a character or series. The current broad Emmy searches and exact `Rhea Seehorn` check returned no new category forecast, official announcement or differentiated evidence for Keri Russell, Zendaya, Chase Infiniti or Carrie Coon. No future ceremony date is treated as a result, and yesterday's already-assessed editorial prediction is not recycled.

**Held distribution:** `{"Rhea Seehorn":0.54,"Keri Russell":0.20,"Zendaya":0.17,"Chase Infiniti":0.06,"Carrie Coon":0.03}`. Named sum **1.00**; residual **0.00**; total **1.00**.

No qualifying current category source URL was found in the bounded crawl.

### q816232 — Which stadium will UEFA select to host the 2029 men's Champions League final?

**HOLD — exact scope forecast retained.** UEFA's public venue award, or reliable contemporaneous reporting of it, determines the answer; the initial selection governs even if the venue later changes. Searches for `2029 Champions League`, `UEFA 2029`, `Champions League final 2029`, `Camp Nou 2029` and `Wembley 2029` returned no selection announcement or credible new venue report. Unrelated stadium use and metadata do not award hosting rights.

**Held distribution:** `{"Spotify Camp Nou":0.56,"Wembley Stadium":0.44}`. Named sum **1.00** across the scoped venue set; residual **0.00**; total **1.00**.

No qualifying UEFA selection source URL was found in the bounded current crawl.

### q873349 — Which television series will win Outstanding Drama Series at the 2026 Primetime Emmy Awards?

**HOLD — exact scope forecast retained.** The Academy's Outstanding Drama Series announcement controls, returning the programme title. No current-crawl Emmy report supplied a winner or fresh category-level forecast; the exact `The Pitt` plus `Drama Series` check was also empty. Earlier The Pitt/Pluribus editorial calls remain context, not new September 12 evidence, and receive no repeated adjustment.

**Held distribution:** `{"The Pitt":0.48,"Pluribus":0.40,"Paradise":0.03,"The Diplomat":0.025,"Slow Horses":0.02}`. Named sum **0.955**; unnamed-series residual **0.045**; total **1.00**.

No qualifying current category source URL was found in the bounded crawl.

### q518392 — Which city will be awarded hosting rights for the 2029 World Athletics Championships?

**HOLD — exact scope forecast retained.** World Athletics' first public award controls, and the answer must be the selected **city**, not a country or stadium. `2029 World Athletics`, `2029 World Championships` and `World Athletics 2029 host` returned no selection report. Current Budapest coverage concerns the 2026 Ultimate Championship; it neither announces nor informs a completed 2029 outdoor-championship host award.

**Held distribution:** `{"London":0.47,"Munich":0.20,"Nairobi":0.17,"Rome":0.09,"New Delhi":0.035}`. Named sum **0.965**; unnamed-city residual **0.035**; total **1.00**.

Checked different-event current source: https://www.aljazeera.com/sports/2026/9/12/mondo-duplantis-jakob-ingebrigtsen-world-athletics-ultimate-championship

### q753240 — Which club will win the 2026 Campeones Cup?

**HOLD — exact scope forecast retained.** The official competition winner after the match, including extra time or penalties if needed, controls resolution. Exact `Campeones Cup` searches returned no article; current `Inter Miami`, `Toluca` and `Cruz Azul` checks also returned no match, participant change, injury report or result. No club gains from metadata or an assumed future bracket.

**Held distribution:** `{"Inter Miami CF":0.37,"Toluca FC":0.34,"Cruz Azul":0.29}`. Named sum **1.00** across the scoped club set; residual **0.00**; total **1.00**.

No qualifying Cup or current club source URL was found in the bounded crawl.

### q425800 — Who will win the UFC flyweight title fight at UFC 331?

**HOLD — exact scope forecast retained.** Resolution requires the officially declared winner of the UFC 331 flyweight championship bout on fight night; later changes do not alter it. `UFC 331`, `Joshua Van` and `Pantoja` searches returned no current booking change, withdrawal, weigh-in or fight result. The future September 19 event is not a result, and this title bout is not merged with the lightweight co-main event.

**Held distribution:** `{"Joshua Van":0.63,"Alexandre Pantoja":0.34,"Kyoji Horiguchi":0.005,"Manel Kape":0.005,"Tatsuro Taira":0.005}`. Named sum **0.985**; unallocated residual **0.015**, not a synthetic named outcome; total **1.00**.

No qualifying fight source URL was found in the bounded current crawl.

### q574553 — Who will win the lightweight co-main event at UFC 331?

**HOLD — exact scope forecast retained.** The officially declared fight-night winner of the **lightweight co-main event** controls, independently of the flyweight title fight. `UFC 331`, `Tsarukyan`, `Arman Tsarukyan` and `Mauricio Ruffy` searches returned no new booking, readiness report or result. Metadata and other divisions cannot supply this winner.

**Held distribution:** `{"Arman Tsarukyan":0.60,"Mauricio Ruffy":0.36,"Charles Oliveira":0.005,"Ilia Topuria":0.005,"Justin Gaethje":0.005}`. Named sum **0.975**; unallocated residual **0.025**, not a synthetic named outcome; total **1.00**.

No qualifying fight source URL was found in the bounded current crawl.

### q297571 — Which club, if any, will win the La Liga Madrid derby on September 20, 2026?

**PROPOSED UPDATE.** The official **September 20 Real Madrid–Atletico Madrid** final score controls, with Draw if level. No derby result has been published. There is, however, new target-team form: on September 12 Real defeated Rayo Vallecano **4–1**, with Kylian Mbappe scoring twice and Jude Bellingham and Alvaro Carreras also scoring. The report says Real responded to their previous league defeat and that Mbappe now has seven goals in all competitions this season. It also states Real next travel to Elche on Tuesday, underscoring that more evidence can arrive before the derby.

This completed different fixture earns only a modest two-point move from Draw to Real; it is not treated as a head-to-head result or a guarantee. Atletico's branch is left unchanged rather than layering an additional adjustment from older background references, and the next fixtures remain capable of superseding this form signal.

**Proposed full distribution:** `{"Real Madrid":0.47,"Atletico Madrid":0.26,"Draw":0.27}`.

**Deltas from scope:** Real Madrid **0.45 → 0.47 (+0.02)**; Atletico Madrid **0.26 → 0.26 (0.00)**; Draw **0.29 → 0.27 (−0.02)**. Named sum **1.00**; residual **0.00**; total **1.00**.

Canonical eligible update source (verified in the stored crawl): https://www.arabnews.com/football/mbappe-at-the-double-as-real-madrid-sink-rayo-3001515

### q564365 — Who will score the match-winning goal in Portugal's opening fixture of the 2026–27 UEFA Nations League?

**HOLD — exact scope forecast retained.** UEFA's match report or qualifying contemporaneous coverage must credit the specific goal that puts the winning side one goal above the opponent's final total; a draw lawfully yields `No winning scorer`. Current `Nations League`, `Portugal Nations League`, `England Spain Wembley` and `Portugal Ronaldo` checks found no target fixture, lineup or completed match. The general Nations League hits concerned a France squad and Belgian eligibility history, not Portugal. No club performance is substituted for the precise international winning-goal action.

**Held distribution:** `{"Cristiano Ronaldo":0.275,"Bruno Fernandes":0.116,"No winning scorer":0.115,"Goncalo Ramos":0.10,"Rafael Leao":0.075}`. Named sum **0.681**; unnamed-scorer residual **0.319**; total **1.00**.

Checked unrelated current Nations League co-mention: https://www.irishtimes.com/sport/soccer/2026/09/12/guimaraes-and-saka-fire-arsenal-to-win-at-sunderland/

### q173061 — Which national team will win the England–Spain UEFA Nations League match at Wembley on September 19, 2026?

**HOLD — exact scope forecast retained.** UEFA's completed-match result controls; Spain or England requires a full-time win and Draw requires a level score. Exact England/Spain/Wembley searches returned no current report, squad development or result, and the broad Nations League sweep contained no target article. The September 19 fixture description and later metadata date are not a final score.

**Held distribution:** `{"Spain":0.38,"England":0.36,"Draw":0.24}`. Named sum **0.98**; unallocated forecast residual **0.02**, not a fourth outcome; total **1.00**.

No qualifying match source URL was found in the bounded current crawl.

### q447470 — Who will win the 2026 Formula One Azerbaijan Grand Prix?

**HOLD — exact scope forecast retained.** The eventual official FIA race classification for Azerbaijan controls. `Azerbaijan Grand Prix` and `Baku F1` returned no current Baku-specific report or result. Today's Spanish GP qualifying materially changes q48458, but is not immediately credited again as circuit-independent evidence for Baku. The future September 26 metadata date is not a winner announcement.

**Held distribution:** `{"Andrea Kimi Antonelli":0.45,"George Russell":0.16,"Lando Norris":0.13,"Lewis Hamilton":0.12,"Charles Leclerc":0.09}`. Named sum **0.95**; unnamed-driver residual **0.05**; total **1.00**.

No qualifying Azerbaijan race source URL was found in the bounded current crawl.

### q540490 — Which Indian cricketer will publicly say by September 20, 2026, that the 2027 men's ODI World Cup will be his last for India?

**HOLD — exact scope forecast retained.** The required actor/action is an **Indian cricketer himself publicly declaring between September 1 and September 20 inclusive** that the 2027 men's ODI World Cup will be his final World Cup for India. Current `Rohit Sharma 2027` and `Virat Kohli 2027` searches returned no new qualifying report. There is thus no newly published declaration and no basis for another downward move from Rohit's already-credited noncommittal .38. Third-party predictions, coaches' opinions, participation speculation and noncommittal language do not meet the declaration criterion; retirement timing itself is not the resolving action.

**Held distribution:** `{"Rohit Sharma":0.38,"Virat Kohli":0.28}`. Named sum **0.66**; residual **0.34** for the remaining unallocated declaration-window probability, without inventing an invalid named outcome; total **1.00**.

No new qualifying declaration source URL was found in the bounded current crawl.

### q158157 — Which national team will win the first UEFA Nations League match between the Republic of Ireland and Israel in September 2026?

**HOLD — exact scope forecast retained.** The first September match's final score controls, with Draw if level. Exact Ireland/Israel/Nations League, Ireland/Israel/football and Republic-of-Ireland/Israel searches returned no target fixture report, squad news or completed score. Current Ireland/Israel co-mentions concern Irish politics and President Trump's visit; they have no evidentiary bearing on the national football teams and are not used. No unrelated geopolitical language is converted into a sporting outcome.

**Held distribution:** `{"Republic of Ireland":0.45,"Israel":0.28,"Draw":0.27}`. Named sum **1.00**; residual **0.00**; total **1.00**.

Checked unrelated political co-mention, not match evidence: https://www.timesofisrael.com/trump-says-irish-unification-would-be-fantastic-will-happen-eventually/

### q315568 — Who will Aston Martin announce as Lance Stroll's teammate for the 2027 Formula One season?

**HOLD — exact scope forecast retained.** Aston Martin itself must announce its complete 2027 race lineup with Lance Stroll by December 31; a confirmed race-seat contract qualifies, while reserve, test and advisory roles do not. `Aston Martin 2027` and `Lance Stroll teammate` returned no announcement. Current Fernando Alonso/Aston Martin co-mentions merely report his 18th-place Spanish GP qualifying position and Stroll's failure to set a competitive time. Those 2026 on-track facts are not 2027 contracts and do not justify transferring this forecast from the separate Baku or Spanish race questions.

**Held distribution:** `{"Fernando Alonso":0.54,"Sergio Perez":0.14,"Yuki Tsunoda":0.10,"Carlos Sainz":0.06,"George Russell":0.04}`. Named sum **0.88**; unnamed-driver residual **0.12**; total **1.00**.

Checked different-action current source: https://www.straitstimes.com/sport/formula-one/mclarens-lando-norris-produces-a-masterpiece-to-take-spanish-gp-pole

## Review totals, residuals and execution controls

- **HOLD: 16** — q30434, q581343, q216881, q440552, q816232, q873349, q518392, q753240, q425800, q574553, q564365, q173061, q447470, q540490, q158157, q315568.
- **PROPOSED UPDATE: 4** — q48458, q487575, q653425, q297571.
- **20 total = 16 HOLD + 4 PROPOSED UPDATE; unique qids: 20; duplicate qids: 0; unreviewed qids: 0.** All twenty IDs match the canonical scope exactly; there is no squash qid in that scope and no out-of-scope question was added.
- Proposal uncertainty: Madrid qualifying is not the race classification; the Opta derby model is not the official score; Bednarek's 100m win is not the men's 200m final; Real's Rayo result is not the September 20 derby. No named probability is 0 or 1 unnecessarily, no proposal exceeds five outcomes, and each named sum plus its separate residual is exactly 1.00.
- HOLD maps reproduce the current scope values exactly. For q48458, the order and named composition change because actual qualifying promotes Verstappen into the five-driver cap and moves Russell into residual; the numerical deltas and both named/residual sums are stated above rather than silently dropping probability.
- No forecast submission, `next_day` call, MCP/external news search, subagent, market/scope/current-ledger write, immutable/history edit, or edit of yesterday's report was performed. This artifact is research and proposals only.
