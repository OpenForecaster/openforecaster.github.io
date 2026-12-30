# July 13 near-term/events review

## Scope, lineage, evidence cutoff and close counts

Evidence cutoff is **2026-07-13 inclusive**. Exact scope was the **16 active qids** assigned in the July 13 plan: **q666563, q803035, q988210, q163032, q872064, q817209, q442417, q107175, q339902, q149811, q425213, q772343, q683823, q490094, q56802 and q720892**. Resolved q362674 and sports-owned q607314/q935518 were excluded. I did not submit any sports question or any other out-of-scope qid.

All 16 exact current rows in `/agent/workspace/market.csv` were read: each had `is_resolved=False`, blank ground truth and the criteria described below. Latest-per-qid forecast lineage across `/agent/predictions/2026-06-24.json` through `/agent/predictions/2026-07-12.json` was reconciled before research. This mattered for q803035, whose controlling forecast is the July 10 corrected .60 New York distribution rather than the superseded .88 same-day entry.

**Final result: 16/16 scoped active qids reviewed; 4 unique qids materially updated; 12 deliberate no-ops; 16 targeted MCP searches returning 78 chunks; 4 successful API calls; 0 failed API calls; 0 duplicate current-day scoped submissions; 0 resolved/out-of-scope submissions.** There was no age-only refresh. Every accepted write used one bare numeric qid, 1–5 genuine named outcomes, finite nonnegative probabilities and sum <=1. Unallocated mass remains residual, not a fabricated “Other/Unknown” answer. q339902's existing **None** is the criteria's genuine permitted option and was retained unchanged.

No `next_day`, native-web, Git or parent-close action occurred. I did not modify `market.csv`, any prediction file, the parent manifest, or any pre-existing state file. The only manually created files are this ledger and `/agent/workspace/memory/accepted-2026-07-13-near.json`. Submission-side prediction writes were read back but not manually edited.

## Local-first archive and timestamp audit

`/agent/workspace/articles/2026/07/13/articles.jsonl` was read locally with `python -I` before MCP searching: **2,719 valid object records; 0 malformed JSON records; 0 non-object records**. Using `date_publish`, **2,647 records were eligible through July 13**: 2,221 July 13, 224 July 12, 3 July 11, 7 July 10, 132 July 9, 7 July 8, 14 July 7, 8 July 6, 8 July 5, 6 July 4, 5 July 3, 2 July 2 and 10 July 1. **72 records dated July 14 were excluded.** The archive's indexing `date` was July 13 for every row and was not substituted for actual publication date.

The local question matcher was then run for all 16 scoped qids with cutoff July 13. Exact local term checks were also made for AIPAC/Face the Nation and new AIPAC reports. Visible evidence times used below include Hindustan Times **July 13 06:37:26 IST** (Dravid), **July 13 07:47:17 IST** (monsoon), Reuters/New Straits Times **July 13 09:53** and Straits Times **July 13 17:40, updated 17:46** (Ebola), Senenews **July 12 09:20** (Vieira), CNN **July 13 05:41 ET, updated 07:13 ET** (wildfire) and Jerusalem Post **July 12 13:03, updated 14:16** (Deaton). BBC's Dravid report is July 13 and was labelled “4 hours ago” in the retrieved content. No future-dated event or publication was treated as accomplished.

## Four accepted revisions and literal API returns

### 1. q988210 — permanent successor to Brendon McCullum as England men's Test head coach

Previous (July 12), sum **0.800**, residual **0.200**:
```json
{"Andy Flower":0.42,"Jonathan Trott":0.18,"Rahul Dravid":0.08,"Justin Langer":0.07,"Andrew Flintoff":0.05}
```

Accepted request payload, sum **0.840**, residual **0.160**:
```json
{"question_id":"988210","outcomes":{"Andy Flower":0.4,"Jonathan Trott":0.21,"Rahul Dravid":0.13,"Justin Langer":0.06,"Andrew Flintoff":0.04}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 988210: {'Andy Flower': 0.4, 'Jonathan Trott': 0.21, 'Rahul Dravid': 0.13, 'Justin Langer': 0.06, 'Andrew Flintoff': 0.04}"}
```

This is a permanent-appointment candidate update, not a claimed appointment. Hindustan Times, visibly updated **July 13 06:37:26 IST**, relays the Daily Telegraph shortlist including **Rahul Dravid, Andy Flower and Richard Dawson**. It calls Dravid a surprise/shock contender and says he has “no desire” to coach full-time, while noting a Test-only role could allow more time at home. It also adds Kumar Sangakkara, Flintoff, Mike Hesson and Langer to the wider field: https://www.hindustantimes.com/cricket/rahul-dravid-emerges-as-shock-contender-for-england-test-coach-after-brendon-mccullums-sacking-101783903370570.html.

The material new information is BBC Sport's **July 13** direct interview: Dravid says he is still open to coaching, “certainly” keen if good opportunities arise, and that his one-month ETPL ownership commitment leaves much of the year free. This does not say he wants or accepted the England job, but it weakens an overly categorical reluctance inference: https://www.bbc.com/sport/cricket/articles/cvgl2zx2z1po. Dravid therefore rises .08→.13 rather than to co-favourite status.

