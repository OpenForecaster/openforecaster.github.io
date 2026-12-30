# July 10 near-term/events review

## Scope, status and authoritative inputs

Evidence cutoff is **2026-07-10 inclusive**. Scope was exactly **q66613, q442417, q902592, q666563, q803035, q362674, q149811, q872064**. The resolved **q446236** was excluded from research actions and submission. I read all eight active scoped rows plus q446236 in the current `/agent/workspace/market.csv`: each scoped row was `is_resolved=False`; q446236 was `is_resolved=True`, truth Zhejiang. Current criteria, not nominal calendar dates alone, governed every decision.

Before searching, I merged all **16** then-existing dated snapshots `/agent/predictions/2026-06-24.json` through `2026-07-09.json` chronologically, latest-per-qid, rather than relying on stale `market.my_prediction`. I also read `/agent/workspace/memory/update-2026-07-09-near.md`. A concurrently created `/agent/predictions/2026-07-10.json` was checked again before submission (one out-of-scope record) and included in the final 17-file reconciliation after submission. No market or prediction file was manually edited.

Local archive `/agent/workspace/articles/2026/07/10/articles.jsonl` was read first with null-safe `python -I`: **2,750** records, zero malformed JSON records, zero non-object records and zero null/missing publication dates. There were **2,661 metadata-eligible** records through July 10: **2,183 July 10, 392 July 9, 86 earlier**. **89 future-metadata records** were excluded: 85 July 11 and one each July 15/18/24/27. Visible timestamps and URLs of evidence used were checked independently; no visibly July 11+ report informed a forecast.

Outcome: **8 active scoped qids reviewed; 3 material revisions accepted; 5 deliberate no-ops; 9 targeted MCP searches; 0 failed submissions; 0 duplicate scoped submissions; 0 resolved/out-of-scope submissions**. Every call had one qid, five genuine named outcomes, finite nonnegative values and sum <=1. Residuals are unallocated probability, not invented no-event answer labels. No `next_day`, Git or native-web activity occurred.

## Exact accepted revisions and literal API returns

### q66613 — NMC's northern track adjustment makes Zhejiang the modest favourite; mainland landfall remains future

Latest prior (July 9), sum **0.887**, residual **0.113**:
```json
{"Fujian":0.46,"Zhejiang":0.375,"Guangdong":0.045,"Hainan":0.005,"Guangxi":0.002}
```

Exact submitted payload, sum **0.920**, residual **0.080**:
```json
{"question_id":"66613","outcomes":{"Zhejiang":0.49,"Fujian":0.4,"Guangdong":0.025,"Hainan":0.003,"Guangxi":0.002}}
```

Literal API return:
```json
{"result":"Prediction recorded for question 66613: {'Zhejiang': 0.49, 'Fujian': 0.4, 'Guangdong': 0.025, 'Hainan': 0.003, 'Guangxi': 0.002}"}
```

The NMC-attributed **July 10 Friday 08:00** position put Bavi about **1,020 km southeast of the Fujian–Zhejiang boundary**, with 42 m/s maximum sustained winds. It forecast northwest motion at 15–20 km/h and a **Saturday night mainland crossing from Xiapu, Fujian to Wenling, Zhejiang**, not an accomplished crossing: https://www.chinadaily.com.cn/a/202607/10/WS6a507c3ca310986e2b46498c.html. Fujian Daily's 11:52 report put the 11:00 center about **970 km southeast** of the provincial boundary and repeated the same Saturday-night range, with 20–25 km/h movement: https://www.toutiao.com/article/7660742260123763200/. The NMC's own 17:52 item retained the **Xiapu-to-Wenling** forecast in its title: http://www.nmc.cn/publish/cms/view/193c7732328c43d5bc675d708db35c3e.html.

This replaces July 9's broader **Fuqing-to-Wenling** range and removes its more southern Fujian end. The range still straddles both provinces, so the revision is a modest flip rather than certainty: Zhejiang +11.5 points, Fujian -6 points, Guangdong -2 points; direct-mainland-track evidence also reduces the no-qualifying-July-landfall/void residual from .113 to .080. China Daily's 21:03 report independently described weakening and the Wenling–Xiapu range: https://www.chinadaily.com.cn/a/202607/10/WS6a50ed9ca310986e2b464ad2.html. **No accepted source reports an actual mainland-China landfall by the cutoff.** Taiwan impacts, Philippine landslides and predictions were not misclassified as mainland landfall. First mainland province only; later crossings do not count.

