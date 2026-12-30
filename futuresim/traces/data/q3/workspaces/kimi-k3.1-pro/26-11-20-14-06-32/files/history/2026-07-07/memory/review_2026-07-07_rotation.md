# July 7 rotation review

Cutoff: **2026-07-07**. Scope exactly **107473, 279946, 446236, 66613, 902592**. Read `DAILY_2026-07-07.md`, `DAILY_AGENT_PROTOCOL.md`, every exact multiline `market.csv` record/background/resolution criterion/current prediction, and the relevant prior rotation/immediate notes: July 3 and July 4 for these questions, June 29 early-events/mid-July for their baselines, and July 6 immediate for Seahawks. All five assigned records were `is_resolved=False` with blank `ground_truth`. No other qid was researched or forecast.

Used exactly **7/7 shared `mcp__forecast__search_news` calls**, all `max_results=10` and explicitly capped `to_date=2026-07-07`, plus free July 7 local-article discovery. **Two material forecasts changed and each was submitted exactly once and accepted. Three forecasts remain unchanged with zero calls.** No same-value/cosmetic submissions, placeholders, `next_day`, or edits to read-only market/prediction data.

## Accepted material submissions

### 446236 — province evacuating the most people in preparation for Bavi by July 11

Exact criterion: the Chinese province with the largest **Chinese-authority-reported number actually evacuated in preparation for Bavi** as of July 11, using contemporaneous reporting. This is not a landfall-location question, and evacuation numbers for Maysak or unrelated thunderstorms do not qualify.

Old/current prediction dated July 4, named total **0.371**, residual **0.629**:

```json
{"Zhejiang":0.25,"Fujian":0.09,"Jiangsu":0.025,"Guangdong":0.005,"Hainan":0.001}
```

New prediction, five concrete provinces, named total **0.817**, residual **0.183** for other provinces and the possibility that no qualifying reported provincial leader is established by the cutoff:

```json
{"Zhejiang":0.45,"Fujian":0.34,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}
```

Exact accepted call:

```text
question_id=446236
outcomes={"Zhejiang":0.45,"Fujian":0.34,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}
```

Exact tool result: **Prediction recorded for question 446236: {'Zhejiang': 0.45, 'Fujian': 0.34, 'Jiangsu': 0.025, 'Guangdong': 0.001, 'Hainan': 0.001}**. One call, no retry/error. Arithmetic: **0.45 + 0.34 + 0.025 + 0.001 + 0.001 = 0.817; residual 0.183**.

Material July 7 evidence:

