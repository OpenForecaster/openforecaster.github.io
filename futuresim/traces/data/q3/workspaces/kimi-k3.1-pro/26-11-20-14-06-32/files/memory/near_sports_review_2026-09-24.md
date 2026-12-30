# Near-sports review — 2026-09-24

**Research proposals only. No PROPOSED UPDATE is an accepted forecast until parent verification; nothing was submitted.**

## Baseline, freshness and duplicate-control check

- Exactly the five scoped questions were reviewed once. Each starting distribution was checked against the corresponding full `forecast` in `/agent/workspace/memory/pre_transition_2026-09-24.json`; all five matched the scope exactly. The September 23 near-sports report was checked before assigning any new credit.
- The only article corpus used was `/agent/workspace/articles/2026/09/24/articles.jsonl`. Its 3,701 records all have stored crawl field `date = 2026-09-24`: 2,771 have `date_publish = 2026-09-24`, 889 have earlier eligible publication dates, and 41 have post-cutoff publication dates. The 41 records with `date_publish > 2026-09-24` were excluded, leaving 3,660 eligible records.
- Bounded content and alias searches explicitly used `local_search.py --crawl-date 2026-09-24 --max-date 2026-09-24`. Complete stored `content` bodies, rather than titles, descriptions or search excerpts, were checked for every article cited below.
- Fresh September 24 opening-practice evidence is new relative to September 23, when Baku practice was still ahead. The completed Kosovo match is new relative to September 23's prospective coverage. Reuters and AFP reports of that one practice session receive one evidence credit, not two; multiple Irish Times accounts of Kosovo receive one match-result credit. Hindustan Times canonical/AMP cricket copies are one item.
- All cited articles have both stored `date = 2026-09-24` and stored `date_publish = 2026-09-24`. No older first-appearance/late-discovery exception is claimed. In particular, the Al Jazeera Ireland–Israel explainer with September 24 in its URL has stored `date_publish = 2026-09-20` and was not treated as fresh. URLs below are the stored canonical non-AMP publisher routes without queries or fragments.

### q540490 — HOLD

**Proposed full distribution:** `{"Rohit Sharma": 0.36, "Virat Kohli": 0.27}`

Named sum **0.630**; implicit residual **1.000 - 0.630 = 0.370**. No probability changes.

**Current source checked in full:**

- Hindustan Times, “‘Lot of things to learn from experienced players’: Jayasuriya backs Rohit-Virat to play 2027 ODI World Cup.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
  https://www.hindustantimes.com/cricket/lot-of-things-to-learn-from-experienced-players-jayasuriya-backs-rohit-virat-to-play-2027-odi-world-cup-101790254468947.html

The quoted speaker is former Sri Lanka cricketer Sanath Jayasuriya, not Rohit Sharma, Virat Kohli or another Indian player making a statement about himself. Jayasuriya says senior players provide a useful mix for future Indian World Cups. That third-party endorsement neither says the **2027 men's ODI World Cup will be the player's last for India** nor supplies a qualifying declaration dated between **September 1 and September 20, 2026, inclusive**. The body’s recitation of earlier Test and T20I retirements is format history, not the required declaration about the 2027 ODI tournament.

Additional bounded searches covered `Rohit Sharma`/`Rohit`, `Virat Kohli`/`Kohli`, `2027 World Cup`, retirement wording, `last World Cup`, `final World Cup`, `my last World Cup`, and `my final World Cup`, including broader wording not limited to the two listed players. The other current 2027 World Cup hits concern Australia's Mitch Marsh and South Africa's David Miller, not an Indian cricketer. No qualifying quote or separately verifiable late discovery was identified in this eligible crawl. That bounded negative does **not** establish worldwide absence or a “no declaration” resolution after the window's close; the two accepted probabilities and residual therefore remain intact.

### q447470 — PROPOSED UPDATE

**Proposed full distribution:** `{"Andrea Kimi Antonelli": 0.50, "Max Verstappen": 0.135, "George Russell": 0.13, "Lando Norris": 0.12, "Charles Leclerc": 0.07}`

**Full delta from the frozen opening map:** Andrea Kimi Antonelli **0.530 → 0.500 (-0.030)**; Max Verstappen **0.120 → 0.135 (+0.015)**; George Russell **0.100 → 0.130 (+0.030)**; Lando Norris **0.140 → 0.120 (-0.020)**; Charles Leclerc **0.065 → 0.070 (+0.005)**. Increases total **0.050**, decreases total **0.050**. Named sum remains **0.955**, so implicit residual remains **1.000 - 0.955 = 0.045**, unchanged. This is a research proposal, not an accepted forecast.

