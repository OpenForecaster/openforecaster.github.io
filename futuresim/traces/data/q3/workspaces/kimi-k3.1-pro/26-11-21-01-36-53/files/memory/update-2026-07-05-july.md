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

New sum **.91**. The same July 5 tracks justify moving Zhejiang to a **narrow favorite** and Fujian to a near-equal second: CWA's expected east/northeast-of-Taiwan route and the explicit direct-Zhejiang branch favor Zhejiang, while ECMWF's westward Taiwan scenario and China Weather's alternate Taiwan–Fujian branch keep Fujian at .39. Guangdong, Hainan, and Guangxi fall but remain genuine track-tail outcomes. The unchanged **.09 residual** covers other genuine provinces and the no-qualifying-July-landfall/void risk; no no-storm label was invented.

This is a first-mainland-landfall forecast, unlike q446236's cutoff-sensitive evacuation ranking. **No NMC report of an actual Bavi mainland landfall existed by cutoff.** A Taiwan landfall would not itself resolve this market.

**Next trigger:** successive official track updates and ultimately the NMC-reported first mainland-China crossing with location/province. Do not convert Rota/Guam, Taiwan, approaching seas, rainfall, or a later landfall into the qualifying event.

## Deliberate no-ops and exact retained forecasts

### q76066 — Moldova's elected successor to Munteanu: RETAINED

```json
{"Vasile Tofan":0.42,"Dumitru Alaiba":0.15,"Igor Grosu":0.18,"Cristina Gherasimov":0.07,"Andrei Spînu":0.035}
```
Sum **.855**, from the actual July 4 snapshot. The resolution gate remains the **first person elected by Parliament** after Munteanu's resignation, confirmed officially or reliably; nomination, acting service, and confidence-election scheduling do not qualify.

No eligible local July 5 Moldovan candidate match was found. Targeted MCP reporting still supplies no presidential nominee or confidence election before Monday's consultations:

- **Evenimentul Zilei, 2026-07-05 08:01**, says the names most often floated are **Dan Perciun and Vasile Tofan**, but neither commented. It repeats Perciun's earlier warning about ill-reputed Telegram channels and describes social-media/youth support, not a PAS nomination or new governing-party endorsement: https://evz.ro/primele-nume-vehiculate-ca-potentiali-candidati-pentru-functia-de-sef-al-guvernului-de-la-chisinau.html . This does not justify treating the old denied Perciun rumor as an official candidate or displacing a supported current outcome.
- **Logos Press, 2026-07-05**, quotes Democracy at Home leader Vasile Costiuc mentioning Tofan as a possible candidate but criticizing the technocrat model and saying **“the same fate awaits Tofan”**; it is commentary, not clear party support for him: https://logos-pres.md/en/news/kostyuk-named-a-potential-candidate-for-prime-minister/ .
- **Cotidianul, 2026-07-05 12:48**, repeats MAN leader Ion Ceban's rhetorical demand that **Igor Grosu** assume governing responsibility while MAN boycotts consultations: https://cotidianul.md/en/34082/Ion-Ceban-asks-MAN-deputies-not-to-participate-in-the-consultations-for-the-new-government-and-urges-Igor-Grosu-to-take-over-the-position-of-prime-minister.-You-will-be-afraid--you-will-assume-the-government./ . This is not PAS support, a Sandu nomination, or an election.
- **Jurnal.md, 2026-07-05 22:21**, and **Telex, 2026-07-05**, confirm the MAN boycott/early-election demand without naming a nominee: https://www.jurnal.md/ro/news/67cc88a15163dab5/man-boicoteaza-consultarile-convocate-de-maia-sandu-pentru-desemnarea-unui-nou-premier-membrii-vor-alegeri-anticipate.html and https://telex.md/2026/07/05/man-solicita-alegeri-anticipate-si-anunta-boicotarea-consultarilor-cu-presedinta/ .

Yesterday's **PDSE party support for Grosu** remains the materially stronger candidate evidence and was already incorporated in Grosu's July 4 rise to .18. Today's items do not add comparable new governing-party support or an actual Sandu choice. **Next:** Monday July 6 consultations, Sandu's actual nominee, new named PAS/coalition-party backing, and finally Parliament's confidence election.

