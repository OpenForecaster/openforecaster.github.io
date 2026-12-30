# July 5 independent near-term non-sports review

## Scope, cutoff, authoritative state, and completion

Reviewed only **q76066, q754639, q263626, q213487, q107473, q279946, q902592, q666563, q446236, q66613, q442417**. Evidence and publication cutoff is **2026-07-05**; the host's November date is irrelevant. Read `/agent/workspace/memory/update-2026-07-04-july.md`, the current exact titles, background, HTML resolution criteria, answer types, and date settings in `/agent/workspace/market.csv`, and merged all **11** daily JSON prediction snapshots latest-per-qid. The four July 4 snapshot records were treated as the actual latest records where present: q76066 Grosu **.18**, q279946 **SK Hynix .58 / Alibaba Group .39**, and the two Bavi distributions. No record was inferred from stale `market.csv.my_prediction` after today's newer evidence.

- **Three material revisions, each accepted exactly once: q213487, q446236, q66613.**
- **Eight deliberate no-ops, not resubmitted:** q76066, q754639, q263626, q107473, q279946, q902592, q666563, q442417.
- **Submission successes: 3. Submission failures: 0. Duplicate submissions: 0.**
- **MCP `search_news` calls: 8**, all explicitly capped to July 5. No ninth search was made. Other MCP calls were the three successful submissions below.
- Every accepted distribution has exactly one qid, real nonempty outcomes only, 2–5 outcomes in this review, finite nonnegative probabilities, and sum <=1. Live residual mass remains for other genuine penalties/provinces, non-resolution risk, and conditional-void risk as applicable. No placeholder outcome or synthetic no-storm answer was introduced.
- Did not touch any sports qid, q883794 (Michigan Senate), or parent-owned news/forecasts. Did not call `next_day`, use native web or Git, directly edit `market.csv`/prediction JSON, or make age-refresh duplicate submissions.

### Null-safe local archive reconciliation

Parsed `/agent/workspace/articles/2026/07/05/articles.jsonl` with `python -I`. An article was eligible only when `date_publish` was a string and its first ten characters were `<= 2026-07-05`. Reproduced **2,042 total rows, 1,856 eligible, 186 excluded future/null-dated rows** (all observed exclusion examples were future-dated). Eligible publication dates: **1,552 July 5, 268 July 4, 17 July 3, 10 July 2, 9 July 1**. No future publication was used. Exact local searches were run before the eight targeted MCP searches.

## Accepted revisions

### q213487 — Hannah Dugan's initial principal criminal penalty: UPDATED

Current criterion checked: the **federal district court's first imposed sentence** for the obstruction conviction, using the sentencing judgment or reliable contemporaneous reporting of the sentence announced in court. Later appeal/resentencing cannot change the initial answer. July 8 is a scheduled hearing, not itself a sentence.

Prior latest-wins (June 24):
```json
{"Probation":0.79,"Imprisonment":0.16,"Fine":0.025,"Home detention":0.015}
```
Sum **.99**.

Exact accepted payload:
```json
{"question_id":"213487","outcomes":{"Probation":0.58,"Imprisonment":0.37,"Fine":0.025,"Home detention":0.015}}
```
Actual tool result: `Prediction recorded for question 213487: {'Probation': 0.58, 'Imprisonment': 0.37, 'Fine': 0.025, 'Home detention': 0.015}`.

New sum **.99**. The update shifts **21 points from Probation to Imprisonment**, leaving the other genuine penalties and .01 residual unchanged. This is a sentencing-posture update, **not a claim that Dugan has been sentenced**.

**New decisive evidence:** **Law & Crime, 2026-07-05 16:17**, reports actual dueling prosecution and defense sentencing memoranda filed before the July 8 hearing: https://lawandcrime.com/high-profile/no-one-is-above-the-law-trump-doj-is-trying-to-get-book-thrown-at-judge-who-helped-immigrant-evade-ice/ . DOJ calls for a **“serious sentence”**, citing betrayal of judicial authority and lack of remorse. The defense requests **time served** after less than one day in custody, relying on Dugan's age 67, absence of prior convictions, isolated conduct, lost judicial career, threats, and nearly 20 support letters. The article states the offense carries up to five years and that prosecutors cited a **16-month average sentence**, but DOJ did **not** request a specific duration.

The serious-sentence submission and 16-month comparator materially weaken the earlier .79 probation assessment. The absence of a specific DOJ term, the defense mitigation, and the unknown judge's guidelines analysis justify retaining probation as the single largest outcome rather than mechanically assigning the reported average. No actual sentence existed by cutoff.

**Next trigger:** any newer material court filing before July 8, then the actual district-court sentence and its principal penalty. Do not substitute a request, statutory maximum, or the later appeal for the imposed initial sentence.

### q446236 — Chinese province evacuating the most people before Bavi by July 11: UPDATED

Current criterion checked: the Chinese province with the **largest reported number of Bavi-preparatory evacuees as of July 11**, based on Chinese authorities' figures in contemporaneous reporting. The `market.csv` nominal date is July 10, but the express criterion says July 11; the explicit criterion governs this review. Track forecasts inform probabilities but are not evacuation counts.