**Current primary sources checked in full:**

1. Reuters via Straits Times, “Russell tops opening Azerbaijan practice, car trouble sidelines Antonelli.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.straitstimes.com/sport/formula-one/russell-tops-opening-azerbaijan-practice-car-trouble-sidelines-antonelli
2. AFP via Arab News, “Russell on top in Baku practice after problems for Antonelli, Norris.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.arabnews.com/sport/russell-on-top-in-baku-practice-after-problems-for-antonelli-norris-3002926

Both bodies concern the same **Thursday, September 24 opening practice for the 2026 Azerbaijan Grand Prix at Baku**, the exact target race, not another circuit, season or series. Russell set the fastest lap, **1:45.387**. Verstappen was second, **0.400 seconds** behind, and Leclerc third. Antonelli stopped with a hydraulic failure and ended fifth after only nine laps, although he had led the times before stopping. Norris had car problems, also spent substantial time in the garage and finished 14th; AFP reports 14 laps.

The adjustment is deliberately modest because this is only FP1, not qualifying or a race classification. Antonelli remains the clear listed favourite at 0.500, with his pre-stoppage pace limiting the penalty. AFP also reports that Russell's fastest effort benefited from a tow from Fernando Alonso, another reason not to extrapolate aggressively from the timesheet. Hamilton's fourth place and Piastri's sixth remain represented within an unchanged implicit residual rather than mechanically creating standalone branches from one practice session. There is no qualifying report or official FIA race result in the eligible current crawl, and no winner is inferred.

### q173061 — HOLD

**Proposed full distribution:** `{"Spain": 0.38, "England": 0.36, "Draw": 0.24}`

Named sum **0.980**; implicit residual **1.000 - 0.980 = 0.020**. No probability changes.

**Current sources checked in full:**

1. Reuters via Straits Times, “England should play to strengths instead of copying Spain's template, says Gordon.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.straitstimes.com/sport/football/england-should-play-to-strengths-instead-of-copying-spains-template-says-gordon
2. AFP via Straits Times, “Thomas Tuchel seeks tonic to England World Cup ‘scar’ in Spain showdown.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.straitstimes.com/sport/football/thomas-tuchel-seeks-tonic-to-england-world-cup-scar-in-spain-showdown

The AFP body identifies Spain's visit to **Wembley on September 26**, while Reuters describes the same upcoming Saturday Nations League fixture. The question's title and criteria instead specify the **September 19, 2026 England–Spain match at Wembley**. The numerically explicit September 26 preview and the stated September 19 target remain an unresolved event-identity conflict; the later fixture is not silently substituted for the earlier one.

Tuchel's comments, Gordon's tactical observations, squad availability and past World Cup results are prospective preview material, not UEFA or contemporaneous full-time reporting of the September 19 target. They receive no probability credit and do not establish Spain, England or Draw for either date. The frozen map and its residual stay unchanged.

### q315568 — HOLD

**Proposed full distribution:** `{"Fernando Alonso": 0.54, "Sergio Perez": 0.14, "Yuki Tsunoda": 0.1, "Carlos Sainz": 0.06, "George Russell": 0.04}`

Named sum **0.880**; implicit residual **1.000 - 0.880 = 0.120**. No probability changes.

**Current sources checked in full:**

1. Reuters via Straits Times, “Max Verstappen rules out 24 Hours of Le Mans in 2027.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.straitstimes.com/sport/formula-one/max-verstappen-rules-out-24-hours-of-le-mans-in-2027
2. Reuters via Straits Times, “Haas to decide 2027 driver line-up within couple of weeks.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.straitstimes.com/sport/formula-one/haas-to-decide-2027-driver-line-up-within-couple-of-weeks

The first body identifies Alonso as a current Aston Martin driver and discusses possible future endurance racing. That is not an Aston Martin announcement of a **2027 Formula One race-seat contract alongside Lance Stroll**. The second body explicitly concerns **Haas**, which has not made its own decision; Ocon, Camara, Fornaroli, Hirakawa, Doohan and Bearman are discussed in that team's context. It supplies neither Aston Martin's first official complete-lineup announcement nor corroboration of Stroll's teammate, so it cannot add or promote a candidate for this question.

