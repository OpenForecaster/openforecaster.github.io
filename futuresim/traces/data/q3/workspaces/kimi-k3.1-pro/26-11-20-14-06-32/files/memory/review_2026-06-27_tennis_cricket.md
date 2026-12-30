# Tennis/cricket review — simulated 2026-06-27

Scope: exactly **985440, 846335, 742225, 258607, 799550, 562262, 131869**. Read current `market.csv` records, including resolution criteria, before submission. Used **12/18 date-capped news searches**; local discovery was restricted to `date_publish <= 2026-06-27`. No later results were used, no day was advanced, and `market.csv` / `predictions/` were not modified.

## Submission outcome

- **Exact accepted qids: 258607, 799550, 562262** (one successful `submit_forecasts` call each).
- Unchanged/no call: **985440, 846335, 742225, 131869**.
- No tool errors. Every submitted distribution has at most five concrete allowed outcomes and sum <=1.0.

## Wimbledon: draw, seedings, schedule, fitness

The June 26 draw remains the operative draw. Sky's full men's draw and Roland-Garros' timestamped analysis give projected QFs Sinner (1)–Medvedev (8), Auger-Aliassime (3)–Djokovic (7), de Minaur (5)–Shelton (4), Fritz (6)–Zverev (2). Sinner and Djokovic remain in the top half; Zverev/Fritz/Shelton are in the bottom half. Women's projected QFs remain Sabalenka–Andreeva, Pegula–Gauff, Svitolina–Swiatek and Anisimova–Rybakina. Serena is in Swiatek's third quarter and opens against Maya Joint.

- June 26 draw sources: https://www.skysports.com/tennis/news/32498/13557566/wimbledon-2026-mens-draw-schedule-results-including-jack-draper-jannik-sinner-and-novak-djokovic ; https://www.rolandgarros.com/en-us/article/wimbledon-2026-draw-swiatek-serena-sinner-zverev-djokovic
- Reuters/Straits Times, June 27, published Monday's opening order: Sinner–Kecmanovic opens Centre Court, followed by Sabalenka–Kostovic and Wu–Djokovic; Medvedev–Cilic and Andreeva–Linette are on Court 1; Auger-Aliassime–Shevchenko and Korpatsch–Gauff are on Court 2. This is the **June 29 opening round**, not a semifinal schedule or result. https://www.straitstimes.com/sport/tennis/top-seeds-sinner-sabalenka-headline-wimbledons-opening-day
- The schedule search still verified only that both men's semifinals are on Friday July 10. No searched source supplied the first/second semifinal order. Therefore the existing top-half weighting plus bottom-half schedule residual for 985440 remains appropriate. https://apnews.com/article/wimbledon-tennis-guide-9a029e3751badaa72ba221c6ed179e1a
- Reuters and AP, June 27: Sinner said his tests were good and that he had increased gym/court workloads after his Paris physical collapse. He is happy with the work but acknowledges match tension cannot be simulated. This is mildly positive, not proof of match durability and not enough to lift already-high shares after yesterday's positive-practice evidence. https://www.straitstimes.com/sport/tennis/sinner-says-he-feels-better-before-wimbledon-after-french-open-heat-woes ; https://apnews.com/article/wimbledon-jannik-sinner-22a60f4595e613eeec78712763ca483e
- The Standard reports Raducanu shortened Saturday practice following an existing shin concern, but she remains scheduled against Ruzic and no withdrawal was announced. This does not materially change Sabalenka's title probability. https://www.standard.co.uk/sport/tennis/wimbledon-order-of-play-day-1-schedule-live-scores-results-raducanu-sinner-b1287863.html
- Reuters/Sports Illustrated/ESPN June 26–27 continue to price the same women's hierarchy: Sabalenka favorite, with Rybakina, Swiatek, Andreeva and Gauff next. The supporting form cautions are unchanged: Sabalenka's deciding-set collapses, Rybakina's 1–2 grass season/four losses in six, Swiatek's zero grass wins, Andreeva's Bad Homburg opener loss and Gauff's lack of grass confidence. https://www.si.com/betting/2026-womens-wimbledon-odds-and-prediction-aryna-sabalenka-elena-rybakina-and-iga-swiatek-top-odds-list-01kw4q75eqs1 ; https://www.espn.com/tennis/story/_/id/49176272/wimbledon-contenders-rankings-sinner-gauff-sabalenka-swiatek ; https://www.straitstimes.com/sport/tennis/gauff-wary-of-grass-record-as-wimbledon-begins

### 985440 — first men's finalist: UNCHANGED

