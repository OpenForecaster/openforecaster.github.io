# July 8 independent near-term review

## Scope, evidence cutoff, and authoritative-state audit

Reviewed only **q107473, q279946, q902592, q666563, q446236, q66613, q442417**, with evidence cutoff **2026-07-08**. Read their exact current `market.csv` resolution criteria. **q213487 and q76066 are `is_resolved=True` in the current market and were completely excluded from searches and submissions.** Merged every `predictions/*.json` snapshot latest-per-qid through July 8 rather than using stale `market.my_prediction`: the three revised priors below came from July 7; the four retained forecasts came from June 24. The July 8 prediction file was rechecked immediately before submissions and again afterwards.

Null-safe `python -I` indexing of `/agent/workspace/articles/2026/07/08/articles.jsonl` gave **3,012 nonempty records / 2,746 eligible / 261 future-`date_publish` exclusions / 5 additional visible-July-9-plus metadata-or-URL timestamp exclusions / 0 null-dated / 0 invalid**. Eligible publication dates were: **2,391 July 8; 299 July 7; 10 July 6; 12 July 5; 10 July 4; 7 July 3; 7 July 2; 10 July 1**. Scoped keyword/context searches in the eligible set found no relevant NFL, Jo Yong Won, or Noul report. The apparent Al Jazeera `pro-palestine` hits concerned ADHD, not the required university investigation. The relevant local SK Hynix report was the July 8 Straits Times bookbuild story, not a final price. Local Bavi/PAGASA/Reuters climate coverage supplied no achieved mainland provincial total or mainland landfall. `news-priority-2026-07-08.json` was used only as triage: its Smithsonian, Hynix-bond, Bavi-climate, and Kim-commemoration leads were nonqualifying.

**Outcome: 7 active qids reviewed; 3 material revisions accepted once; 4 deliberate no-ops; 8 MCP searches; 0 failed submissions; 0 duplicate active-qid submissions.** Every accepted call contained one qid, at most five genuine finite outcomes, and probability sum <=1. Open-field/void residuals were retained without invented no-event outcomes. No age-only calls, `next_day`, or authoritative-file edits.

## Accepted revisions — exact priors, payloads, literal API returns, evidence, triggers

### q279946 — actual proceeds, not bookbuild or valuation

Prior from July 7 (sum **.970**, residual **.030**):
```json
{"SK Hynix":0.77,"Alibaba Group":0.2}
```
Exact accepted payload (sum **.970**, residual **.030**):
```json
{"question_id":"279946","outcomes":{"SK Hynix":0.63,"Alibaba Group":0.34}}
```
Literal API return: `Prediction recorded for question 279946: {'SK Hynix': 0.63, 'Alibaba Group': 0.34}`.

**Reason:** A valid July 8 Reuters report says books were covered multiple times and would close at 4 p.m. US Eastern, with final pricing still scheduled Thursday after the Korean close; large orders do not themselves announce a final price/share sale: https://www.thestar.com.my/tech/tech-news/2026/07/08/sk-hynix-to-close-28-billion-adr-bookbuild-on-wednesday-after-oversubscription-source-says . Valid Yonhap reporting at **2026-07-08 19:58** says the stock was down about **9%** from the SEC reference ADR price of **KRW242,500**, versus the offering's approximately **$28bn** reference value: https://www.yna.co.kr/view/AKR20260708015851009 . Thus a mechanical 9% reduction implies about **$25.48bn**, only narrowly above Alibaba's $25bn; the approximate reference-price decline needed to fall to $25bn is **10.7%**. Strong subscription supports completion and reduces discount risk, but the much narrower proceeds cushion lowers SK Hynix materially rather than treating oversubscription as resolution.

**Trigger:** Update only on by-cutoff-valid issuer/reputable reporting of actual ADR pricing and share sales (or a later cutoff-valid report available in the next review), comparing proceeds to $25bn. An actual price above that threshold with announced sales qualifies SK Hynix; final proceeds at/below it favor Alibaba. No visible July 9 pricing information was used here.

### q446236 — achieved Zhejiang evacuation versus Fujian orders

Prior from July 7 (sum **.895**, residual **.105**):
```json
{"Fujian":0.425,"Zhejiang":0.35,"Guangdong":0.105,"Hainan":0.01,"Guangxi":0.005}
```
Exact accepted payload (sum **.932**, residual **.068**):
```json
{"question_id":"446236","outcomes":{"Zhejiang":0.5,"Fujian":0.37,"Guangdong":0.055,"Hainan":0.005,"Guangxi":0.002}}
```
Literal API return: `Prediction recorded for question 446236: {'Zhejiang': 0.5, 'Fujian': 0.37, 'Guangdong': 0.055, 'Hainan': 0.005, 'Guangxi': 0.002}`.