- The **actual current track is now aimed at the Fujian–Zhejiang coast**, rather than merely a distant uncertain possibility. [CNA, July 7, 12:42](https://www.cna.com.tw/news/acn/202607070124.aspx), citing the Central Meteorological Observatory/NMC's 8 a.m. update, says Bavi is likely to make landfall around **July 11 from northern Fujian to Zhejiang**, affecting mainland eastern waters from July 10. This materially increases the probability of reportable provincial preparation before the July 11 deadline.
- Zhejiang has **actual early Bavi evacuations**, not just generic readiness. [China News Service, July 7, 18:42](https://www.toutiao.com/article/7659734535357121070/) reports Taizhou safely brought back **nearly 800 tourists from Dachen Island**, stopped coastal water projects, evacuated 53 construction vessels and suspended 19 passenger routes; it explicitly identifies these as measures against Bavi. [Chao News/Ningbo, July 7, 17:16](https://www.toutiao.com/article/7659712400165225012/) reports **more than 160 offshore-wind personnel** had completed safe evacuation by 5 p.m. These are early local counts, not falsely treated as a provincewide winning total.
- [Zhejiang Online's report of the July 7 provincial deployment meeting, 20:01](https://zjnews.zjol.com.cn/gaoceng_developments/wangh/whzxbd/202607/t20260707_31770789.shtml) directs timely/evacuate-early measures and no omitted household/person, indicating likely broader Zhejiang transfers ahead.
- Fujian also has a concrete large-scope mandatory preparation channel. [Southeast Net/Fujian provincial meteorological and ocean forecasts, July 7, 19:27](https://www.toutiao.com/article/7659746312623833654/) orders all fishing vessels back and all fishing workers ashore by **July 9 at 18:00**, with phased aquaculture-personnel evacuation deadlines on July 9 and **July 10 at noon**, especially Ningde, Fuzhou, Pingtan, Putian and Quanzhou. These are **orders/deadlines, not a claimed completed person count**, but materially strengthen Fujian from .09 to .34.
- No authority-reported final provincewide Bavi total or largest-province outcome exists yet. Zhejiang leads because it combines the center-track lean, actual evacuations and provincewide mobilization; Fujian remains a strong challenger because of its mandatory maritime/aquaculture transfers. The residual remains meaningful rather than pretending the field is resolved.
- **Excluded conflation:** [Al Jazeera, July 7](https://www.aljazeera.com/news/2026/7/7/tornadoes-kill-17-in-central-china-as-typhoon-bavi-looms-offshore) explicitly attributes Guangxi's **130,000** evacuations to **Maysak-related severe rain/flooding**, while separately discussing Bavi's approach. [Ecns, July 7](http://www.ecns.cn/cns-wire/2026-07-07/detail-ihfhemcv3610021.shtml) similarly attributes the earlier **48,000** Guangxi evacuees to Maysak flooding. Hubei's storm displacements are a separate thunderstorm/tornado event. None was used as Bavi evidence or added as Guangdong/Hainan support.

### 66613 — province of Bavi's first mainland-China landfall during July

Exact criterion: an official NMC or major-news report identifying Bavi's **first mainland-China landfall in July**. Guam/Rota and other US Pacific islands, Taiwan, warnings, preparations and offshore passage do not satisfy mainland landfall. If no qualifying landfall occurs in July the question is void, so absence remains residual rather than an invented `None` outcome.

Old/current prediction dated July 3, named total **0.375**, residual **0.625**:

```json
{"Zhejiang":0.21,"Fujian":0.11,"Jiangsu":0.03,"Liaoning":0.015,"Guangdong":0.01}
```

New prediction, five concrete provinces, named total **0.844**, residual **0.156** for other provinces/no qualifying July mainland landfall:

```json
{"Zhejiang":0.52,"Fujian":0.30,"Jiangsu":0.02,"Liaoning":0.003,"Guangdong":0.001}
```

Exact accepted call:

```text
question_id=66613
outcomes={"Zhejiang":0.52,"Fujian":0.30,"Jiangsu":0.02,"Liaoning":0.003,"Guangdong":0.001}
```

Exact tool result: **Prediction recorded for question 66613: {'Zhejiang': 0.52, 'Fujian': 0.3, 'Jiangsu': 0.02, 'Liaoning': 0.003, 'Guangdong': 0.001}**. One call, no retry/error. Arithmetic: **0.52 + 0.30 + 0.02 + 0.003 + 0.001 = 0.844; residual 0.156**.

- The July 7 CNA/NMC report above is the main driver: a comparatively concentrated **northern-Fujian-to-Zhejiang** landfall band around July 11 materially reduces the previous large no-mainland/recurvature residual.
- [Hindustan Times carrying Bloomberg/JTWC/NMC reporting, updated July 7, 17:42 IST](https://www.hindustantimes.com/world-news/china-ravaged-by-tornadoes-more-danger-awaits-all-about-typhoon-bavi-that-looms-offshore-101783415738574.html) specifically says the NMC expects landfall over **Zhejiang on Saturday afternoon/evening**, potentially as a strong/super typhoon; it locates Bavi about 1,800 km southeast of Okinawa on Tuesday morning and has JTWC passing close to Taiwan late Friday/early Saturday. This supports Zhejiang .21 -> .52.
- [CWA/Focus Taiwan, July 7, 17:31](https://focustaiwan.tw/society/202607070015) independently gives the actual 2 p.m. position about **1,930 km east-southeast of Eluanbi**, moving west-northwest at 25 km/h, with closest Taiwan approach Friday/Saturday most likely off the northeast/northern waters. Its sea/land-warning discussion is not treated as an actual warning or landfall.
- Uncertainty and Fujian remain material rather than forcing Zhejiang to one: [KMA/Korea JoongAng Daily, July 7](https://www.koreajoongangdaily.com/korea/super-typhoon-bavi-to-spare-korea-a-direct-hit-on-its-way-to-china/12758997) forecasts passage north of Taiwan and landfall **near Fuzhou Sunday**; [Vietnam NCHMF/VietnamNet, July 7](https://vietnamnet.vn/en/super-typhoon-bavi-may-spare-east-sea-but-still-bring-rough-seas-2533322.html) projects **Fujian around July 12**. These different official-model solutions support Fujian .11 -> .30 and a real track/no-China residual.
- **No mainland landfall has occurred in the admissible evidence.** The July 6 Guam/Rota/Northern Marianas strike is a different, non-mainland event; Taiwan is not mainland China. The update is a current-track forecast, not a resolution claim. Southern Guangdong/Hainan-style priors and Maysak reports were not substituted for Bavi's new East China track.

## Reviewed but unchanged — zero submissions

### 107473 — UK university with most pro-Palestine disciplinary investigations

Retained exactly, named total **0.96**, residual **0.04**:

```json
{"King's College London":0.83,"University College London":0.07,"London School of Economics":0.03,"University of Leicester":0.02,"University of Oxford":0.01}
```

The controlling source is **nationwide comparative Al Jazeera/Liberty Investigates reporting**, drawing on FOI data and covering **October 2023–November 2025**, available by July 31; the answer is the university with the highest number investigated, whether or not sanctioned. No current protest-suspension or surveillance story can replace the required numerical comparison.

The fresh April 1–July 7 source/period search returned only the existing [Liberty Investigates/Al Jazeera monitoring investigation, April 20](https://libertyinvestigates.org.uk/articles/british-universities-paid-security-firm-monitor-pro-palestine-students/) and [Roar News's April 23 KCL follow-up](https://roarnews.co.uk/2026/kings-alleged-to-have-paid-private-intelligence-firm-to-investigate-pro-palestine-student-activists/). Those concern monitoring/intelligence, not the requested new nationwide investigations ranking. The narrower June 1–July 7 investigations/27-cases query returned **No articles found**. The previo
[...truncated]