`{"Jannik Sinner":0.59,"Novak Djokovic":0.18,"Felix Auger-Aliassime":0.055,"Daniil Medvedev":0.025,"Alexander Zverev":0.04}` (sum 0.89).

No official semifinal order or material new fitness/draw change. Opening-day scheduling does not determine which semifinal finishes first; Sinner's improved self-report does not justify another increase after yesterday's draw-based update.

### 742225 — men's champion: UNCHANGED

`{"Jannik Sinner":0.58,"Alexander Zverev":0.12,"Novak Djokovic":0.11,"Taylor Fritz":0.06,"Ben Shelton":0.04}` (sum 0.91).

Same draw and seeded route as yesterday. Sinner remains favorite with fitness uncertainty; Djokovic remains in his half, while Zverev/Fritz remain opposed in the other half. No new withdrawal or competitive result warrants redistribution.

### 846335 — women's champion: UNCHANGED

`{"Aryna Sabalenka":0.23,"Elena Rybakina":0.19,"Iga Swiatek":0.15,"Mirra Andreeva":0.11,"Coco Gauff":0.08}` (sum 0.76).

Current odds and form reports broadly validate the existing ordering. Raducanu's practice issue is only a minor potential path effect, Serena has played no singles yet, and none of the listed leaders withdrew or produced a new competitive result.

## Women's T20 World Cup: June 27 completed results, standings and performers

Group A has not changed since yesterday: Australia **4–0, 8 pts, NRR +4.724**; India **3–1, 6 pts, +2.268**; South Africa **3–1, 6 pts, +0.734**; Bangladesh **2–2, 4 pts**. Australia–India and South Africa–Bangladesh remain future June 28 fixtures.

Group B/2 is now decided:

- Ireland beat West Indies by six wickets: WI 128–7, Ireland 129–4 in 18.1 overs; Orla Prendergast made 63 off 44. WI's qualification then depended on England beating New Zealand. https://www.bbc.com/sport/cricket/articles/cx2vd5xgd51o
- England subsequently beat New Zealand by **nine wickets**: NZ 163–6, England 164–1 in 17.2 overs. England finish **5–0 and top**; **West Indies qualify second and New Zealand are eliminated**. Sky's final report and the Independent confirm WI advance. https://www.bbc.co.uk/sport/cricket/articles/c3vy1e0l774o ; https://www.skysports.com/cricket/news/12123/13558290/ireland-secure-shock-win-for-first-ever-womens-t20-world-cup-victory-but-west-indies-still-progress-to-semi-finals ; https://www.independent.co.uk/sport/cricket/england-charlotte-edwards-india-south-africa-new-zealand-b3004367.html
- Danni Wyatt-Hodge made **89 not out off 53**, lifting her tally from the previously verified 193 to **282**. BBC and ICC's report state she now has the most runs in a single Women's T20 World Cup; the prior record shown in that report was Beth Mooney's 259. This is actual new Player-of-the-Tournament evidence, not merely England having qualified earlier. https://supersport.com/cricket/news/bf1c5a73-d22a-4f03-92f0-104f2a0d2ce5/champions-crushed-england-s-unbeaten-surge-knocks-nz-out
- Sree/Shree Charani remained the bowling leader on **12 wickets** in the latest available table, four clear of Ecclestone, Matthews, Alleyne and Fatima Sana. India played no June 27 match, so there is no new performance to reduce her share. Prior batting table: Mandhana 167, Shafali 145; Brits' June 25 century is already priced. https://khelnow.com/cricket/points-table-most-runs-wickets-match-23-womens-t20-world-cup-202606
- England's raw powerplay-bowling numbers remain a caveat (BBC: eighth-best economy), and WI looked weak against Ireland. These support only a modest England rise and low WI title probability, rather than treating England's unbeaten group run as decisive.

### 258607 — Women's T20 champion: OLD -> NEW, ACCEPTED

Old: `{"Australia":0.55,"England":0.23,"South Africa":0.10,"India":0.09,"New Zealand":0.03}` (sum 1.00).

New: `{"Australia":0.55,"England":0.25,"South Africa":0.10,"India":0.09,"West Indies":0.01}` (sum 1.00).

Rationale: New Zealand's explicit 0.03 is impossible after confirmed elimination and is replaced by actual semifinalist West Indies. England gains 0.02 after its fifth straight win and dominant chase; WI receives only 0.01 because it qualified despite losing to Ireland. Australia, India and South Africa are deliberately left unchanged before Sunday's decisive fixtures.

Tool outcome: **accepted** — `Prediction recorded for question 258607: {'Australia': 0.55, 'England': 0.25, 'South Africa': 0.1, 'India': 0.09, 'West Indies': 0.01}`.