### q754639 — UK party leader's exact dual announcement: RETAINED

```json
{"Rupert Lowe":0.39,"Jeremy Corbyn":0.31,"Zarah Sultana":0.055,"Nigel Farage":0.025,"Ed Davey":0.015}
```
Sum **.795**. Exact gate: a current UK party leader publicly announces **between July 1 and July 9 inclusive both** plans to resign from the Commons **and** to stand in the resulting by-election, corroborated contemporaneously by BBC, Guardian, or Al Jazeera.

The July 5 exact dual-announcement MCP query returned zero articles. Local six hits were duplicates or different events. The new substantive Farage item, **Reuters/Straits Times, 2026-07-05**, says he denies wrongdoing after referral to the standards commissioner; a possible 10-day suspension could trigger a **recall petition/by-election**, not an announced voluntary resignation-and-recontest plan: https://www.straitstimes.com/world/europe/uks-farage-denies-rules-broken-after-report-of-undeclared-benefits . Al Jazeera likewise reports undeclared-benefits allegations, not either required announcement: https://www.aljazeera.com/news/2026/7/5/reform-uks-farage-failed-to-disclose-funds-from-convicted-criminal-report . An Indian Bankipur by-election item is unrelated. **Next:** one report that actually combines both actions for a party leader within the window; broader leader/MP news remains nonqualifying.

### q263626 — Initial May bilateral US trade-deficit leader: RETAINED

```json
{"Taiwan":0.36,"Vietnam":0.32,"Mexico":0.14,"China":0.055,"Thailand":0.035}
```
Sum **.91**. The source/gate is the **initial May 2026 BEA/Census individual-country trade-balance table**, excluding regional groupings. Zero eligible local July 5 articles matched `trade deficit`, `Census Bureau`, or `Bureau of Economic Analysis`. Tomorrow's **July 7 schedule is not data**, and no MCP search was wasted trying to turn a release date into a result. April balances, revised rows, and aggregate/advance goods figures remain nonqualifying. **Next:** the actual initial July 7 country tables.

### q107473 — UK university with most qualifying FOI investigations: RETAINED

```json
{"University College London":0.82,"University of Leicester":0.055,"King's College London":0.035,"Queen Mary University of London":0.025,"London School of Economics and Political Science":0.02}
```
Sum **.955**. Required evidence is the **nationwide Al Jazeera/Liberty Investigates comparison using university FOI disclosures**, covering student investigations for pro-Palestine activism from **October 2023 through November 2025**, available by July 31, and identifying the highest count. Zero eligible local `Liberty Investigates`, `pro-Palestine`, `Freedom of Information`, or qualifying nationwide comparison hits appeared. No MCP no-event search was spent on this unchanged longer-dated item. Prior UCL counts are a forecast rationale, not the missing current nationwide ranking. **Next:** the exact source/window comparison and its numerical leader.

### q279946 — Foreign-firm record US IPO as of July 10: RETAINED

```json
{"SK Hynix":0.58,"Alibaba Group":0.39}
```
Sum **.97**, from the actual July 4 snapshot (superseding July 3 and earlier records). Resolution compares **proceeds raised**, not market valuation; actual announced pricing/share sales may qualify before trading. Two targeted July 5 MCP searches still found no actual final offer terms.

- **Economy Tribune, 2026-07-05 17:33**, repeats a filing-based maximum **17.79 million new common shares** and estimated **KRW 45.4534tn**, schedules bookbuilding July 6, final pricing July 9, and Nasdaq listing July 10, and explicitly says final proceeds depend on **offer price, issue volume, and exchange rate**: https://www.economytribune.co.kr/news/articleView.html?idxno=3903250 . The common-share ceiling is not an ADS count; no feasible ADS/common ratio was supplied, so no conversion was invented.
- **Fortune/Bloomberg, 2026-07-05 13:48 ET**, calls this week's listing **$29bn** and says it **may** be the biggest foreign first-time US share sale; Nasdaq trading remains expected July 10 and ADR/Korean-share convertibility is still unclear: https://fortune.com/2026/07/05/sk-hynix-us-stock-listing-nasdaq-29-billion-micron-ai-boom-chips/ . This is prospective sizing/market context, not an announced final price and final share volume.

