# Near-sports research review — 2026-09-13

## Scope, evidence and controls

Reviewed exactly the **15 active qids enumerated in `memory/scope_near_sports_2026-09-13.json`**. The full forecasts in that file govern every opening map, including Real Madrid .47 / Draw .27 / Atletico Madrid .26 after yesterday's already-incorporated Real–Rayo adjustment. Prior reports supplied context only; all fifteen questions were researched afresh.

Searches used bounded local retrieval in the form `python -I /agent/workspace/local_search.py TERMS --crawl-date 2026-09-13 --max-date 2026-09-13 --max 5 --chars 5000`, with exact event terms, alternate spellings, candidate names and relevant co-mentions. Decision-relevant body passages were read, including the final-score, fixture, injury and future-action details rather than relying on headlines. Every used stored report has `date_publish <= 2026-09-13`. No MCP news, outside-corpus search, clock, submission or subagent was used. Null retrieval in this bounded corpus is not represented as worldwide absence.

Official winner announcements are distinguished from scheduled ceremonies, nominations and critics' predictions. Completed adjacent fixtures or races are not treated as target outcomes. Metadata dates do not establish outcomes. All held maps reproduce the scope exactly. Every proposed map has at most five specific, finite, positive outcomes with named sum at most 1.00; any residual is explained separately and is never a synthetic `Other`, `Unknown`, `TBD` or `N/A` outcome. Every map totals 1.00 including residual.

The three primary update URLs were checked directly against the stored September 13 crawl; each resolves to the cited title with `date_publish=2026-09-13`. Proposals remain subject to independent parent verification.

## Per-qid research register

### q216881 — Which television series will win Outstanding Comedy Series at the 2026 Primetime Emmy Awards?

