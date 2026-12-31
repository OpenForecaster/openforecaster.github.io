# July 7 independent near-term review

## Scope, evidence cutoff, and reconciliation

Reviewed only **q76066, q213487, q107473, q279946, q902592, q666563, q446236, q66613, q442417**, cutoff **2026-07-07**. Read the current exact market criteria; all nine remained unresolved. **q263626 (Vietnam) and q754639 (Nigel Farage) were resolved and excluded completely.** Used the July 6 ledger and merged all authoritative snapshots latest-per-qid. Immediately before submitting, rechecked `/agent/predictions/2026-07-07.json`: its sole existing record was out-of-scope **q872064**, so no active-qid call was duplicated. The final authoritative file contains the five accepted in-scope calls below exactly once; q872064 was untouched.

Null-safe `python -I` parsing of `/agent/workspace/articles/2026/07/07/articles.jsonl` required string `date_publish[:10] <= 2026-07-07`: **3,770 total, 3,523 eligible, 247 future excluded, 0 null-dated**. Eligible dates: 3,019 July 7; 469 July 6; 9 July 5; 9 July 2; 5 July 1; 6 July 4; 6 July 3. Scoped entries in `/agent/workspace/memory/news-priority-2026-07-07.json` were reviewed. The Korea University item with a visible `/20260708/` URL was excluded; priority Bavi coverage was a forecast, not a qualifying landfall or evacuation count; treaty/stamp news did not name Jo Yong Won talks.

**Outcome: 5 material revisions accepted once; 4 deliberate no-ops; 8 MCP searches; 0 failed submissions; 0 duplicates.** Each call had one active qid, <=5 genuine nonempty outcomes, finite nonnegative probabilities summing <=1, and an open-field/void residual. No age-only updates, `next_day`, native web, sports/parent work, resolved-qid submissions, or authoritative-file edits.

## Accepted revisions: exact prior, new, and literal API return

### q76066 — Moldova successor; acting appointment remains nonqualifying

Prior (sum **.855**):
```json
{"Vasile Tofan":0.34,"Dumitru Alaiba":0.15,"Igor Grosu":0.26,"Cristina Gherasimov":0.07,"Andrei Spînu":0.035}
```
Exact accepted payload (sum **.865**, residual **.135**):
```json
{"question_id":"76066","outcomes":{"Vasile Tofan":0.32,"Igor Grosu":0.3,"Dumitru Alaiba":0.14,"Cristina Gherasimov":0.06,"Eugeniu Osmochescu":0.045}}
```
Literal API return: `Prediction recorded for question 76066: {'Vasile Tofan': 0.32, 'Igor Grosu': 0.3, 'Dumitru Alaiba': 0.14, 'Cristina Gherasimov': 0.06, 'Eugeniu Osmochescu': 0.045}`.

**Evidence and distinction:** Reuters/Straits Times and the Moldovan presidency confirm Sandu's decree appointing **Eugeniu Osmochescu acting PM from July 8**, strictly until a new cabinet is formed. Consultations, a nomination, and Parliament's confidence election remain separate future steps: https://www.straitstimes.com/world/europe/moldovas-sandu-names-osmocheschu-acting-prime-minister ; https://www.moldpres.md/eng/official/presedinta-republicii-moldova-maia-sandu-a-semnat-decretul-de-numire-in-calitate-de-primministru-interimar-a-domnului-eugeniu-osmochescu-eng . Logos-Pres reports unnamed government-circle claims that Osmochescu could also be considered for the full mandate, warranting only .045; he was **not** treated as the answer: https://logos-pres.md/en/news/eugeniu-osmochescu-acting-prime-minister/ .

Telex/IPN reports MAN leader Ion Ceban saying his party will formally propose **Igor Grosu**, while also boycotting consultations and demanding that PAS govern directly. Crucially, PAS still had discussed scenarios rather than concrete names and had not endorsed Grosu: https://telex.md/2026/07/07/ion-ceban-il-cere-lui-igor-grosu-sa-preia-sefia-guvernului-man-ii-va-inainta-candidatura/ . Grosu rises modestly, Tofan remains favorite, and the former Spînu allocation plus other genuine candidates remain covered by the residual. PAS's 55/101 majority means opposition support alone cannot determine the elected successor.

### q213487 — Dugan's initial principal criminal penalty

Prior (sum **.99**):
```json
{"Probation":0.30,"Imprisonment":0.65,"Fine":0.025,"Home detention":0.015}
```
Exact accepted payload (sum **.99**, residual **.01**):
```json
{"question_id":"213487","outcomes":{"Imprisonment":0.56,"Probation":0.39,"Fine":0.025,"Home detention":0.015}}
```
Literal API return: `Prediction recorded for question 213487: {'Imprisonment': 0.56, 'Probation': 0.39, 'Fine': 0.025, 'Home detention': 0.015}`.

**New clarification:** Latin Times' July 7 synthesis of the sentencing memos/Milwaukee Journal Sentinel reporting distinguishes the **presentence report's 15–21-month guideline range** from the prosecution's request for a serious sentence; prosecutors did **not formally recommend a number**. Defense calculates **0–6 months** and seeks time served, while Judge Lynn Adelman has a history of below-guideline sentences, though not invariably: https://www.latintimes.com/milwaukee-ex-judge-dugan-awaits-sentencing-after-yearlong-fight-overturn-her-ice-obstruction-598151 . Nine points move imprisonment→probation, while imprisonment remains favorite. July 8 sentencing and the initial court-imposed penalty were still future events, not a result.