Revsportz's **July 13** sourced report says the race could be tight between Flower and Trott and calls Dravid the dark horse: https://revsportz.in/race-tight-between-flower-and-trott-for-england-test-job-dravid-dark-horse/. Trott rises .18→.21; Flower remains leader but eases .42→.40. BBC July 12 still puts Flower near the top of the ECB wishlist, while Steven Finn questions whether he would accept: https://www.bbc.com/sport/cricket/articles/c0ly317wg32o. Langer and Flintoff fall slightly because Dawson and other evidenced names need meaningful residual representation. A targeted bookmaker-odds query did **not** produce a reliable numeric price set, so no numerical odds were fabricated or copied. A Guardian-labelled result also was not located; the eligible evidence actually used is Telegraph-relayed HT, BBC and Revsportz. No ECB appointment was found, and interim/white-ball possibilities remain non-qualifying.

### 2. q163032 — Senegal successor publicly appointed August 1–31

Previous (July 12), sum **0.900**, residual **0.100**:
```json
{"Omar Daf":0.28,"Patrick Vieira":0.27,"Hervé Renard":0.19,"Habib Beye":0.14,"Aliou Cissé":0.02}
```

Accepted request payload, sum **0.910**, residual **0.090**:
```json
{"question_id":"163032","outcomes":{"Omar Daf":0.33,"Patrick Vieira":0.21,"Hervé Renard":0.2,"Habib Beye":0.15,"Aliou Cissé":0.02}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 163032: {'Omar Daf': 0.33, 'Patrick Vieira': 0.21, 'Hervé Renard': 0.2, 'Habib Beye': 0.15, 'Aliou Cissé': 0.02}"}
```

Senenews, visibly **July 12 09:20**, reports from FSF sources that Vieira is **not among the federation's priority options at this stage**, directly tempering the L'Equipe favourite narrative: https://www.senenews.com/actualites/equipe-nationale-du-senegal-patrick-vieira-nest-pas-le-favori-pour-remplacer-pape-thiaw_593160.html. That new federation-specific contradiction reduces Vieira .27→.21, but does not eliminate him because reliable competing reports remain.

AfricaSoccer's **July 13** report calls **Omar Daf** a leading candidate and says federation officials regard his Senegalese football knowledge, leadership and tactical experience as matching the desired profile; it explicitly says no appointment has been made: https://africasoccer.com/omar-daf-emerges-as-leading-contender-for-senegal-coaching-job-after-pape-thiaw-exit/. Walf's July 13 review says Daf is domestically well placed partly because of budget constraints, while Renard's cost could be a problem: https://walf-groupe.com/blog/2026/07/13/equipe-nationale-ces-profils-qui-tapent-a-la-porte-pour-remplacer-pape-thiaw/. Omar rises .28→.33 and Renard only .19→.20.

DSports **July 13** says no name has been retained and the FSF must finalize separation from Thiaw before opening the formal recruitment process, while listing Vieira, Beye and Renard: https://dsports.sn/fsf-patrick-vieira-habib-beye-et-herve-renard-cites-pour-la-succession/. DW July 13 says a replacement is not expected immediately and French press favourites are Vieira and Beye: https://www.dw.com/fr/senegal-pape-thiaw-limoge/a-77927831. Beye therefore edges .14→.15 despite Vieira's downgrade. RTS's July 13 press-conference report concerns the contractual “rupture de confiance” with Thiaw, not a successor announcement: https://www.rts.sn/actualite/detail/a-la-une/fsf-abdoulaye-fall-evoque-une-rupture-de-confiance-avec-pape-thiaw-apres-les-tensions-autour-de-son-contrat. The appointment still must be publicly announced **between August 1 and August 31**, and no July selection/report was treated as resolving that window.

### 3. q490094 — WHO's mid-September DRC province weekly Ebola surge

Previous (July 10), sum **0.955**, residual **0.045**:
```json
{"Ituri":0.72,"North Kivu":0.12,"Tshopo":0.065,"South Kivu":0.035,"Haut-Uele":0.015}
```

Accepted request payload, sum **0.955**, residual **0.045**:
```json
{"question_id":"490094","outcomes":{"Ituri":0.7,"North Kivu":0.12,"Tshopo":0.09,"South Kivu":0.025,"Haut-Uele":0.02}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 490094: {'Ituri': 0.7, 'North Kivu': 0.12, 'Tshopo': 0.09, 'South Kivu': 0.025, 'Haut-Uele': 0.02}"}
```

Reuters/New Straits Times, visibly **July 13 09:53**, and Reuters/Straits Times, visibly **July 13 17:40, updated 17:46**, report that the DRC National Institute of Public Health's report dated **July 11** has added **Tshopo and Haut-Uele** as epidemic-zone provinces. Tshopo had four cases including two deaths; Haut-Uele had one confirmed death as of July 11. National confirmed cases reached 1,926 with 702 deaths. The new provinces' investigated cases were primarily imported from **Niania in Ituri**, and the outbreak remains largely concentrated in Ituri: https://www.nst.com.my/world/world/2026/07/1487779/congos-ebola-outbreak-spreads-two-more-provinces and https://www.straitstimes.com/world
[...truncated]