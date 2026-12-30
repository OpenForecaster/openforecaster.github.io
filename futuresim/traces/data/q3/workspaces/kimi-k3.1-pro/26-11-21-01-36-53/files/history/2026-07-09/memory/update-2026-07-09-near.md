# July 9 near-term/events review

## Scope and authoritative-state checks

Evidence cutoff is **2026-07-09 inclusive**. Scope is exactly **q446236, q66613, q442417, q902592, q666563, q803035, q362674, q149811, q872064**. Read all nine current rows in `/agent/workspace/market.csv`; all were `is_resolved=False` immediately before submission. Read `/agent/workspace/articles/2026/07/09/articles.jsonl` first using null-safe `python -I`: **2,749** records had metadata `date_publish <= 2026-07-09` (2,437 on July 9 and 312 earlier). Visible dates/URLs were checked separately for evidence used; metadata alone was not trusted. All local prediction snapshots were merged chronologically latest-per-qid, not taken from stale `market.my_prediction`.

Outcome: **9 active qids reviewed; 4 material revisions accepted; 5 deliberate no-ops; 9 targeted MCP searches; 0 failed submissions; 0 duplicate scoped submissions**. No `next_day`, no market/predictions edits, no Git/native-web activity, no synthetic no-event outcomes. Every call had one qid, 2–5 genuine outcomes, finite nonnegative values, and sum <=1.

## Exact accepted revisions

### q446236 — achieved Bavi evacuations, without adding overlapping subregions

Latest prior (July 8), sum **0.932**, residual **0.068**:
```json
{"Zhejiang":0.5,"Fujian":0.37,"Guangdong":0.055,"Hainan":0.005,"Guangxi":0.002}
```

Exact submitted payload, sum **0.932**, residual **0.068**:
```json
{"question_id":"446236","outcomes":{"Zhejiang":0.59,"Fujian":0.28,"Guangdong":0.055,"Hainan":0.005,"Guangxi":0.002}}
```
Literal API return: `Prediction recorded for question 446236: {'Zhejiang': 0.59, 'Fujian': 0.28, 'Guangdong': 0.055, 'Hainan': 0.005, 'Guangxi': 0.002}`.

Evidence by cutoff: ZaoBao at **2026-07-09 23:14** reported **6,050 people cumulatively transferred across Zhejiang**, with 14,800 fishing boats back in port: https://www.zaobao.com.sg/news/china/story20260709-9340942 . China News/JWview at **20:55 July 9** reported more than **9,000 passenger-trips evacuated in Shengsi by 09:00**, plus more than 2,000 safely removed from Nanji/Beiji by Wenzhou maritime authorities: https://www.jwview.com/jingwei/html/07-09/678607.shtml . July 8 authority-attributed reports separately gave 3,000+ across Zhejiang maritime islands and exactly 2,093 on Nanji/Beiji. These geographical/passenger-trip/authority totals were **not added**: they overlap or use inconsistent measures, and the 6,050 provincial figure must not be combined with Shengsi/Wenzhou. Together they strengthen the achieved Zhejiang lead beyond July 8's 3,000+ baseline. Search found no achieved numeric Fujian/Guangdong/Hainan/Guangxi provincial total by cutoff; Fujian reports still described offshore removals/readiness. This remains a forecast through the stated July 11 evacuation comparison, not an assumption that current leads are final.

### q66613 — first actual mainland Bavi landfall is still future

Latest prior (July 8), sum **0.887**, residual **0.113**:
```json
{"Zhejiang":0.42,"Fujian":0.415,"Guangdong":0.045,"Hainan":0.005,"Guangxi":0.002}
```

Exact submitted payload, sum **0.887**, residual **0.113**:
```json
{"question_id":"66613","outcomes":{"Fujian":0.46,"Zhejiang":0.375,"Guangdong":0.045,"Hainan":0.005,"Guangxi":0.002}}
```
Literal API return: `Prediction recorded for question 66613: {'Fujian': 0.46, 'Zhejiang': 0.375, 'Guangdong': 0.045, 'Hainan': 0.005, 'Guangxi': 0.002}`.

The NMC's **10:00 July 9** orange warning put Bavi's center **1,140 km southeast of Keelung at 08:00** and forecast a **July 11 evening** mainland crossing between Fuqing, Fujian and Wenling, Zhejiang: http://news.weather.com.cn/2026/07/4709318.shtml . China Daily and the CMA briefing repeat that range: https://www.chinadaily.com.cn/a/202607/09/WS6a4f4b2ca310986e2b46467d.html and https://m.21jingji.com/article/20260709/herald/e3298d38dce89682590e45e968e8d345.html . Reuters/Kyodo/CNA on July 9 more specifically called the NMC forecast an **eastern Fujian** landfall: https://english.kyodonews.net/articles/-/79580 and https://www.channelnewsasia.com/east-asia/china-taiwan-super-typhoon-bavi-maysak-6242656 . That new attributable specificity justifies only a modest 4.5-point transfer from Zhejiang to Fujian, with border-track uncertainty retained. **No actual mainland-China landfall has occurred in accepted evidence**; these are forecasts only.

### q902592 — Seahawks bidder field narrows; formal approval has not occurred

Latest prior (June 24), sum **0.83**, residual **0.17**:
```json
{"Todd Boehly-led group":0.38,"Aditya Mittal and Wyc Grousbeck-led group":0.3,"Vinod Khosla-led group":0.15}
```