Reuters's earlier 2.5%/roughly $26.5bn estimate remains an estimate, not proceeds. No new offer-price range, final ADS ratio, final share count, upsizing/downsizing, or completed pricing supports changing the latest .58/.39 calibration. **Next:** actual Monday bookbuild developments only if they supply terms, then July 9 final price/volume/ADS ratio and gross-proceeds comparison against Alibaba's $25bn.

### q902592 — NFL-approved Seahawks purchaser: RETAINED

```json
{"Todd Boehly-led group":0.38,"Aditya Mittal and Wyc Grousbeck-led group":0.30,"Vinod Khosla-led group":0.15}
```
Sum **.83**. Required event is the first Seattle Seahawks sale **formally approved by NFL owners during 2026**, identified officially or by reliable contemporaneous reporting. The only eligible local Seahawks hit was a July 3 World Cup stadium/sports item; zero Boehly, Mittal/Grousbeck, or Khosla transaction hits appeared. No broad no-event MCP search was needed. Bidder interest, LOIs, or selection without owners' approval do not qualify. **Next:** actual NFL owners' approval and the approved group's identity.

### q666563 — Chinese official holding qualifying Jo Yong Won talks: RETAINED

```json
{"Liu Haixing":0.42,"Cai Qi":0.20,"Wang Yi":0.14,"Wang Wentao":0.07,"Wang Yajun":0.04}
```
Sum **.87**. The exact gate is **KCNA as reported by Reuters** identifying the senior Chinese official actually holding talks with **Jo Yong Won in Pyongyang July 1–15 inclusive**. Zero eligible local exact `Jo Yong Won`/`Jo Yong-Won` matches appeared, and the July 5 exact MCP query returned only the Xi–Kim message article.

The local July 5 Straits Times headline is **“Xi says he is ready to work with Kim for ‘stable’ China-North Korea ties: KCNA”**: https://www.straitstimes.com/asia/east-asia/xi-says-he-is-ready-to-work-with-kim-for-stable-china-north-korea-ties-kcna . Its substance is a **July 1 thank-you message from Xi to Kim Jong Un**, referring to their June summit and general stable relations. It names neither Jo Yong Won nor any in-window Jo talks. The local article is explicitly tagged **AFP**, not Reuters; in any event it independently fails the Jo/talks counterpart predicate. June's Xi visit and prior embassy/banquet events are also outside the required event window. No candidate reweight was inferred from general bilateral goodwill. **Next:** Reuters carrying KCNA with both Jo and the named Chinese official in qualifying July 1–15 Pyongyang talks.

### q442417 — Noul's July mainland-China landfall province: RETAINED

```json
{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}
```
Sum **.91**. Zero eligible local `Noul` matches were found. Bavi remains a separate named storm, and **Maysak** over Guangxi in the July 5 official warning is neither Noul nor Bavi. No Noul formation, NMC track, or official July mainland-China landfall existed by cutoff. The conditional market needs genuine province probabilities and meaningful unallocated/void mass, not a manufactured no-storm outcome. **Next:** actual Noul formation and official track, then NMC-reported mainland landfall.

## Latest effective 11-qid reconciliation

| qid | Effective state after review | Sum | Disposition |
|---|---|---:|---|
| q76066 | Tofan .42 / Alaiba .15 / Grosu .18 / Gherasimov .07 / Spînu .035 | .855 | July 4 retained |
| q754639 | Lowe .39 / Corbyn .31 / Sultana .055 / Farage .025 / Davey .015 | .795 | June 24 retained |
| q263626 | Taiwan .36 / Vietnam .32 / Mexico .14 / China .055 / Thailand .035 | .91 | June 24 retained |
| q213487 | Probation .58 / Imprisonment .37 / Fine .025 / Home detention .015 | .99 | **July 5 accepted** |
| q107473 | UCL .82 / Leicester .055 / KCL .035 / Queen Mary .025 / LSE .02 | .955 | June 24 retained |
| q279946 | SK Hynix .58 / Alibaba Group .39 | .97 | July 4 actual record retained |
| q902592 | Boehly .38 / Mittal-Grousbeck .30 / Khosla .15 | .83 | June 24 retained |
| q666563 | Liu .42 / Cai .20 / Wang Yi .14 / Wang Wentao .07 / Wang Yajun .04 | .87 | June 24 retained |
| q446236 | Fujian .38 / Zhejiang .32 / Guangdong .165 / Hainan .02 / Guangxi .01 | .895 | **July 5 accepted** |
| q66613 | Zhejiang .40 / Fujian .39 / Guangdong .075 / Hainan .03 / Guangxi .015 | .91 | **July 5 accepted** |
| q442417 | Guangdong .38 / Hainan .22 / Fujian .18 / Zhejiang .08 / Guangxi .05 | .91 | June 24 retained |

