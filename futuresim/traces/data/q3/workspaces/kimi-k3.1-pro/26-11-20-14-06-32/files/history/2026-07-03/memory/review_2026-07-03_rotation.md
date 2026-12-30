# July 3 rotation review

Cutoff: **2026-07-03**. Scope exactly **177324, 633052, 107473, 279946, 446236, 66613**. All six exact `market.csv` records were checked and had `is_resolved=False`. Read the daily protocol/brief and the latest relevant earlier notes: June 30 immediate (Alexander), July 1 events rotation (Alexander/Cyclospora), June 30 rotation (both Bavi questions), June 29 early-events (university), and June 29 mid-July (foreign-firm IPO). Used **exactly 9 shared `mcp__forecast__search_news` calls**, every one with `to_date=2026-07-03`; local article discovery was also used. No other qid was researched or submitted. No `next_day`, and no market/prediction-file edits.

## Accepted material changes — one submission per qid

### 177324 — Trey Alexander two-way signing, July 1–14 inclusive

Old (`my_prediction` dated 2026-06-30; listed total **0.27**, residual **0.73**):

```json
{"New Orleans Pelicans":0.25,"Denver Nuggets":0.02}
```

New (listed total **0.22**, residual **0.78** for other teams/no qualifying signing):

```json
{"Chicago Bulls":0.12,"New Orleans Pelicans":0.08,"Denver Nuggets":0.02}
```

Accepted call: `question_id=177324`, `outcomes={"Chicago Bulls":0.12,"New Orleans Pelicans":0.08,"Denver Nuggets":0.02}`.

Tool result: **Prediction recorded for question 177324: {'Chicago Bulls': 0.12, 'New Orleans Pelicans': 0.08, 'Denver Nuggets': 0.02}**.