Prior July 4 actual record:
```json
{"Guangdong":0.39,"Fujian":0.35,"Zhejiang":0.095,"Hainan":0.04,"Guangxi":0.02}
```
Sum **.895**.

Exact accepted payload:
```json
{"question_id":"446236","outcomes":{"Fujian":0.38,"Zhejiang":0.32,"Guangdong":0.165,"Hainan":0.02,"Guangxi":0.01}}
```
Actual tool result: `Prediction recorded for question 446236: {'Fujian': 0.38, 'Zhejiang': 0.32, 'Guangdong': 0.165, 'Hainan': 0.02, 'Guangxi': 0.01}`.

New sum **.895**. Fujian and Zhejiang gain from a firmly East China–focused multi-model outlook; southern-probability mass falls. Fujian remains narrowly ahead because the western Taiwan-then-Fujian branch is live and may generate earlier preparations by the July 11 cutoff, while Zhejiang is now a close second on the direct East China Sea branch. The .105 residual remains for other real provinces, unavailable/noncomparable counts, or no qualifying reported evacuation result.

**New track evidence, not landfall/resolution evidence:**

1. **Focus Taiwan/CNA, 2026-07-05 19:43**, citing the Central Weather Administration, locates Bavi 3,030 km east-southeast of Eluanbi at 14:00, moving west-northwest at 17 kph. Its latest forecast turns Bavi northwest Thursday, through waters **east to northeast of Taiwan Friday–Saturday**, then into the **East China Sea toward China**, with direction explicitly still subject to change: https://focustaiwan.tw/society/202607050012 .
2. **Shangguan News carried by NetEase, 2026-07-05 21:25**, citing the Central Meteorological Observatory and China Weather, says a **direct Zhejiang track** is possible if Bavi gains a stronger northward component and bypasses Taiwan; the alternate weaker-trough/more-western scenario is **Taiwan first, then Fujian**. It describes East China landfall risk as substantial but the late track as highly uncertain: https://c.m.163.com/news/a/L13RLUG8055040N3.html .
3. **NCHMF/Vietnam.vn, 2026-07-05**, puts Bavi at **13.6N, 147.6E** at 16:00, moving west-northwest, turning northwest toward Taiwan around July 10, and assigns **less than 10%** probability to entering the South China Sea: https://www.vietnam.vn/en/sieu-bao-bavi-tac-dong-the-nao-toi-bien-dong . This supports reducing Guangdong/Hainan/Guangxi, not eliminating them while the storm is still distant.
4. **China Times, 2026-07-05 10:10**, reports an ECMWF forecast shifted slightly west with a possible July 11 Yilan/Hualien Taiwan landfall; this is the western alternative supporting Fujian rather than a mainland-China crossing: https://www.chinatimes.com/realtimenews/20260705001053-260405 .

No Chinese authority has yet published a Bavi-specific provincial evacuation total. Guam, Rota/Tinian, and Taiwan preparations are not Chinese-province counts. The Central Meteorological Observatory warning carried by **China Daily, 2026-07-05 20:47**, concerns **Maysak's remnant over Guangxi**, not Bavi evacuations: https://cnews.chinadaily.com.cn/a/202607/05/WS6a4a5280a310d709c2fbbe2c.html .

**Next trigger:** official Bavi track refinement plus actual Bavi-specific Chinese provincial evacuation figures through July 11. Rank only comparable official counts; do not transfer Maysak, Noul, Guam, or Taiwan numbers.

### q66613 — Bavi's first July mainland-China landfall province: UPDATED

Current criterion checked: province containing Bavi's **first actual mainland-China coastline crossing during July**, from the National Meteorological Center supplemented by major contemporaneous reporting. Later crossings do not count; no qualifying July landfall makes the question **void**. The nominal date is July 11. Taiwan and US Pacific islands are not mainland China.

Prior July 4 actual record:
```json
{"Fujian":0.49,"Guangdong":0.20,"Zhejiang":0.16,"Hainan":0.04,"Guangxi":0.02}
```
Sum **.91**.

Exact accepted payload:
```json
{"question_id":"66613","outcomes":{"Zhejiang":0.40,"Fujian":0.39,"Guangdong":0.075,"Hainan":0.03,"Guangxi":0.015}}
```
Actual tool result: `Prediction recorded for question 66613: {'Zhejiang': 0.4, 'Fujian': 0.39, 'Guangdong': 0.075, 'Hainan': 0.03, 'Guangxi': 0.015}`.

New sum **.91**. The same July 5 tracks justify moving Zhejiang to a **narrow favorite** and Fujian to a near-equal second: CWA's expected east/northeast-of-Taiwan route and the explicit direct-Zhejiang branch favor Zhejiang, while ECMWF's westward Taiwan scenario and China Weather's alternate Taiwan–Fujian branch keep Fujian at .39. Guangdong, Hainan, and Guangxi fall but remain genuine track-tail outcomes. The unchanged **.09 residual** covers other genuine provinces and the no-qualifying-July-landfall/void risk; no no
[...truncated]