## Exact MCP search log — total 8

Every call used `from_date=2026-07-05`, `to_date=2026-07-05`, `max_results=10`; all returned items used were marked published July 5.

1. `Moldova July 5 2026 Maia Sandu consultations prime minister nominee Igor Grosu PDSE PAS Vasile Tofan Dumitru Alaiba Cristina Gherasimov Andrei Spinu Dan Perciun official support Monday July 6` — **5 chunks** (EVZ, Logos Press, Jurnal, Telex, Cotidianul). No nomineeelection; candidate commentary and MAN boycott only. q76066 retained.
2. `Typhoon Bavi July 5 2026 latest JTWC forecast track west China Taiwan Philippines Luzon Fujian Zhejiang Guangdong landfall July 10 July 11 July 12 National Meteorological Center` — **6 chunks** (Focus Taiwan, NCHMF/Vietnam.vn items, China.com, Japan Times, Philstar). Established west-northwest movement, later northwest/Taiwan–East China scenarios, low South China Sea risk; no mainland landfall. Used with search 7 for both Bavi revisions.
3. `SK Hynix July 5 2026 ADR IPO bookbuilding July 6 offer price July 9 shares ADS ratio final terms proceeds record $25 billion SEC F-1 filing` — **2 chunks** (Economy Tribune, Fortune/Bloomberg). Repeated maximum/estimated size and schedule; no actual final terms. q279946 retained.
4. `UK party leader July 5 2026 announce resign House of Commons MP contest resulting by-election Rupert Lowe Jeremy Corbyn Zarah Sultana Nigel Farage Ed Davey standards investigation resignation BBC Guardian Al Jazeera` — **no articles**. Local Farage recall investigation did not meet either announcement element. q754639 retained.
5. `Hannah Dugan July 5 2026 sentencing memorandum prosecution defense recommendation prison probation home detention fine July 8 Milwaukee federal court obstruction sentence` — **1 chunk**, Law & Crime's new dueling sentencing memos, serious-sentence prosecution request, defense time-served request, and 16-month average comparator. q213487 revised once.
6. `Jo Yong Won July 5 2026 talks Pyongyang Chinese official KCNA Reuters Xi ready work with Kim stable China North Korea ties Liu Haixing Cai Qi Wang Yi Wang Wentao Wang Yajun` — **1 chunk**, the AFP/Straits Times Xi–Kim general-message report. No Jo or qualifying talks; q666563 retained.
7. `Bavi July 5 2026 China landfall forecast Zhejiang Fujian Shanghai province East China Sea north northeast Taiwan CWA JMA NMC Chinese province evacuation July 11` — **5 chunks** (Focus Taiwan, Shangguan/NetEase, China Times, NCHMF/VTV content, China Daily). Explicit direct-Zhejiang and Taiwan-then-Fujian alternatives, no evacuation totals or actual mainland landfall; Maysak warning kept distinct. q446236 and q66613 each revised once.
8. `SK Hynix $29 billion US listing July 5 2026 Bloomberg 17.79 million new common shares ADR ADS ratio final offer size price range bookbuilding July 6 actual terms` — **1 chunk**, Fortune/Bloomberg prospective $29bn listing context and unresolved ADR convertibility; no final price/volume/ADS ratio. q279946 retained without duplicate submission.

**Review complete: 11 scoped active qids, 3 accepted revisions, 8 no-ops, 8 targeted searches, 0 submission failures, 0 duplicate submissions.**