### q872064 — explicit Surat police flood toll lifts Gujarat, without adding incompatible rain totals

Latest prior (July 9), sum **0.900**, residual **0.100**:
```json
{"Himachal Pradesh":0.24,"Assam":0.17,"Maharashtra":0.18,"Gujarat":0.16,"Kerala":0.15}
```

Exact submitted payload, sum **0.890**, residual **0.110**:
```json
{"question_id":"872064","outcomes":{"Gujarat":0.28,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.15,"Kerala":0.12}}
```

Literal API return:
```json
{"result":"Prediction recorded for question 872064: {'Gujarat': 0.28, 'Himachal Pradesh': 0.19, 'Maharashtra': 0.15, 'Assam': 0.15, 'Kerala': 0.12}"}
```

The Indian Express, visibly updated **July 10 00:39 IST**, cited **Surat city police: at least 21 deaths on Tuesday and Wednesday from the Surat floods**, including 11 bodies recovered on one day; police expected the number could rise: https://indianexpress.com/article/cities/ahmedabad/lost-my-2-sons-21-dead-in-surat-floods-police-say-toll-likely-to-rise-10779594/. This is a much stronger qualifying July flood lower bound than the previous flood-like-situation report. It was **not added** to the separate 17-generic-rain-deaths count, and the city/district total was not relabelled a complete Gujarat statewide total.

PTI's July 10 19:29 roundup separately says Wayanad's landslide toll rose to **seven**, Arunachal Pradesh's current flood wave reached **seven** after a woman's body was recovered, and reports new flooding/landslides elsewhere: https://www.newindianexpress.com/india/2026/Jul/10/rain-fury-claims-five-more-lives-as-landslides-floods-disrupt-normal-life-across-india. These support continued Kerala/other-state risk but do not justify summing its generic five-rain-deaths headline into a state total. Gujarat rises 12 points but remains only .28 because the resolution compares official **cumulative July 1+ state flood/landslide tolls as of August 5**, not a current Surat-only snapshot.

Specific exclusions: no June deaths, generic nationwide rainfall totals, electrocutions, lightning, tree falls, building/wall/garage collapses, rain-related road accidents, China/Philippines/Bangladesh tolls, or incompatible Maharashtra/Himachal umbrella counts were added to qualifying state totals. **Uttarakhand, Arunachal Pradesh and every unlisted state remain live in the .110 residual.** No official final all-state ranking or resolved outcome is claimed.

### q803035 — new past-tense BGOV enactment report materially raises New York, but official confirmation remains absent

Latest prior (June 24), sum **0.760**, residual **0.240**:
```json
{"New York":0.6,"Maine":0.07,"Pennsylvania":0.04,"Vermont":0.03,"South Dakota":0.02}
```

Exact submitted payload, sum **0.900**, residual **0.100**:
```json
{"question_id":"803035","outcomes":{"New York":0.88,"Maine":0.01,"Pennsylvania":0.005,"Vermont":0.003,"South Dakota":0.002}}
```

Literal API return:
```json
{"result":"Prediction recorded for question 803035: {'New York': 0.88, 'Maine': 0.01, 'Pennsylvania': 0.005, 'Vermont': 0.003, 'South Dakota': 0.002}"}
```

Bloomberg Government's **July 10 09:00 UTC** state-laws OnPoint says, in past tense, **“New York enacted a moratorium on new data center projects last month”**, while separately discussing other state tax/energy measures: https://news.bgov.com/bloomberg-government-news/bgov-onpoint-data-center-privacy-ai-rules-lead-new-state-laws. This is new, reliable contemporaneous enactment reporting, not merely a candidate advertisement or local restriction, so New York's former .60 is materially too low if that status statement is accurate.

The probability is deliberately **not 1.0**. A targeted follow-up found the June 12 legal description of A11560/S10642 as a targeted one-year statewide DEC permitting moratorium for new large data centres (>=20 MW), but still awaiting Hochul then: https://www.gtlaw.com/en/insights/2026/6/new-york-legislature-passes-data-center-moratorium-bill-awaits-governors-approval. The Assembly's June 5 announcement likewise describes legislative passage, not signature: https://assembly.ny.gov/Press/?sec=story&story=118520. The Verge on June 5 quoted the governor's office saying she would review the bill: https://www.theverge.com/policy/944041/new-york-data-center-moratorium. **No dated official Hochul signature/imposition announcement was located in the nine-call search budget.** The accepted .88 relies on BGOV's newest explicit enacted-status report while retaining uncertainty for loose wording, lack of official corroboration, scope/effective-date mismatch, or an earlier different state. Old bill-passage evidence alone was not treated as enactment.