**HOLD — exact scope forecast retained.** Resolution requires the Television Academy's formal Outstanding Comedy Series announcement for the 78th Primetime Emmy Awards, returning the programme title. September 13 searches for `Emmy`, `Emmys`, `Comedy Series`, `Hacks` and `Widow's Bay` found no official winner announcement, new category-level voting evidence or fresh relevant critic forecast. There is therefore no qualifying newly official outcome to promote. The ceremony's future metadata date does not alter the field, and yesterday's already-included Hacks/Widow's Bay values receive no second credit.

**Held distribution:** `{"Hacks":0.52,"Widow's Bay":0.18,"Shrinking":0.10,"Abbott Elementary":0.075,"Margo's Got Money Troubles":0.055}`. Named sum **0.93**; unnamed-series residual **0.07**; total **1.00**.

No qualifying current Emmy category source URL was found in the bounded crawl.

### q440552 — Who will win Outstanding Lead Actress in a Drama Series at the 2026 Primetime Emmy Awards?

**HOLD — exact scope forecast retained.** The Academy must formally announce the winner, and the required answer is the **actress's full name**, not a character or show title. Current broad Emmy searches plus exact `Rhea Seehorn` and `Keri Russell` checks returned no Academy announcement or differentiated new category evidence for Seehorn, Russell, Zendaya, Chase Infiniti or Carrie Coon. No schedule, nomination or prior editorial preference is treated as an actual award result.

**Held distribution:** `{"Rhea Seehorn":0.54,"Keri Russell":0.20,"Zendaya":0.17,"Chase Infiniti":0.06,"Carrie Coon":0.03}`. Named sum **1.00**; residual **0.00**; total **1.00**.

No qualifying current Emmy category source URL was found in the bounded crawl.

### q816232 — Which stadium will UEFA select to host the 2029 men's Champions League final?

**HOLD — exact scope forecast retained.** UEFA's public selection, or reliable contemporaneous reporting of it, controls; the initial venue award determines the answer even if later changed. Searches for `UEFA 2029`, `Champions League final`, `Camp Nou 2029` and `Wembley 2029` returned no September 13 hosting announcement or credible selection report. Neither stadium is made certain from a metadata date, nomination-style reporting or scheduling inference.

**Held distribution:** `{"Spotify Camp Nou":0.56,"Wembley Stadium":0.44}`. Named sum **1.00** across the scoped venue set; residual **0.00**; total **1.00**.

No qualifying UEFA hosting source URL was found in the bounded current crawl.

### q873349 — Which television series will win Outstanding Drama Series at the 2026 Primetime Emmy Awards?

**HOLD — exact scope forecast retained.** The Television Academy's Outstanding Drama Series announcement controls, returning the programme title. Current `Drama Series`, `Emmy`, `The Pitt` and `Pluribus` checks found no official winner or fresh category forecast. Generic Pittsburgh sports results returned by the shortened programme-name search are unrelated, while prior The Pitt/Pluribus editorial calls are not new September 13 evidence and are not recredited.

**Held distribution:** `{"The Pitt":0.48,"Pluribus":0.40,"Paradise":0.03,"The Diplomat":0.025,"Slow Horses":0.02}`. Named sum **0.955**; unnamed-series residual **0.045**; total **1.00**.

No qualifying current Emmy category source URL was found in the bounded crawl.

### q518392 — Which city will be awarded hosting rights for the 2029 World Athletics Championships?

**HOLD — exact scope forecast retained.** World Athletics' first public award controls, and the answer must be a **city**, not a country or stadium. Searches for `2029 World Athletics`, `2029 World Championships`, `World Athletics 2029 host` and `World Athletics Championships host` returned no selection announcement. Fresh September 13 athletics coverage instead reports completed 2026 Ultimate Championship results. Pathirage's men's javelin win and Bednarek's men's 200m win are actual adjacent results, but those qids are outside today's exact scope; they cannot resolve or reweight a 2029 host-city question.

**Held distribution:** `{"London":0.47,"Munich":0.20,"Nairobi":0.17,"Rome":0.09,"New Delhi":0.035}`. Named sum **0.965**; unnamed-city residual **0.035**; total **1.00**.

Checked different-action current source: https://www.aljazeera.com/sports/2026/9/13/jefferson-wooden-bednarek-complete-ultimate-championship-sprint-doubles

### q753240 — Which club will win the 2026 Campeones Cup?

**PROPOSED UPDATE.** The official winner after the Cup match, including extra time or penalties if needed, still controls; the new report does not publish that winner. It does, however, resolve material **participant uncertainty**. CBS reports a 2–2 Saturday draw between Inter Miami and Nashville in which Lionel Messi scored his MLS-leading 19th goal, and its body explicitly says: **“Inter Miami: Hosts Liga MX champion Cruz Azul on Wednesday in the Campeones Cup.”** Within this question's single-match criterion, that direct fixture identification removes Toluca FC as a live named participant-winner branch.

The remaining preferences are updated without pretending the future match has been played. Conditional on the formerly identified Inter/Cruz pairing, scope shares normalize to approximately .5606/.4394. A small one-point counter-adjustment from Inter to Cruz yields .55/.45, reflecting the mixed latest form: Messi scored and Miami led 2–1, but Nashville equalized in stoppage time and remains unbeaten in four meetings with Miami this season. No separate form penalty is stacked beyond that restrained rounding adjustment.

**Proposed full distribution:** `{"Inter Miami CF":0.55,"Cruz Azul":0.45}`.

**Deltas from scope:** Inter Miami CF **0.37 → 0.55 (+0.18)**; Cruz Azul **0.29 → 0.45 (+0.16)**; Toluca FC's explicit **0.34** is removed because the newly published Cup fixture identifies Cruz Azul, not Toluca. Named sum **1.00**; residual **0.00**; total **1.00**. The September 16 match remains unresolved.

Canonical eligible update source (verified in the stored crawl, published September 13): https://www.cbsnews.com/miami/news/inter-miami-nashville-draw-9-13-2026/

### q425800 — Who will win the UFC flyweight title fight at UFC 331?

**HOLD — exact scope forecast retained.** The criterion requires the officially declared winner of the UFC 331 flyweight championship bout on September 19, with subsequent changes irrelevant. No current `UFC 331` booking or result report was found. A September 13 Irish Times television guide lists **Joshua Van v Alexandre Pantoja** for next Sunday, confirming the scheduled pairing but supplying no completed fight, weigh-in, readiness change or official result. That future listing alone is not used to erase all replacement/cancellation residual or to move win probabilities.

**Held distribution:** `{"Joshua Van":0.63,"Alexandre Pantoja":0.34,"Kyoji Horiguchi":0.005,"Manel Kape":0.005,"Tatsuro Taira":0.005}`. Named sum **0.985**; unallocated residual **0.015**, not an artificial outcome; total **1.00**.

Checked future-listing source only: https://www.irishtimes.com/sport/2026/09/13/three-sporting-events-to-watch-this-week-your-handy-guide-to-sport-on-television/

### q574553 — Who will win the lightweight co-main event at UFC 331?

**HOLD — exact scope forecast retained.** The officially declared fight-night winner of the **lightweight co-main event**, rather than the flyweight title fight, controls. `UFC 331`, `Tsarukyan`, `Arman Tsarukyan` and `Mauricio Ruffy` searches found no new booking, withdrawal, weigh-in, readiness report or result. The general TV guide's flyweight listing cannot resolve or reweight this different division and bout.

**Held distribution:** `{"Arman Tsarukyan":0.60,"Mauricio Ruffy":0.36,"Charles Oliveira":0.005,"Ilia Topuria":0.005,"Justin Gaethje":0.005}`. Named sum **0.975**; unallocated residual **0.025**, not an artificial outcome; total **1.00**.

No qualifying lightweight co-main source URL was found in the bounded current crawl.

### q297571 — Which club, if any, will win the La Liga Madrid derby on September 20, 2026?

**HOLD — exact scope forecast retained.** The official September 20 Real Madrid–Atletico Madrid final score controls, with Draw if level. Current schedule coverage still identifies that match as a **future Sunday fixture**, not a completed result. Fresh Real/Atletico searches yielded no new target-team match to justify moving today's opening map.

The current-crawl September 12 Real–Rayo 4–1 report is the same performance already credited in today's .47 Real opening value; it receives **no second credit**. A September 13 article about Liverpool's fatigue refers to Liverpool's prior 2–1 Champions League win over Atletico, but it is not a new Atletico match or differentiated team development. Barcelona's new 4–2 victory over Levante changes the league-table context, not either derby participant's direct form. Real's upcoming Elche match also remains future evidence to review later, not an existing result.

**Held distribution:** `{"Real Madrid":0.47,"Draw":0.27,"Atletico Madrid":0.26}`. Named sum **1.00**; residual **0.00**; total **1.00**.

Checked future schedule and non-fresh team context: https://www.irishtimes.com/sport/2026/09/13/three-sporting-events-to-watch-this-week-your-handy-guide-to-sport-on-television/ ; https://www.straitstimes.com/sport/tired-liverpool-must-adapt-to-schedule-says-iraola ; https://www.aljazeera.com/sports/2026/9/12/mbappe-double-helps-real-madrid-thump-rayo-vallecano-4-1-in-la

### q564365 — Who will score the match-winning goal in Portugal's opening fixture of the 2026–27 UEFA Nations League?

**HOLD — exact scope forecast retained.** UEFA's official report or Al Jazeera Sport must identify the precise goal that leaves the winning side one goal above the opponent's final total; a draw yields `No winning scorer`. Current Nations League and Portugal-specific searches found no target fixture, lineup or completed match. Fresh Ronaldo coverage concerns his Instagram call for lifetime stadium bans after abusive chants involving another Saudi league match. That off-field statement is neither Portugal selection news nor a match-winning international goal and does not alter his scorer branch.

**Held distribution:** `{"Cristiano Ronaldo":0.275,"Bruno Fernandes":0.116,"No winning scorer":0.115,"Goncalo Ramos":0.10,"Rafael Leao":0.075}`. Named sum **0.681**; unnamed-scorer residual **0.319**; total **1.00**.

Checked unrelated-action current source: https://www.straitstimes.com/sport/football/ronaldo-calls-for-lifetime-bans-after-jota-chants-aimed-at-neves

### q173061 — Which national team will win the England–Spain UEFA Nations League match at Wembley on September 19, 2026?

**HOLD — exact scope forecast retained.** UEFA's completed-match result controls; England or Spain must win at full time and Draw requires a level score. Exact England/Spain/Wembley searches returned no September 13 target report, squad development or final score. Broad Nations League results concerned Ireland, Austria and other opponents, not this fixture. The scheduled Wembley match and later metadata remain future information, not an outcome.

**Held distribution:** `{"Spain":0.38,"England":0.36,"Draw":0.24}`. Named sum **0.98**; unallocated forecast residual **0.02**, not a fourth outcome; total **1.00**.

No qualifying England–Spain source URL was found in the bounded current crawl.

### q447470 — Who will win the 2026 Formula One Azerbaijan Grand Prix?

**PROPOSED UPDATE.** Baku's official FIA classification is still required, and no Azerbaijan winner has been published. Exact `Azerbaijan Grand Prix` and `Baku F1` searches found no target-event report. The new evidence is instead the **completed September 13 Spanish Grand Prix**, which supplies genuine current race form and is not yesterday's qualifying evidence reused.

Andrea Kimi Antonelli earned his eighth win in 14 rounds, beating Max Verstappen by roughly 4.35 seconds, with Lando Norris third. Norris had led by over six seconds before adverse virtual-safety-car timing and a seven-second stop cost him track position, so his pace is not penalized as though third reflected inferior driving throughout. Charles Leclerc finished fourth and George Russell fifth; Lewis Hamilton retired with a brake problem. These facts merit a modest Baku form update, while the venue-specific Madrid procession and luck are not transferred wholesale.

**Proposed full distribution:** `{"Andrea Kimi Antonelli":0.53,"Max Verstappen":0.12,"George Russell":0.10,"Lando Norris":0.14,"Charles Leclerc":0.065}`.

**Deltas from scope:** Antonelli **0.45 → 0.53 (+0.08)**; Russell **0.16 → 0.10 (−0.06)**; Norris **0.13 → 0.14 (+0.01)**; Leclerc **0.09 → 0.065 (−0.025)**; Verstappen moves from the former pooled residual to explicit **0.12** after finishing second; Hamilton's explicit **0.12** is removed into residual after the brake-related retirement and weaker immediate form picture. Proposed named sum **0.955** (scope **0.95**); residual **0.045** (scope **0.05**) for Hamilton and every other unlisted eligible driver; total **1.00**. This remains a restrained future-race forecast, not a claim that Antonelli or any driver has won Baku.

Canonical eligible update source (verified in the stored crawl, published September 13): https://www.aljazeera.com/sports/2026/9/13/f1-leader-antonelli-wins-spanish-grand-prix-as-unlucky-norris-misses-out

Corroborating full-race report: https://www.straitstimes.com/sport/formula-one/antonelli-stretches-lead-as-madrings-first-f1-winner

### q540490 — Which Indian cricketer will publicly say by September 20, 2026, that the 2027 men's ODI World Cup will be his last for India?

**HOLD — exact scope forecast retained.** The required actor/action is an **Indian cricketer himself publicly declaring between September 1 and September 20 inclusive** that the 2027 men's ODI World Cup will be his final World Cup for India. Current Rohit Sharma, Virat Kohli and `last World Cup India` checks returned no new qualifying declaration. Kohli appears in current articles only as a passing entertainment reference or in a historical ODI retrospective; neither is his public final-World-Cup statement. Rohit has no new current report, so his already-credited noncommittal .38 is not reduced again. Third-party speculation, future selection opinions and eventual retirement itself do not meet the declaration condition.

**Held distribution:** `{"Rohit Sharma":0.38,"Virat Kohli":0.28}`. Named sum **0.66**; residual **0.34** for the remaining unallocated declaration-window probability, without inventing a named placeholder; total **1.00**.

No new qualifying declaration source URL was found in the bounded current crawl.

### q158157 — Which national team will win the first UEFA Nations League match between the Republic of Ireland and Israel in September 2026?

**PROPOSED UPDATE.** The official final score of the **first September Ireland–Israel match** remains required; the new report does not provide a result. It does provide direct current squad and venue evidence. Brentford manager Keith Andrews says captain **Nathan Collins** will not be involved this international break because of a calf injury, described in the Ireland report as a clear blow. The same body says the Israel double-header will be played at neutral venues in Hungary and Serbia. This weakens assumptions of Irish home advantage and removes a senior defender.

The adjustment is deliberately small because the report also supplies positive Irish context: John Egan is in solid club form, Jake O'Brien returned for Everton, Adam Idah scored again, and Finn Azaz recorded a goal and two assists. Those offsets prevent a large injury overreaction. Israel receives one point and Draw one point from Ireland; no match outcome is treated as already known.

**Proposed full distribution:** `{"Republic of Ireland":0.43,"Israel":0.29,"Draw":0.28}`.

**Deltas from scope:** Republic of Ireland **0.45 → 0.43 (−0.02)**; Israel **0.28 → 0.29 (+0.01)**; Draw **0.27 → 0.28 (+0.01)**. Named sum **1.00**; residual **0.00**; total **1.00**.

Canonical eligible update source (verified in the stored crawl, published September 13): https://www.irishtimes.com/sport/soccer/2026/09/13/irish-player-tracker-gavin-bazunu-back-in-the-good-books-with-outstanding-bolton-display/

### q315568 — Who will Aston Martin announce as Lance Stroll's teammate for the 2027 Formula One season?

**HOLD — exact scope forecast retained.** Aston Martin itself must announce its complete 2027 race lineup with Lance Stroll by December 31; a confirmed race-seat contract qualifies, but reserve, test and advisory roles do not. `Aston Martin 2027`, `Lance Stroll teammate`, `Fernando Alonso` and general Aston Martin searches produced no such announcement. Current Spanish GP reports instead concern 2026 starting positions, Stroll's stoppage and Aston Martin's race performance. Those are different actor/action/date facts from a 2027 contract and are not used to infer a teammate. Current Asian Games coverage likewise has no bearing on this seat decision.

**Held distribution:** `{"Fernando Alonso":0.54,"Sergio Perez":0.14,"Yuki Tsunoda":0.10,"Carlos Sainz":0.06,"George Russell":0.04}`. Named sum **0.88**; unnamed-driver residual **0.12**; total **1.00**.

Checked different-action current race source: https://www.aljazeera.com/sports/2026/9/13/f1-leader-antonelli-wins-spanish-grand-prix-as-unlucky-norris-misses-out

## Review totals, residuals and execution controls

- **HOLD: 12** — q216881, q440552, q816232, q873349, q518392, q425800, q574553, q297571, q564365, q173061, q540490, q315568.
- **PROPOSED UPDATE: 3** — q753240, q447470, q158157.
- **15 total = 12 HOLD + 3 PROPOSED UPDATE; unique qids: 15; duplicate qids: 0; unreviewed qids: 0.** The reviewed ID set exactly matches the fifteen-qid scope. No previously resolved athletics, Manchester derby, Spanish GP or other out-of-scope question was added.
- All twelve HOLD maps reproduce the opening scope exactly. Every proposed update has five or fewer specific positive finite branches; every named sum is at most 1.00 and each named sum plus its separately described residual equals exactly 1.00. No forbidden placeholder outcome was introduced.
- Resolution discipline: no Emmy or UEFA host result was inferred from absent official reporting or metadata. Inter Miami–Cruz Azul remains a future Cup match despite its participants now being reported; the Madrid race is evidence for Baku probabilities, not Baku's classification; Ireland's availability news is not a completed Ireland–Israel match.
- Current Asian Games reports were checked as future-context material. Completed Women's Asia Cup reporting and future Asian Games scheduling do not belong to any of these exact fifteen target criteria and were not converted into a new active qid or unrelated forecast adjustment. Male/female javelin and newly completed 200m titles were likewise not mechanically blended into today's scope.
- No forecast submission, clock call, MCP news search, external news search, subagent, protected market edit, immutable-baseline edit, prior-day review/prediction edit, transport-ledger edit or scope edit was performed. Only this September 13 review artifact was written.