**Reason:** Zhejiang maritime authorities had **actually assisted more than 3,000 people off remote islands by 08:00 July 8**, alongside 52 suspended ferry routes; this is an achieved authority-attributed count, not a planned transfer: https://www.ecns.cn/cns-wire/2026-07-08/detail-ihfhemcv3613009.shtml and the fuller China News/CE.cn account http://www.ce.cn/xwzx/shgj/gdxw/202607/t20260708_3076046.shtml . Wenzhou/Zhoushan/Taizhou subset reports corroborate completed evacuations but were **not added together**, because they overlap the provincial maritime count. Fujian's July 8 fisheries report still described readiness and enforcement rather than an achieved total: https://fj.cri.cn/20260708/cc303c26-3b09-ea21-4c96-942f574924af.html . Zhejiang therefore takes a modest lead while retaining substantial probability for larger forthcoming Fujian transfers and all open provinces in the residual.

**Trigger:** Retain pending authority-reported achieved provincial totals through July 11. A qualifying Fujian aggregate exceeding Zhejiang's reported count would reverse the lead; orders, vessel movements without people counts, and overlapping city/island subtotals do not.

### q66613 — first mainland center crossing, not a forecast

Prior from July 7 (sum **.900**, residual **.100**):
```json
{"Fujian":0.43,"Zhejiang":0.4,"Guangdong":0.055,"Hainan":0.01,"Guangxi":0.005}
```
Exact accepted payload (sum **.887**, residual **.113**):
```json
{"question_id":"66613","outcomes":{"Zhejiang":0.42,"Fujian":0.415,"Guangdong":0.045,"Hainan":0.005,"Guangxi":0.002}}
```
Literal API return: `Prediction recorded for question 66613: {'Zhejiang': 0.42, 'Fujian': 0.415, 'Guangdong': 0.045, 'Hainan': 0.005, 'Guangxi': 0.002}`.

**Reason:** The newest July 8 official forecast reporting broadens/specifies the possible mainland landfall coast as **Fuqing, Fujian through Wenling, Zhejiang on Saturday night**, with Level-IV responses in both provinces: https://www.globaltimes.cn/page/202607/1365496.shtml (Xinhua). The Central Meteorological Observatory account retains both the Taiwan-then-Zhejiang/Fujian-border branch and a **direct Zhejiang** branch: https://www.chinanews.com.cn/sh/2026/07-08/10654986.shtml . Taiwan's CWA likewise reports the border-area path while stressing uncertainty; Vietnam's NCHMF retains a Fujian forecast: https://dtinews.dantri.com.vn/vietnam-today/super-typhoon-bavi-may-change-course-hit-china-this-weekend-20260708093053978.htm . The expanded northern range/direct-Zhejiang branch narrowly favors Zhejiang, but the border uncertainty keeps Fujian almost equal. **No Bavi mainland-China landfall has occurred in qualifying evidence.**

**Trigger:** Resolve/update on an NMC/major-news report that Bavi's center actually crossed a mainland province's coastline, using only the first crossing. Further track forecasts can adjust probabilities but cannot resolve; the .113 residual preserves other-province/void risk.

## Deliberate no-ops — exact retained forecasts and triggers

- **q107473** — retain `{"University College London":0.82,"University of Leicester":0.055,"King's College London":0.035,"Queen Mary University of London":0.025,"London School of Economics and Political Science":0.02}`, sum **.955**, residual **.045**. **Trigger:** only the exact nationwide Al Jazeera/Liberty Investigates comparative FOI reporting naming the university with most October 2023–November 2025 pro-Palestine disciplinary investigations. The exact July 8 search returned no articles; local FOI/Gaza items were unrelated. University-specific assertions or sanctions without the required nationwide comparison do not qualify.
- **q902592** — retain `{"Todd Boehly-led group":0.38,"Aditya Mittal and Wyc Grousbeck-led group":0.30,"Vinod Khosla-led group":0.15}`, sum **.83**, residual **.17**. **Trigger:** official NFL announcement or reliable contemporaneous reporting that NFL owners have formally approved a purchasing group in the 2026 Seahawks sale. Exact/local archive searches supplied no transaction lead or approval; bidder interest, negotiations, or sale agreement alone would not qualify.
- **q666563** — retain `{"Liu Haixing":0.42,"Cai Qi":0.20,"Wang Yi":0.14,"Wang Wentao":0.07,"Wang Yajun":0.04}`, sum **.87**, residual **.13**. **Trigger:** Reuters-reported KCNA identification of the named Chinese official holding talks with Jo Yong Won in Pyongyang during **July 1–15 inclusive**. Search found KCNA/Pyongyang Times reporting of Wang Yajun's **June 30** embassy reception and associated round-table activity, outside the required window, not a July qualifying meeting. It is insufficient for a material revision: http://www.pyongyangtimes.com.kp/blog?blogid=6a45fc2016df1d059c4cb81a&page=politics .
- **q442417** — retain `{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}`, sum **.91**, residual **.09**. **Trigger:** an NMC official report, or reliable coverage quoting it, of **Noul's** center crossing mainland China. The four search chunks concerned Bavi/Maysak rather than Noul, and no local Noul item qualified. No Bavi evidence was transferred to Noul and no synthetic no-landfall outcome was added.