## Deliberate no-ops — latest forecasts retained

- **q442417 Typhoon Noul**, retain June 24: `{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}`; sum **0.910**, residual **0.090**. The targeted search returned seven chunks about Bavi/Maysak and no distinct-Noul current track or actual NMC mainland landfall. No Bavi/Maysak track was transferred to Noul and no no-landfall outcome was invented.

- **q902592 Seahawks ownership**, retain July 9: `{"Aditya Mittal and Wyc Grousbeck-led group":0.48,"Vinod Khosla-led group":0.32}`; sum **0.800**, residual **0.200**. July 10 reports still describe two **front-runners**, not a purchase formally approved by NFL owners. Field Level Media's visible July 9 20:20 dispatch (indexed July 10) repeats that a new bidder remains possible and the Allen estate said “no news to share”; the NFL and transaction parties declined comment: https://fieldlevelmedia.com/news/report-two-groups-emerge-as-favorites-in-seahawks-sale-process/. NBC July 10 likewise discusses favourites, not approval: https://www.nbcsports.com/watch/nfl/profootballtalk/pft-pm/two-groups-emerge-as-favorites-to-purchase-seattle-seahawks. Estate silence is not formal approval, and the expected next-month update is not an approved sale.

- **q666563 Jo Yong Won talks**, retain June 24: `{"Liu Haixing":0.42,"Cai Qi":0.2,"Wang Yi":0.14,"Wang Wentao":0.07,"Wang Yajun":0.04}`; sum **0.870**, residual **0.130**. Six results still concern Wang Yajun's **June 30** embassy reception/round-table attended by Jo, reported July 1–2: http://www.pyongyangtimes.com.kp/blog?blogid=6a45fc2016df1d059c4cb81a&page=politics. That event is outside July 1–15 and is not a Reuters-reported KCNA July official talk. No qualifying July 1–10 meeting was found.

- **q362674 Trump TN-9 endorsement**, retain June 24: `{"Brent Taylor":0.75,"Todd Warner":0.14,"Charlotte Bergmann":0.02,"Jeremy Thompson":0.01,"Kevin Young":0.005}`; sum **0.925**, residual **0.075**. The sole result was Tennessee Lookout July 8 calling Taylor and Todd Warner leaders and describing their Trump-styled campaigns; it reports no Trump endorsement: https://tennesseelookout.com/2026/07/08/what-do-we-have-in-common-traveling-the-250-miles-through-tennessees-house-district-9/. Earlier Jim Jordan support for Taylor remains someone else's endorsement, not Trump's public statement.

- **q149811 European national wildfire emergency**, retain July 8: `{"Portugal":0.48,"France":0.2,"Greece":0.13,"Spain":0.075,"Turkey":0.04}`; sum **0.925**, residual **0.075**. Severe July 10 Spain reporting says at least 12 died in Almeria and that national military assistance was deployed, but officials declaring/responding are **Andalusian regional/local authorities**; Prime Minister Sanchez's condolences and national emergency-unit deployment are not an explicit **national emergency declaration**: https://www.aljazeera.com/news/2026/7/10/wildfires-in-southern-spain-kill-at-least-12 and https://www.irishtimes.com/world/europe/2026/07/10/wildfire-in-southern-spain-leaves-12-dead/. CNN likewise attributes action to Andalusia's regional government: https://www.cnn.com/2026/07/10/europe/wildfires-southern-spain-deaths-intl. Portugal's mainland-wide alert, Greek municipal declarations and Spanish regional operational states were not promoted to the required national declaration.

## Exact search and date audit

All **nine** targeted calls used `max_results=10` and `to_date=2026-07-10`. No additional search was made after reaching the task cap.