### q279946 — Foreign-firm record US IPO by proceeds as of July 10

Prior (sum **.97**):
```json
{"SK Hynix":0.70,"Alibaba Group":0.27}
```
Exact accepted payload (sum **.97**, residual **.03**):
```json
{"question_id":"279946","outcomes":{"SK Hynix":0.77,"Alibaba Group":0.2}}
```
Literal API return: `Prediction recorded for question 279946: {'SK Hynix': 0.77, 'Alibaba Group': 0.2}`.

**Bookbuild evidence:** TechTimes reports the roughly **$28.21bn** offer as oversubscribed, with three cornerstone investors indicating interest in up to **$7bn**, while retaining final pricing on July 9 and trading on July 10: https://www.techtimes.com/articles/319824/20260707/sk-hynix-launches-record-28b-nasdaq-listing-hbm-shortage-locks-ai-memory-lead.htm . ChosunBiz independently headlines the $7bn cornerstone indication/bookbuild opening: https://biz.chosun.com/en/en-finance/2026/07/07/IXYSD4FT55EE3GFSBXOM74W5SA/ . The feasible reference structure remains 177.9m ADSs at one-tenth common share each. This improves expected execution and proceeds, but does not announce a final actual price/share sale. Korean July 7 reporting of a 6%+ SK Hynix selloff preserves meaningful price risk and Alibaba's .20; no premature resolution was assumed.

### q446236 — Province with most Bavi-preparatory evacuees by July 11

Prior (sum **.895**):
```json
{"Zhejiang":0.37,"Fujian":0.34,"Guangdong":0.16,"Hainan":0.015,"Guangxi":0.01}
```
Exact accepted payload (sum **.895**, residual **.105**):
```json
{"question_id":"446236","outcomes":{"Fujian":0.425,"Zhejiang":0.35,"Guangdong":0.105,"Hainan":0.01,"Guangxi":0.005}}
```
Literal API return: `Prediction recorded for question 446236: {'Fujian': 0.425, 'Zhejiang': 0.35, 'Guangdong': 0.105, 'Hainan': 0.01, 'Guangxi': 0.005}`.

### q66613 — Bavi's first mainland-China landfall in July

Prior (sum **.91**):
```json
{"Zhejiang":0.46,"Fujian":0.33,"Guangdong":0.075,"Hainan":0.03,"Guangxi":0.015}
```
Exact accepted payload (sum **.90**, residual **.10**):
```json
{"question_id":"66613","outcomes":{"Fujian":0.43,"Zhejiang":0.4,"Guangdong":0.055,"Hainan":0.01,"Guangxi":0.005}}
```
Literal API return: `Prediction recorded for question 66613: {'Fujian': 0.43, 'Zhejiang': 0.4, 'Guangdong': 0.055, 'Hainan': 0.01, 'Guangxi': 0.005}`.

**Shared evidence, separately applied:** The newest Central Meteorological Observatory forecaster interview carried by National Business Daily says the highest-probability track skims northern Taiwan July 11 and landfalls near the **Zhejiang–Fujian border** July 11 afternoon/evening, with a Taiwan-then-second-mainland-landfall alternative: https://www.nbd.com.cn/articles/2026-07-07/4459592.html . Zhejiang Online's latest path summary also retains a direct-Zhejiang branch: https://zjnews.zjol.com.cn/yc/qmt/202607/t20260707_31771516.shtml . Conversely, KMA forecasts landfall near **Fuzhou** Sunday: https://www.koreajoongangdaily.com/korea/super-typhoon-bavi-to-spare-korea-a-direct-hit-on-its-way-to-china/12758997 ; NCHMF forecasts **Fujian** around July 12: https://vietnamnet.vn/en/super-typhoon-bavi-may-spare-east-sea-but-still-bring-rough-seas-2533322.html . The earlier Bloomberg/NMC Zhejiang forecast is not an actual landfall. The ensemble now narrowly favors Fujian rather than Zhejiang for q66613, with meaningful border-track and void/open residual.

For q446236, Fujian's provincial maritime/fisheries directive specifies actual mandatory deadlines by category: all fishing-vessel crews ashore by **July 9 18:00**, non-working aquaculture personnel by the same deadline, and labor personnel on central/northern facilities by **July 10 12:00**: https://www.toutiao.com/article/7659746312623833654/ (Dongnan Net report). Zhejiang held a province-wide Bavi emergency deployment meeting and directed early, comprehensive transfers, but supplied no count: https://zjnews.zjol.com.cn/gaoceng_developments/wangh/whzxbd/202607/t20260707_31770789.shtml . The more concrete province-wide Fujian measures give it a modest evacuation lead. **These are ordered/scheduled transfers, not achieved official provincial totals.** Guangxi's reported 130,000 evacuees were attributed to **Maysak**, not Bavi preparation, and were not counted. Bavi had made no reported mainland-China landfall by cutoff.

## Deliberate no-ops — latest accepted forecasts retained

- **q107473** — retain `{"University College London":0.82,"University of Leicester":0.055,"King's College London":0.035,"Queen Mary University of London":0.025,"London School of Economics and Political Science":0.02}`, sum **.955**. Six local hits were unrelated Ireland/Gaza items; the exact Al Jazeera/Liberty Investigates FOI query returned **no articles**. No new nationwide October 2023–November 2025 comparative ranking. The visibly July 8 Korea University priority item was excluded.
- **q902592** — retain `{"Todd Boehly-led group":0.38,"Aditya Mittal and Wyc Grousbeck-l
[...truncated]