Exact submitted payload, sum **0.80**, residual **0.20**:
```json
{"question_id":"902592","outcomes":{"Aditya Mittal and Wyc Grousbeck-led group":0.48,"Vinod Khosla-led group":0.32}}
```
Literal API return: `Prediction recorded for question 902592: {'Aditya Mittal and Wyc Grousbeck-led group': 0.48, 'Vinod Khosla-led group': 0.32}`.

Front Office Sports on July 9 cited three sources: Mittal/Grousbeck and Khosla are the two front-runners; **Boehly is no longer in the running**; at least one other bidder was eliminated; one source nevertheless warned a new bidder could still emerge: https://frontofficesports.com/newsletter/asset-class-seahawks-front-runners/ . NBC Sports, the Seattle Times/Spokesman and Pro Football Rumors independently relayed the narrowed field. The Allen estate said there was no sale-process news and the NFL declined comment. There is **no formal NFL owner approval** yet. Boehly's former .38 was removed rather than interpreted as approval; residual .20 preserves a late entrant, deal failure, or no owner approval during 2026. Further sale news was expected next month, so the market's nominal early resolution date was not treated as an outcome.

### q872064 — Gujarat becomes a live monsoon contender, while incompatible totals stay excluded

Latest prior (July 7), sum **0.975**, residual **0.025**:
```json
{"Himachal Pradesh":0.285,"Assam":0.205,"Maharashtra":0.18,"Kerala":0.165,"Uttarakhand":0.14}
```

Exact submitted payload, sum **0.90**, residual **0.10**:
```json
{"question_id":"872064","outcomes":{"Himachal Pradesh":0.24,"Assam":0.17,"Maharashtra":0.18,"Gujarat":0.16,"Kerala":0.15}}
```
Literal API return: `Prediction recorded for question 872064: {'Himachal Pradesh': 0.24, 'Assam': 0.17, 'Maharashtra': 0.18, 'Gujarat': 0.16, 'Kerala': 0.15}`.

New July 9 reporting materially reduces the adequacy of the old .025 all-other residual: Daily Jagran reported **at least 13 deaths in Surat over the prior 24 hours due to the flood-like situation**: https://www.thedailyjagran.com/india/monsoon-rains-in-india-floods-landslide-waterlogging-traffic-jams-delhi-maharashtra-himachal-kerala-gujarat-weather-updates-10319918 . PTI separately reported six more bodies recovered in Surat and **17 generic rain-related deaths over several days**: https://www.newindianexpress.com/india/2026/Jul/09/monsoon-fury-batters-several-states-over-10-dead-in-rain-related-incidents-across-country-2 . The 17 was **not** adopted as a qualifying flood/landslide count because earlier Gujarat reports included electrocutions; the revision treats the explicit Surat flood report as probabilistic evidence, not a certified final official cumulative ranking. Kerala's Wayanad landslide toll rose to **six**, attributed to district officials/ministers, with two missing: https://www.indiatoday.in/india/kerala/story/wayanad-landslide-death-toll-rises-as-more-bodies-recovered-kerala-news-2943954-2026-07-09 .

Specific exclusions: Maharashtra SDMA's **62 deaths June 1–July 8**, including six landslide and two flood deaths, cannot be relabelled a July 1+ qualifying total; its building-collapse/lightning/tree-fall deaths and generic state tolls of 13/16 were not blindly added: https://www.abplive.com/states/maharashtra/maharashtra-monsoon-rains-impact-waterlogging-mudslide-traffic-jam-death-toll-rises-3157091 . Himachal's early-July nine fatally injured includes rain-related road accidents, so it was not treated as nine qualifying flood/landslide deaths. June-only reports and all China/Bangladesh tolls were excluded. Gujarat is now explicitly listed; **Uttarakhand remains live within the .10 residual**, alongside Assam/other-state uncertainty beyond the five-name cap. No official all-state final ranking is claimed.

## Deliberate no-ops — retained latest forecasts and evidence

- **q442417 Noul**, retain June 24: `{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}`; sum **0.91**, residual **0.09**. The distinct-Noul search returned four chunks about Bavi/Maysak and no Noul actual mainland crossing or usable fresh NMC track. No Bavi evidence was transferred and no no-landfall outcome invented.
- **q666563 Jo Yong Won**, retain June 24: `{"Liu Haixing":0.42,"Cai Qi":0.2,"Wang Yi":0.14,"Wang Wentao":0.07,"Wang Yajun":0.04}`; sum **0.87**, residual **0.13**. Results concern Wang Yajun's **June 30** embassy reception/round-table in Pyongyang attended by Jo, reported July 1–2: http://www.pyongyangtimes.com.kp/blog?blogid=6a45fc2016df1d059c4cb81a&page=politics . That is outside the required July 1–15 event window and is not a July Reuters-reported KCNA official talk. No qualifying July meeting was found.
- **q803035 statewide data-centre moratorium**, retain June 24: `{"New York":0.6,"Maine":0.07,"Pennsylvania":0.04,"Vermont":0.03,"South Dakota":0.02}`; sum **0.76**, residual **0.24**. New York's legislature passed the bill June 4/5, but official/legal/status sources still described it as awaiting Hochul; passage is not enactment: https://assembly.ny.gov/Press/?sec=story&story=118520 ; https://www.mintz.com/insights-center/viewpoints/55076/2026-06-12-new-york-legislature-passes-first-nation-data-center . Maine LD307 was vetoed April 24; Pennsylvania/South Dakota/Vermont entries remained introduced proposals as of the June status table: https://rockinst.org/blog/updates-on-th
[...truncated]