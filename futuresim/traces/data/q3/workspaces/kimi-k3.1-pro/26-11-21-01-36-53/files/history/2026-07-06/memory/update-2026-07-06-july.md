# July 6 independent near-term review

## Scope, records, and filtering

Reviewed only **q76066, q754639, q263626, q213487, q107473, q279946, q902592, q666563, q446236, q66613, q442417**, cutoff **2026-07-06**. Read the current exact titles/criteria/settings in `/agent/workspace/market.csv`, merged all **12** prediction JSON snapshots latest-per-qid through July 5, and used `/agent/workspace/memory/update-2026-07-05-july.md`. Scoped entries in `/agent/workspace/memory/news-priority-2026-07-06.json` were checked: its SK Hynix lead was material; the Farage/Restore Britain and Maysak entries did not satisfy their respective Bavi/Noul or dual-resignation gates. No parent/sports qid was acted on.

Null-safe `python -I` parsing of `/agent/workspace/articles/2026/07/06/articles.jsonl` required string `date_publish[:10] <= 2026-07-06`: **2,971 total, 2,731 eligible, 240 future-dated excluded, 0 null-dated**. Eligible dates: 2,360 July 6; 282 July 5; 54 July 3; 14 July 4; 11 July 2; 10 July 1. Also rejected visibly later material returned despite date caps, notably the **July 7 03:00** Taipei Times/LTN item in Bavi search 3 and **July 7 06:45** Straits Times item in search 8. Neither contributed evidence.

**Outcome: 5 material revisions accepted once (q76066, q213487, q279946, q446236, q66613); 6 deliberate no-ops; 8 MCP searches; 0 failed submissions; 0 duplicates.** No age-only updates, native web, `next_day`, Git, or edits to market/prediction files. Every accepted call had one qid, real nonempty outcomes, <=5 outcomes, finite nonnegative values, and sum <=1.

## Accepted revisions: exact prior, new, and API return

### q76066 — Moldova successor: candidate update only

Criterion: the first successor **elected by Parliament**, not an acting PM, nominee, or consultation.

Prior (latest July 4 record; sum **.855**):
```json
{"Vasile Tofan":0.42,"Dumitru Alaiba":0.15,"Igor Grosu":0.18,"Cristina Gherasimov":0.07,"Andrei Spînu":0.035}
```
Exact accepted payload (new sum **.855**):
```json
{"question_id":"76066","outcomes":{"Vasile Tofan":0.34,"Dumitru Alaiba":0.15,"Igor Grosu":0.26,"Cristina Gherasimov":0.07,"Andrei Spînu":0.035}}
```
Actual API return: `Prediction recorded for question 76066: {'Vasile Tofan': 0.34, 'Dumitru Alaiba': 0.15, 'Igor Grosu': 0.26, 'Cristina Gherasimov': 0.07, 'Andrei Spînu': 0.035}`.

**Evidence:** **Cotidianul, July 6 11:15**, quotes PAS leader Igor Grosu confirming that PAS discussed insider and outsider profiles Saturday and will present its candidate this week. On himself taking the premiership, he called majority-party leadership a democratic practice and said PAS would consider that request, while refusing names: https://cotidianul.md/34107/va-fi-igor-grosu-noul-premier-liderul-pas-refuza-sa-dea-un-nume-dar-anunta-ca-in-aceasta-saptamana-va-fi-prezentat-candidatul/ . **Noi.md, July 6 09:53**, corroborates that direct, non-exclusionary response: https://noi.md/md/politica/igor-grosu-intrebat-daca-se-va-lasa-convins-sa-devina-premier-discutam-in-partid . Eight points move from outsider Tofan to Grosu; other candidates and .145 open-field/nonresolution residual are unchanged. Tofan remains favorite.

This is not Sandu's nominee or a parliamentary result. **TVR Moldova, July 6 09:12**, says Sandu expects consultations sometime this week but did not know the day and expressly refused every name, including Tofan: https://tvrmoldova.md/article/c735f5d862201a54/maia-sandu-consultarile-pentru-desemnarea-unui-premier-incep-in-aceasta-saptamana.html . A同年 **Unimedia blogger claim for Adrian Băluțel** remains unconfirmed by PAS and was not promoted to an official candidate: https://unimedia.info/ro/news/cbc561657dc7586e/blogger-adrian-balutel-este-candidatul-pas-la-moment-pentru-functia-de-premier.html .

### q213487 — Dugan initial principal penalty

Prior (July 5 accepted; sum **.99**):
```json
{"Probation":0.58,"Imprisonment":0.37,"Fine":0.025,"Home detention":0.015}
```
Exact accepted payload (new sum **.99**):
```json
{"question_id":"213487","outcomes":{"Probation":0.30,"Imprisonment":0.65,"Fine":0.025,"Home detention":0.015}}
```
Actual API return: `Prediction recorded for question 213487: {'Probation': 0.3, 'Imprisonment': 0.65, 'Fine': 0.025, 'Home detention': 0.015}`.

**New material filing detail:** **Spectrum News 1, July 6 13:41 ET**, reports prosecutors requested **15–21 months under the federal guidelines**; defense requested time served. July 8 remains a future hearing, not an imposed sentence: https://spectrumnews1.com/wi/milwaukee/news/2026/07/06/judge-hannah-dugan-sentencing-scheduled-for-wednesday . This supplies a specific custody range absent from yesterday's report. A guideline prison range and prosecution request materially raise imprisonment, but judicial variance/departure and mitigation keep probation at .30 rather than zero. The initial court-imposed principal penalty remains the only qualifying resolution; later appeal/resentencing is irrelevant.

### q279946 — Foreign-firm record US IPO as of July 10