## Exact MCP search/date/failure audit — 8 calls total

Every call used `to_date=2026-07-08` and `max_results=10`; future-looking content returned despite that cap was independently rejected when it visibly carried July 9+ dispatch/URL timestamps.

1. **q107473**, `from_date=2026-07-01`: `site:aljazeera.com "Liberty Investigates" UK university FOI freedom of information students disciplinary investigations pro-Palestine October 2023 November 2025 most University College London Leicester King's College Queen Mary LSE` — **0 articles**.
2. **q279946**, `from_date=2026-07-08`: `SK Hynix US IPO ADR final pricing price range final offer proceeds July 8 2026 July 9 pricing 177.9 million ADS Nasdaq Reuters Bloomberg` — **4 chunks**. Used valid July 8 Straits Times/Maeil bookbuild facts only. Rejected Yonhap `AKR20260709024851009` and `AEN20260709001200320` because their visible dispatch text/timestamps are July 9; in particular, no actual July 9 pricing details leaked into the forecast.
3. **q902592**, `from_date=2026-07-01`: `Seattle Seahawks sale formally approved NFL owners July 8 2026 approval ownership group Todd Boehly Aditya Mittal Wyc Grousbeck Vinod Khosla bidder` — **0 articles**.
4. **q666563**, `from_date=2026-07-01`: `"Jo Yong Won" OR "Jo Yong-won" China official talks Pyongyang July 2026 KCNA Reuters Liu Haixing Cai Qi Wang Yi Wang Wentao Wang Yajun` — **6 chunks**. Only June 30 embassy/reception material and general China–DPRK coverage; no qualifying July official talks.
5. **q66613**, `from_date=2026-07-08`: `Super Typhoon Bavi July 8 2026 latest official National Meteorological Center track forecast first mainland China landfall Zhejiang Fujian province Saturday July 11` — **8 chunks**. Official Fuqing–Wenling/border/direct-Zhejiang forecasts; no actual mainland landfall.
6. **q446236**, `from_date=2026-07-08`: `Typhoon Bavi July 8 2026 China province evacuated relocations completed people evacuated authorities Zhejiang Fujian Guangdong achieved totals 巴威 浙江 福建 转移 撤离 人数` — **10 chunks**. Achieved Zhejiang maritime count and corroborating subsets; Fujian readiness without achieved total.
7. **q442417**, `from_date=2026-07-01`: `Typhoon Noul July 8 2026 China National Meteorological Centre official track mainland China landfall Guangdong Hainan Fujian Zhejiang Guangxi 红霞 台风` — **4 chunks**, none concerning Noul.
8. **q279946 Korean follow-up**, `from_date=2026-07-08`: `SK하이닉스 ADR 공모가 수요예측 청약 마감 7월 8일 Bloomberg 7배 공모 물량 177.9 million final price 확정 9일 2026` — **6 chunks**. Used valid July 8 Yonhap `AKR20260708015851009`, Reuters/The Star, and Maeil reports. Excluded visibly July 9 Yonhap `AKR20260709024851009`, NewsPim `20260709000081`, and WowTV `A202607090180` even where metadata said July 8. Valid reports still said pricing was future; no final pricing/proceeds was accepted.

**Dupe audit:** An initial early inspection found no July 8 file, but the mandatory immediate pre-submit recheck found a newly created `/agent/workspace/predictions/2026-07-08.json` containing six out-of-scope records (`24813, 524604, 873349, 883794, 216881, 440552`), **zero** records for every active qid, and zero for the two resolved exclusions. After the three accepted calls, a final read shows nine records, exactly one each for `279946`, `446236`, and `66613`, still zero for all no-op and resolved qids. All six unrelated records were untouched.

**Completed: 7 reviewed; 3 revisions; 4 no-ops; 8 searches; 0 submission failures; 0 duplicates.**
