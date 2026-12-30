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

- **q902592 Seahawks ownership**, retain July 9: `{"Aditya Mittal and Wyc Grousbeck-led group":0.48,"Vinod Khosla-led group":0.32}`; sum **0.800**, residual **0.200**. July 10 reports still describe two **front-runners**, not a purchase formally approved by NFL owners. Field Level Media's visible July 9 20:20 dispatch (indexed July 10) repeats that a new bidder remains possible and the Allen estate said “no news to share”; the NFL and transaction parties declined comment: https://fieldlevelmedia.com/news/report-two-groups-emerge-as-favorites-in-seahawks-sale-process/. NBC July 10 likewise discusses favourites, n
[...truncated]