Prior (July 4 actual record; sum **.97**):
```json
{"SK Hynix":0.58,"Alibaba Group":0.39}
```
Exact accepted payload (new sum **.97**):
```json
{"question_id":"279946","outcomes":{"SK Hynix":0.70,"Alibaba Group":0.27}}
```
Actual API return: `Prediction recorded for question 279946: {'SK Hynix': 0.7, 'Alibaba Group': 0.27}`.

**Actual new offer terms:** **Reuters/Straits Times, July 6**, reports launch of an approximately **US$28bn** offer of 17.79m new common shares, **10 ADRs per common share**, bookbuilding/roadshow, and final pricing still due July 9: https://www.straitstimes.com/business/companies-markets/chip-giant-sk-hynix-to-launch-36-billion-us-listing-to-ride-global-ai-wave . **Korea Times/Yonhap, July 6 21:48**, reports a revised **KRW43.14tn / US$28.14bn ceiling**, 17.79m shares (~2.5%), with exact proceeds confirmed only after bookbuilding: https://www.koreatimes.co.kr/business/companies/20260706/sk-hynix-lowers-nasdaq-adr-offering-to-28-bil . **Türkiye Today, July 6**, gives conforming SEC terms: **177.9m ADSs**, each one-tenth of a common share, reference **$158.14/ADS**, ticker SKHY, and final price still underwriter/Seoul-price dependent: https://turkiyetoday.com/business/s-koreas-sk-hynix-targets-worlds-2nd-largest-ipo-raising-28b-on-nasdaq-3223353 .

The feasible 10:1 ratio resolves the prior count ambiguity: 17.79m common shares = 177.9m ADSs. Reference proceeds around $28.1bn have a ~12.5% buffer over Alibaba's $25bn, but a >10% pricing/market haircut could erase it. Launch and concrete filings increase SK Hynix to .70; .27 remains with incumbent Alibaba because final price/proceeds are unset, and .03 execution/other risk is retained. This is not treated as already resolved.

### q446236 — Largest Bavi-preparatory provincial evacuation by July 11

Prior (July 5 accepted; sum **.895**):
```json
{"Fujian":0.38,"Zhejiang":0.32,"Guangdong":0.165,"Hainan":0.02,"Guangxi":0.01}
```
Exact accepted payload (new sum **.895**):
```json
{"question_id":"446236","outcomes":{"Zhejiang":0.37,"Fujian":0.34,"Guangdong":0.16,"Hainan":0.015,"Guangxi":0.01}}
```
Actual API return: `Prediction recorded for question 446236: {'Zhejiang': 0.37, 'Fujian': 0.34, 'Guangdong': 0.16, 'Hainan': 0.015, 'Guangxi': 0.01}`.

### q66613 — Bavi's first July mainland-China landfall

Prior (July 5 accepted; sum **.91**):
```json
{"Zhejiang":0.40,"Fujian":0.39,"Guangdong":0.075,"Hainan":0.03,"Guangxi":0.015}
```
Exact accepted payload (new sum **.91**):
```json
{"question_id":"66613","outcomes":{"Zhejiang":0.46,"Fujian":0.33,"Guangdong":0.075,"Hainan":0.03,"Guangxi":0.015}}
```
Actual API return: `Prediction recorded for question 66613: {'Zhejiang': 0.46, 'Fujian': 0.33, 'Guangdong': 0.075, 'Hainan': 0.03, 'Guangxi': 0.015}`.

**Shared but separately applied Bavi evidence:** **China Weather, July 6 17:59**, citing the Central Meteorological Observatory, gives two tracks: (1) landfall/skim northern Taiwan July 10 night–11 day, then landfall near the **Zhejiang–Fujian border July 11 night–12 morning**; or (2) turn north east of Taiwan and **directly landfall on Zhejiang's coast**: http://e.src.weather.com.cn/news/2026/07/4705721.shtml . **CWA/CNA, July 6 17:58/18:22**, says the highest-probability route passes through **northeastern Taiwan waters toward China**, with direct Taiwan landfall less likely: https://www.cna.com.tw/news/ahel/202607060266.aspx . Zhejiang therefore appears in both principal branches, while Fujian is concentrated in the western/border branch.

For q446236, **China Weather/Zhejiang Meteorological Observatory, July 6 14:33**, expects Bavi impacts in Zhejiang July 10–12: http://news.weather.com.cn/2026/07/4705272.shtml ; **Ningde/Fjsen, July 6 11:03**, expects impacts to Fujian's Ningde sea area from July 9: http://nd.fjsen.com/2026/07/06/content_32213671.htm . These support preparations in both provinces, with a modest Zhejiang advantage. **No official province-level Bavi evacuation totals existed**, so the .105 residual remains for others/no comparable qualifying count.

For q66613, six points shift Fujian→Zhejiang. The .09 residual still covers other real provinces and no-qualifying-July-landfall/void risk. Actual July 6 landfall on **Rota/US Pacific islands** is not mainland China; Taiwan would not qualify either. No NMC mainland-landfall report exists yet. Do not confuse the explicit July 11 evacuation cutoff with the separate July conditional-landfall criterion.

## No-ops (latest authoritative forecasts retained)

- **q754639** — retain `{"Rupert Lowe":0.39,"Jeremy Corbyn":0.31,"Zarah Sultana":0.055,"Nigel Farage":0.025,"Ed Davey":0.015}`, sum **.795**. Exact gate remains both Commons-resignation and resulting-byelection-candidacy plans announced July 1–9 and corroborated by BBC/Guardian/Al Jazeera. **BBC, July 6**, describes Farage standards inquiries and possible suspension/recall, not either voluntary announcement: https://www.bbc.com/news/articles/c1kyygjvz7go
[...truncated]