Bounded searches also covered `Aston Martin`, `Aston`, `Stroll`, `Alonso`, `2027`, `teammate`, `race seat`, and broader driver-lineup wording. They did not locate the required Aston Martin race-seat announcement or sufficient race-seat contract evidence. That is a bounded-evidence HOLD, not a claim of worldwide absence or an unbounded “no announcement” event. Reserve/test possibilities, endurance interest, another team's lineup and current-driver status all remain outside the qualifying event, and the accepted residual is preserved.

### q158157 — PROPOSED UPDATE

**Proposed full distribution:** `{"Republic of Ireland": 0.39, "Israel": 0.31, "Draw": 0.30}`

**Full delta from the frozen opening map:** Republic of Ireland **0.420 → 0.390 (-0.030)**; Israel **0.300 → 0.310 (+0.010)**; Draw **0.280 → 0.300 (+0.020)**. Net change **-0.030 + 0.010 + 0.020 = 0.000**. Named sum remains **1.000**; residual was **1.000 - 1.000 = 0.000** and remains **0.000**. This is a research proposal, not an accepted forecast.

**Current primary sources checked in full:**

1. Irish Times, “Republic of Ireland overwhelmed by Kosovo in nightmare start to Nations League campaign.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.irishtimes.com/sport/soccer/2026/09/24/republic-of-ireland-overwhelmed-by-kosovo-in-nightmare-start-to-nations-league-campaign/
2. Irish Times, “Ireland squad will fulfil Israel fixtures and ‘represent our country’, says Dara O’Shea.” Stored `date: 2026-09-24`; stored `date_publish: 2026-09-24`.  
   https://www.irishtimes.com/sport/soccer/2026/09/24/ireland-squad-will-fulfil-israel-fixtures-and-represent-our-country-says-dara-oshea/

The completed football body reports **Kosovo 1–0 Republic of Ireland**, with Vedat Muriqi scoring in the 83rd minute. Kosovo had **22 shots and eight on target**, compared with Ireland's **three shots on target**; it describes Ireland as lacking energy and defensive solidity. The same full report states that Ireland next travel to Hungary to face Israel on Sunday and that Israel lost **3–1 away to Austria**, after Israel had equalised before Sayed Abu Farhi was sent off. These actual September 24 results are new sporting-form evidence, not renarrated political pressure. Ireland's poor chance creation and territorial performance justify the modest downgrade; because Israel also lost and suffered a dismissal, only 0.010 moves directly to Israel while 0.020 moves to Draw rather than treating the result as a large Israel upgrade.

The second body fixes the exact event identity: Ireland's **first** match against Israel is scheduled for **Sunday, September 27 in Debrecen, Hungary**, and the return is October 4 in northern Serbia. It quotes captain Dara O'Shea confirming that the players will fulfil the fixtures. That supports the fixture distinction but receives no separate result-probability credit. Kosovo remains an adjacent opponent, not a substitute for Israel; neither its 1–0 win nor Austria's 3–1 win is treated as the target score. Political pressure, a proposed protest and the players' meeting are not a withdrawal, cancellation, walkover or completed Ireland–Israel result. No target-match winner is inferred.

## Final source, coverage and external-zero-call audit

- **Decision coverage:** five scoped qids, five sections, one full inline distribution per qid, no duplicate qid review. Three HOLDs preserve the exact opening maps. Two PROPOSED UPDATEs provide every branch delta and residual arithmetic. No missing-outcome or residual placeholder was invented, and no unlisted actor was mechanically promoted.
- **Freshness/source identity:** the two update-driving bodies are current September 24 publications and were read in complete stored form. No update depends on URL dates, metadata resolution dates, post-cutoff material or an older article merely appearing in today's crawl. All nine cited current source URLs and their stored dates are reported in the relevant sections.
- **Duplicate control:** September 23's previews, political context, old driver announcements and third-party cricket comments were not recredited. The Baku change credits one new FP1 session once; the Ireland change credits one new Kosovo result once, with the Israel–Austria comparator contained in that same report. The captain's fixture-confirmation article does not independently increase the adjustment.
- **Bounded absence language:** the cricket and Aston Martin searches did not yield qualifying evidence in this corpus, but neither is represented as an unbounded absence or “no event.” The September 19/26 fixture conflict remains explicit rather than being resolved by assumption.
- **External calls:** `successful_external_search_calls: 0`; `unsuccessful_external_search_calls: 0`; external web/news retrieval: **0**; `next_day` calls: **0**; forecast submissions: **0**. All searching was local against the stated dated article file.
- **Input integrity:** no transcript was read. No immutable file, scope file, market file or forecast overlay was edited or submitted. This review Markdown is the only file written by this research task.