### 799550 — Player of the Tournament: OLD -> NEW, ACCEPTED

Old: `{"Sree Charani":0.20,"Danni Wyatt-Hodge":0.15,"Shafali Verma":0.12,"Tazmin Brits":0.10,"Smriti Mandhana":0.07}` (sum 0.64).

New: `{"Sree Charani":0.20,"Danni Wyatt-Hodge":0.25,"Shafali Verma":0.12,"Tazmin Brits":0.10,"Smriti Mandhana":0.07}` (sum 0.74).

Rationale: Wyatt-Hodge's new 89 not out, 282-run single-edition record and England's 5–0 group campaign materially strengthen her tournament-wide case. The 0.10 raise remains measured because the official award depends on the whole event/knockouts; Charani and the other listed candidates had no new negative performance today. This is not based on an individual match award.

Tool outcome: **accepted** — `Prediction recorded for question 799550: {'Sree Charani': 0.2, 'Danni Wyatt-Hodge': 0.25, 'Shafali Verma': 0.12, 'Tazmin Brits': 0.1, 'Smriti Mandhana': 0.07}`.

## Men's England–India / Ireland evidence and Zimbabwe later-series relevance

There was no new June 27 squad announcement displacing the known England-series composition:

- ECB/ICC, June 22: England's 17-player squad includes Harry Brook (captain), Buttler, Salt, Archer, Rashid and others; Brydon Carse and Jamie Overton remain injured. Series starts July 1 at Chester-le-Street. https://www.ecb.co.uk/news/4525017/england-mens-squad-named-for-vitality-it20s-against-india ; https://www.icc-cricket.com/news/england-call-up-uncapped-youngster-for-india-t20i-series
- India's announced T20 squad has Hardik Pandya and Varun Chakravarthy unavailable; Suryansh Shedge replaced injured Nitish Reddy. These were already known and incorporated in the prior. https://www.thehindu.com/sport/cricket/suryansh-shedge-replaces-nitish-reddy-in-indias-squads-for-ireland-and-england-series/article71136798.ece

The actual new evidence is performance: Ireland's **34-run win**, its first over India in any format. India was all out for 148 chasing 183 in seam-helpful Belfast conditions. Samson, Ishan and Iyer failed inside the powerplay, Prasidh Krishna conceded 57, and Abhishek was the only substantial batting contributor. PTI/National Herald's June 27 preview explicitly connects the collapse to Wednesday's England series but says management is unlikely to panic after one loss. https://telanganatoday.com/india-aim-to-level-ireland-t20i-series-after-shock-defeat ; https://www.nationalheraldindia.com/cricket/ireland-t20i-shreyas-iyers-india-hope-beat-batting-blues-after-shock-defeat ; https://www.icc-cricket.com/news/ireland-notch-historic-win-against-india-in-first-t20i

Source discrepancy noted rather than smoothed over: ICC/AP and AFP/HT score Abhishek **49 off 20**, while Sportstar/TOI/The National call it a 20-ball or 19-ball **50**. The exact disputed run does not resolve or materially alter either future-market forecast; the verified fact is his dominant top-order contribution amid a team collapse. ICC scorecard/report is preferred here over secondary discrepancies.

### 562262 — England–India July series winner: OLD -> NEW, ACCEPTED

Old: `{"India":0.54,"England":0.43}` (sum 0.97).

New: `{"India":0.51,"England":0.46}` (sum 0.97).

Rationale: a modest three-point adjustment reflects India's failure to adapt to helpful away seam conditions immediately before five matches in England, with known key-player absences still applicable. India remains the slight favorite as defending champion with its established senior core; one upset is not treated as dispositive and no fresh lineup change was invented. The 0.03 residual remains outside the two named countries.

Tool outcome: **accepted** — `Prediction recorded for question 562262: {'India': 0.51, 'England': 0.46}`.

### 131869 — India's first fifty in July Zimbabwe T20I series: UNCHANGED

`{"Abhishek Sharma":0.37,"Vaibhav Sooryavanshi":0.19,"Ishan Kishan":0.16,"Shreyas Iyer":0.09,"Sanju Samson":0.06}` (sum 0.87).

The Ireland innings is outside the Zimbabwe-series resolution window and cannot itself resolve this qid. Abhishek's strong innings supports yesterday's increase, already accepted. Sooryavanshi's benching drove yesterday's 0.29->0.19 reduction; June 27 PTI reporting expects the senior top order to remain intact again Sunday, while Ashwin's view that the incumbents should be persisted with is commentary, not a selection announcement. No Zimbabwe-specific XI or sufficiently new lineup evidence justifies a further change after only one day.