- Exact trigger checked: a **two-way contract** signed during **July 1–14 inclusive**, confirmed by a team announcement or contemporaneous sports reporting. The July 2 report says Alexander **will join Chicago for NBA Summer League** and that he was previously let go by New Orleans, where he had been on a two-way deal. It does **not** report a two-way contract, Exhibit 10 contract, or any NBA signing. [FantasyPros, July 2](https://www.fantasypros.com/nba/news/594633/trey-alexander-to-play-bulls-summer-league-.php).
- Two July 3-capped Alexander searches, including an exact Bulls/Summer League/contract follow-up, found no qualifying July two-way signing or other team announcement. The Summer League affiliation nevertheless materially establishes a concrete alternative to the former incumbent. Chicago enters at .12 and New Orleans falls .25 → .08; this is candidate repricing, **not a claim that Chicago has signed him**. Time elapsed without a deal and the weak incumbent case leave a large residual. Denver retains only its old .02 because no new Denver-specific support appeared.

### 633052 — highest reported 2026 Cyclospora state count by July 16

Old (`my_prediction` dated 2026-07-01; listed total **0.96**, residual **0.04**):

```json
{"Michigan":0.78,"New York":0.08,"Texas":0.06,"Florida":0.02,"Illinois":0.02}
```

New (listed total **0.985**, residual **0.015**):

```json
{"Michigan":0.92,"New York":0.03,"Florida":0.02,"Texas":0.01,"Illinois":0.005}
```

Accepted call: `question_id=633052`, `outcomes={"Michigan":0.92,"New York":0.03,"Florida":0.02,"Texas":0.01,"Illinois":0.005}`.

Tool result: **Prediction recorded for question 633052: {'Michigan': 0.92, 'New York': 0.03, 'Florida': 0.02, 'Texas': 0.01, 'Illinois': 0.005}**.

- Exact source/window checked: the **latest CDC state-level data publicly available on July 16 reporting cumulative infections reported during 2026**. The forecast is not resolving from today's state-health totals.
- New direct state confirmation is much stronger than July 1's provisional 174. MDHHS told ABC that **more than 300 cases were confirmed as of July 2**. Separately, MDHHS's July 2 update reported **228 cases as of July 1**, with a full county breakdown and an explicit warning that many were initial reports and an outbreak connection was still under investigation. [ABC News/MDHHS, July 2](https://abcnews.com/Health/large-growing-parasitic-infection-outbreak-spreading-michigan-health/story?id=134404415); [WXYZ/MDHHS, July 2](https://www.wxyz.com/news/more-than-220-cases-of-cyclosporiasis-now-reported-in-michigan-mdhhs-confirms); [WEMU, July 2](https://www.wemu.org/wemu-news/2026-07-02/cyclosporiasis-cases-increase-to-300-as-health-officials-ramp-up-investigation-into-source-of-outbreak).
- The actual comparator data are still much smaller and differently dated. CDC's July 1 surveillance page reports **145 U.S.-acquired cases across 17 states** with onset May 1–June 6 and status through June 16, explicitly excluding the later Michigan surge; counts are preliminary and state-health totals may differ. New York was the leader in that older table at **31–80**, with Illinois and Texas each **11–30**. Florida's health department listed **36 cases as of June 27**. [CDC surveillance, July 1](https://www.cdc.gov/cyclosporiasis/php/surveillance/); [ClickOrlando/FDOH, July 3](https://www.clickorlando.com/news/local/2026/07/03/diarrhea-causing-parasite-flares-up-in-florida-heres-what-to-watch-for/).
- Michigan's confirmed state total is now more than triple even the top of New York's old band and was still growing. Michigan therefore rises .78 → .92, with actual Florida's 36 making it a more credible retained challenger than Texas/Illinois. The remaining 8% is not zero because the exact CDC publication available on July 16 could lag Michigan reporting, and another state could still develop a large cluster. No generic historical state ranking was used.

### 446236 — province evacuating the most people in preparation for Bavi by July 11

Old (`my_prediction` dated 2026-06-24; listed total **0.43**, residual **0.57**):

```json
{"Zhejiang":0.13,"Fujian":0.11,"Guangdong":0.10,"Hainan":0.05,"Liaoning":0.04}
```

New (listed total **0.321**, residual **0.679** for unlisted provinces/no qualifying reported evacuation):

```json
{"Zhejiang":0.20,"Fujian":0.09,"Jiangsu":0.025,"Guangdong":0.005,"Hainan":0.001}
```

Accepted call: `question_id=446236`, `outcomes={"Zhejiang":0.20,"Fujian":0.09,"Jiangsu":0.025,"Guangdong":0.005,"Hainan":0.001}`.

Tool result: **Prediction recorded for question 446236: {'Zhejiang': 0.20, 'Fujian': 0.09, 'Jiangsu': 0.025, 'Guangdong': 0.005, 'Hainan': 0.001}**.

- Exact trigger checked: the province with the largest **authority-reported number evacuated in preparation for Bavi** by July 11. There was **no Bavi-specific Chinese authority evacuation count in the checked July 3-capped reporting**. No actual count has been assigned to any province, and no literal `None` was submitted because this question does not permit a no-place answer.
- Bavi is now real rather than hypothetical: China's National Meteorological Center said it formed over the western Pacific on July 2, initially about 1,530 km east-southeast of Guam/Saipan, and forecast no effect on China's waters for the following six days. [NMC report carried July 2](https://www.toutiao.com/article/7657870451112215055/); [Focus Taiwan/CWA on formation, July 2](https://focustaiwan.tw/society/202607020009).
- On July 3 the CWA put Bavi about **3,800 km east-southeast of Taiwan at 8 a.m.**, moving west. Its very uncertain projected path was toward waters southeast of the Ryukyus around July 8 and then toward waters east of Taiwan. Zhejiang Weather's July 3 bulletin said Bavi could begin approaching China's southeast coast from July 9, while stressing large track/intensity uncertainty. These official-track developments support Zhejiang/Fujian and a small Jiangsu tail, while sharply reducing the formerly generic Guangdong/Hainan weights. [Focus Taiwan/CWA, July 3](https://focustaiwan.tw/society/202607030008); [Zhejiang Weather carried by NetEase, July 3](https://c.m.163.com/news/a/L0U0000S0517CG34.html).
- The new values remain low because this is a short July 11 deadline, Bavi was still far at sea, the forecast northward turn was unresolved, and no qualifying evacuation had been reported. The change uses the current official track, not an asserted future landfall or evacuation.
- The China emergency reports returned by the Bavi-evacuation search were explicitly for **Maysak**, not Bavi: Level IV responses for Hainan/Guangxi/Guangdong and Hainan transport/school measures. They were **not** used as Bavi evidence or evacuation counts. [China Daily on Maysak, July 3](http://www.chinadaily.com.cn/a/202607/03/WS6a475ecba310986e2b46364b.html); [CCTV on the separate South China Sea system, July 2](https://news.cctv.cn/2026/07/02/ARTI5wO6iqlSuEdoNBGPxRRf260702.shtml).

### 66613 — province of Bavi's first mainland-China landfall during July

Old (`my_prediction` dated 2026-06-24; listed total **0.445**, residual **0.555**):

```json
{"Zhejiang":0.13,"Fujian":0.12,"Guangdong":0.10,"Hainan":0.06,"Liaoning":0.035}
```

New (listed total **0.375**, residual **0.625** for other provinces/no qualifying July mainland landfall, which would make the question void):

```json
{"Zhejiang":0.21,"Fujian":0.11,"Jiangsu":0.03,"Liaoning":0.015,"Guangdong":0.01}
```

Accepted call: `question_id=66613`, `outcomes={"Zhejiang":0.21,"Fujian":0.11,"Jiangsu":0.03,"Liaoning":0.015,"Guangdong":0.01}`.

Tool result: **Prediction recorded for question 66613: {'Zhejiang': 0.21, 'Fujian': 0.11, 'Jiangsu': 0.03, 'Liaoning': 0.015, 'Guangdong': 0.01}**.

- Exact condition checked: an official NMC/major-news report of Bavi's **first mainland-China landfall during July**. Taiwan/other islands and effects offshore do not satisfy mainland landfall. **No such landfall had occurred in the checked evidence, and no later landfall is asserted.** No `None`/no-place outcome was submitted.
- The same July 2–3 actual positions and official projected paths above materially move probability away from the old South China Sea-heavy distribution. The Hong Kong Observatory's July 2 forecast instead took Bavi toward waters east of Taiwan and then north toward the Ryukyus, without a direct Hong Kong threat, while noting eastern China among the wider possibilities. [Dimsum Daily/HKO, July 2](https://www.dimsumdaily.hk/tropical-storm-bavi-to-skirt-taiwan-as-hong-kong-set-to-swelter-at-33c-on-10th-11th-july/); [The Watchers
[...truncated]