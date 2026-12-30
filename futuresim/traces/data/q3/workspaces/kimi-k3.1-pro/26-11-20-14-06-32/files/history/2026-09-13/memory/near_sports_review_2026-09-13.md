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

### q297571 — Which club, 
[...truncated]