1. **q66613**, `from_date=2026-07-09`: `Typhoon Bavi 巴威 National Meteorological Center 中央气象台 July 10 2026 latest actual track forecast first mainland China landfall Saturday July 11 province Fujian Zhejiang 登陆 预计` — **10 chunks**. Used visibly July 10 NMC-attributed offshore positions and Saturday forecasts. No actual landfall report.
2. **q442417**, `from_date=2026-07-01`: `Typhoon Noul 红霞 台风 July 10 2026 National Meteorological Centre 中央气象台 track forecast actual landfall mainland China province Guangdong Hainan Fujian Zhejiang Guangxi` — **7 chunks**, all mismatched storms for Noul; the direct NMC 17:52 Bavi item also corroborated q66613.
3. **q902592**, `from_date=2026-07-09`: `Seattle Seahawks sale formally approved NFL owners approval vote official announcement July 10 2026 Aditya Mittal Wyc Grousbeck Vinod Khosla estate bidding front runners` — **7 chunks**; front-runners only, no owner approval.
4. **q666563**, `from_date=2026-07-01`: `Reuters KCNA "Jo Yong Won" "talks" Pyongyang Chinese official July 2026 Liu Haixing Cai Qi Wang Yi Wang Wentao Wang Yajun July 1 15` — **6 chunks**; June 30 reception only, no qualifying July talks.
5. **q803035**, `from_date=2026-07-01`: `statewide data centre data center construction moratorium signed enacted imposed July 10 2026 Hochul New York Maine Pennsylvania Vermont South Dakota large hyperscale official announcement` — **1 chunk**, the visibly July 10 BGOV enacted-status report that triggered targeted verification.
6. **q362674**, `from_date=2026-07-07`: `Donald Trump endorsed Tennessee Ninth Congressional District Republican primary Brent Taylor Todd Warner July 10 2026 endorsement Truth Social TN-9` — **1 chunk**, no Trump endorsement.
7. **q149811**, `from_date=2026-07-08`: `Europe wildfire national government declares national emergency state of emergency July 10 2026 Spain France Portugal Greece Turkey nationwide wildfire emergency declaration` — **2 chunks**, severe regional Spain response but no national declaration.
8. **q872064**, `from_date=2026-07-09`: `India monsoon floods landslides cumulative death toll since July 1 official state data July 10 2026 Assam Himachal Uttarakhand Maharashtra Kerala Gujarat Surat Wayanad flood landslide deaths` — **10 chunks**. Used explicit official flood/landslide components only; excluded incompatible dates/causes/countries as detailed above.
9. **q803035 follow-up**, `from_date=2026-06-01`: `New York enacted statewide moratorium new hyperscale data center projects June 2026 Governor Hochul signed law official Senate Assembly S5700 A4046 effective data centers moratorium` — **6 chunks**; June proposals/passage plus no located official signature. (The query's illustrative S5700/A4046 terms did not match the operative bill; the returned authoritative sources identify **A11560/S10642**, which is what the ledger uses.)

The tool exposes no separate per-call clock timestamps. Its search-budget counter moved from **1,767 remaining after call 1** to **1,759 after call 9**, consistent with nine calls. Latest visible accepted-report timestamp is **July 10 21:03** (China Daily Bavi); PTI monsoon was 19:29 and NMC's own item 17:52. The Indian Express Surat item has a `/Jul/09/` collection URL but a visibly eligible **Updated July 10 00:39 IST** line; it was not confused with an excluded future report. Field Level Media shows July 9 20:20 despite July 10 indexing and was treated as July 9. A local “School Assembly News Headlines (July 11)” result and all future-metadata records were excluded rather than used by archive date alone.

## Post-submission daily-file and latest-lineage reconciliation

At the final post-call audit, `/agent/predictions/2026-07-10.json` contained **5 total records**: two other-desk records (`490094`, `883794`) plus **exactly three scoped records**, with three unique scoped qids and no q446236. Stored distributions were byte-for-value equivalent to the three accepted payloads above; file mtime was **2026-11-21T05:10:04Z host UTC**, and final match-check time was **2026-11-21T05:10:18Z host UTC**. Host time was used only for reconciliation, never as evidence.

Latest-per-qid lineage across all 17 dated files now resolves to:
- July 10: **q66613, q872064, q803035**, sums **.920, .890, .900**.
- July 9: **q902592**, sum **.800**.
- July 8: **q149811**, sum **.925**.
- June 24: **q442417, q666563, q362674**, sums **.910, .870, .925**.

Every active scoped qid therefore has an effective forecast; no inactive qid was submitted. The two concurrent out-of-scope daily records were left untouched. No parent advance was attempted.
