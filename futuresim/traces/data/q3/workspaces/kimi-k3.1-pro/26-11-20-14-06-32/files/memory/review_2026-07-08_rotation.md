# July 8 rotation review

Cutoff: **2026-07-08**. Scope exactly **107473, 279946, 446236, 66613, 902592, 981188**. Read `DAILY_2026-07-08.md`, `DAILY_AGENT_PROTOCOL.md`, `review_2026-07-07_rotation.md`, and every complete multiline `market.csv` record, including full resolution criteria and current prediction. All six records were `is_resolved=False` with blank `ground_truth`. No other qid was researched or forecast.

Used exactly **8/8 shared `mcp__forecast__search_news` calls**, all `max_results=10` and capped `to_date=2026-07-08`, plus free local July 8 article discovery. **Two material forecasts changed and each was submitted exactly once and accepted. Four forecasts remain unchanged with zero calls.** No same-value/cosmetic update, placeholder, correction, `next_day`, or edit to read-only market/prediction data.

## Headline changes

- **NO new direct nationwide numerical university ranking was found.** The July 8 searches did not surface the controlling Al Jazeera/Liberty Investigates FOI comparison for October 2023-November 2025. KCL .83 remains probabilistic on the existing nationwide-reporting expectation plus 27-case background, not on an isolated protest or arrest story and not as a resolved answer.
- **Material weather count change:** Chinese maritime/CCTV reporting now gives **more than 3,000 people actually evacuated across Zhejiang** in preparation for Bavi, versus the earlier small island/local counts. This supports 446236 Zhejiang .45 -> .52 and reduces the residual. No mainland-China landfall is established yet.
- **Official path refinement, not a qualifying landfall:** the July 8 official/NMC-attributed band is **Fuqing, Fujian to Wenling, Zhejiang**, or near the Zhejiang-Fujian border on the night of July 11 (with some reports extending into July 12), with an alternative direct Zhejiang landfall. This remains the same broad Zhejiang-Fujian distribution, so 66613 is unchanged rather than cosmetically revised.

## Accepted material submissions

### 446236 — Chinese province evacuating the most people for Bavi by July 11

Criterion: largest **Chinese-authority-reported number actually evacuated in preparation for Bavi** by July 11. Emergency orders alone are not actual counts; Maysak evacuees are excluded.

Old July 7 prediction, named total **0.817**, residual **0.183**:

```json
{"Zhejiang":0.45,"Fujian":0.34,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}
```

New prediction, named total **0.867**, residual **0.133**:

```json
{"Zhejiang":0.52,"Fujian":0.32,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}
```

Exact accepted call:

```text
question_id=446236
outcomes={"Zhejiang":0.52,"Fujian":0.32,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}
```

Exact tool result:

```text
Prediction recorded for question 446236: {'Zhejiang': 0.52, 'Fujian': 0.32, 'Jiangsu': 0.025, 'Guangdong': 0.001, 'Hainan': 0.001}
```

One call, accepted, no retry/error. Arithmetic: **0.52 + 0.32 + 0.025 + 0.001 + 0.001 = 0.867; residual 0.133**.

Evidence:

- [ECNS, July 8, 15:21](https://www.ecns.cn/cns-wire/2026-07-08/detail-ihfhemcv3613009.shtml), citing Zhejiang maritime authorities, reports **more than 3,000 people evacuated from remote islands**, 52 passenger-ferry routes suspended, and the Level-III response. [China Daily carrying CCTV, July 8, 22:09](https://cnews.chinadaily.com.cn/a/202607/08/WS6a4e5a27a310d709c2fbc855.html) independently states **over 3,000 safely evacuated**, with all 205 coastal water-related projects stopped in Zhejiang.
- [Beijing News, July 8, 11:32](https://www.bjnews.com.cn/detail/1783476457129080.html) supplies supporting local detail: almost 1,000 evacuated around Xiaokushan/Shulanghu and 1,324 tourists from the Shengsi islands. It is not summed naively with the provincewide total because it may overlap.
- [Xinhua/Ministry of Emergency Management, July 8, 19:54](https://www.news.cn/politics/20260708/09907dc1aba641b389cfdbe1317b6cca/c.html) activates national Level-IV responses for Zhejiang and Fujian and forecasts landfall Saturday night from **Fuqing to Wenling**. This confirms mobilization in both, but is not itself an evacuation count.
- [Fuzhou News, July 8, 07:23](https://news.fznews.com.cn/fzyw/20260708/2T4R0rnR66.shtml) retains all-Fujian fishing and aquaculture personnel evacuation deadlines of July 9 at 18:00 and July 10 at noon. These are significant upcoming mandatory transfers and preserve Fujian .32, but are orders/deadlines rather than completed person totals.
- [Fujian fisheries authority summary, July 8, 18:06](https://fj.cri.cn/20260708/cc303c26-3b09-ea21-4c96-942f574924af.html) confirms enforcement and provincial guidance, again without a reported completed total. No new Fujian actual person count was found.
- Guangxi's large Maysak flood displacement numbers remain excluded. Guangdong/Hainan retain only token named probability; residual covers other provinces and the possibility no qualifying reported leader is established.

### 981188 — NBA team LeBron James chooses for 2026-27

Criterion: **James's own public announcement of his team choice**, corroborated by reputable reporting. Rumors, odds and Los Angeles renouncing his rights do **not** resolve the question.

Old July 6 prediction, named total **0.96**, residual **0.04**:

```json
{"Cleveland Cavaliers":0.33,"Golden State Warriors":0.24,"Philadelphia 76ers":0.17,"Miami Heat":0.13,"Minnesota Timberwolves":0.09}
```

New prediction, named total **0.98**, residual **0.02**:

```json
{"Cleveland Cavaliers":0.48,"Golden State Warriors":0.16,"Miami Heat":0.15,"Philadelphia 76ers":0.15,"Minnesota Timberwolves":0.04}
```

Exact accepted call:

```text
question_id=981188
outcomes={"Cleveland Cavaliers":0.48,"Golden State Warriors":0.16,"Miami Heat":0.15,"Philadelphia 76ers":0.15,"Minnesota Timberwolves":0.04}
```

Exact tool result:

```text
Prediction recorded for question 981188: {'Cleveland Cavaliers': 0.48, 'Golden State Warriors': 0.16, 'Miami Heat': 0.15, 'Philadelphia 76ers': 0.15, 'Minnesota Timberwolves': 0.04}
```

One call, accepted, no retry/error. Arithmetic: **0.48 + 0.16 + 0.15 + 0.15 + 0.04 = 0.98; residual 0.02**.

Evidence for recalibration, not resolution:

- [Syracuse/Advance Local, July 8, 09:15](https://www.syracuse.com/betting/2026/07/lebron-james-next-team-polymarket-prices-nba-futures-odds.html) gives current Polymarket prices: **Cavs 50%, Warriors 16%, Heat 14%, 76ers 13%, Timberwolves 3%**, then Denver 2%, New York and San Antonio 1% each.
- [Delaware News Journal, July 8, 09:07 ET](https://www.delawareonline.com/story/sports/nba/76ers/2026/07/08/lebron-james-next-team-odds-sixers-lebron-james-rumors/90844926007/) gives independent Kalshi prices: **Cavs 52%, Warriors 16%, Heat 15%, 76ers 13%, Timberwolves 4%**, and Polymarket 50/16/14/14. The two consistent boards and sharp Cavs/Philadelphia movement are material versus the stale July 6 distribution.
- [Hoops Rumors citing ESPN, July 8](https://www.hoopsrumors.com/2026/07/lebron-james-rumors-cavs-heat-sixers-warriors-lakers-exit.html) reports a Cleveland reunion “vibe,” while Philadelphia, Denver, Minnesota and Golden State still believe they are in contention; Shams Charania describes a Cleveland/Miami/Philadelphia hierarchy. This supports retaining Miami and Philadelphia near parity and not blindly copying every market tick.
- [Sporting News, July 8](https://www.sportingnews.com/us/nba/los-angeles-lakers/news/lakers-make-official-lebron-james-free-agency-decision/85be62a0835da6dabd2fbebe) reports the Lakers formally renounced James's free-agent rights. This reinforces his already-known non-return to Los Angeles, not a new team selection.
- No James announcement choosing a team was found. Residual **0.02** covers Denver and all other unnamed alternatives. There are five real team names only.

## Reviewed but unchanged — zero submissions

### 107473 — UK university with most pro-Palestine disciplinary investigations

Retained exactly, named total **0.96**, residual **0.04**:

```json
{"King's College London":0.83,"University College London":0.07,"London School of Economics":0.03,"University of Leicester":0.02,"University of Oxford":0.01}
```

The sole controlling resolution source is a **nationwide comparative Al Jazeera/Liberty Investigates FOI report** for investigations during October 2023-November 2025, available by July 31. Two July 8 searches returned the [April 20 Liberty Investigates monitoring/surveillance report](https://libertyinvestigates.org.uk/articles/british-universities-paid-security-firm-monitor-pro-palestine-students/), its [Al Jazeera version](https://www.aljazeera.com/news/2026/4/20/uk-universities-pay-to-spy-on-students-social-media-accounts), the [April 22 New Arab follow-up](https://www.newarab.com/news/top-uk-universities-paid-firm-spy-pro-palestine-students) citing **27 KCL disciplinary cases**, and an unrelated activist roundtable. None is the required new nationwide numerical investigations ranking. KCL remains strongly favored but not resolved; no isolated protest, monitoring or arrest item was substituted for comparative FOI data.

### 279946 — foreign firm with largest US IPO as of July 10

Retained exactly, named total **0.97**, residual **0.03**:

```json
{"Alibaba":0.97}
```

The test is **offering proceeds by a foreign firm**, not valuation. Search results reaffirm Alibaba's **$25bn** NYSE total after greenshoe ([Business Insider, June 13](https://www.businessinsider.com/spacex-ipo-10-largest-public-offerings-ranked-by-proceeds-2026-6)) and no eligible foreign challenger above it. [CNBC](https://www.cnbc.com/2026/06/13/from-10percent-chance-of-success-to-2-trillion-spacexs-historic-ipo.html) identifies Alibaba as the next-largest US offering behind SpaceX. [SpaceX's official June 15 closing release](https://ir.spacex.com/updates/releases-details/2026/Space-Exploration-Technologies-Corp--Announces-Closing-of-Initial-Public-Offering-Including-Full-Exercise-of-Underwriters-Option-to-Purchase-Additional-Shares-2026-RgoR-Y1Vwh/default.aspx) reports $85.7bn proceeds, but SpaceX is a US company and is ineligible for this foreign-firm question. No valuation comparison, SpaceX outcome or invented challenger was added.

### 66613 — province of Bavi's first mainland-China landfall in July

Retained exactly, named total **0.844**, residual **0.156**:

```json
{"Zhejiang":0.52,"Fujian":0.30,"Jiangsu":0.02,"Liaoning":0.003,"Guangdong":0.001}
```

The question is conditional, and **void with no qualifying July landfall**; no invented literal `None` was submitted. [Xinhua, July 8, 23:05](https://english.news.cn/20260708/90afe0de670e4ec5a4561b74bc0dfe8b/c.html) forecasts Saturday-night landfall **between Fuqing, Fujian and Wenling, Zhejiang**. [China News Service, July 8, 13:11](https://www.chinanews.com.cn/sh/2026/07-08/10654986.shtml) says near the **Zhejiang-Fujian border** on the night of July 11-12, with an alternative direct Zhejiang path after moving north east of Taiwan, while stressing uncertainty. This refines but does not materially overturn yesterday's Zhejiang/Fujian distribution.

Bavi entering the **Philippine Area of Responsibility is not Philippines landfall and is not mainland-China landfall** ([Khaleej Times/PAGASA, July 8](https://www.khaleejtimes.com/world/asia/super-typhoon-bavi-enters-philippines-met-bureau-raises-storm-signals-flood-warnings)). Possible Taiwan landfall/brush likewise does not count. [Reuters/Straits Times, July 8](https://www.straitstimes.com/asia/catastrophic-storms-to-test-chinas-resilience-in-2026-scientists-warn) discusses future arrival in China on July 11 and separately the earlier landfall on Rota, a US Pacific island. Neither establishes the requested Chinese mainland event.

### 902592 — Seahawks ownership group formally approved by NFL owners

Retained exactly, named total **0.74**, residual **0.26**:

```json
{"Aditya Mittal and Wyc Grousbeck group":0.30,"Vinod Khosla group":0.22,"Todd Boehly and Mark Walter group":0.18,"Steve Apostolopoulos group":0.04}
```

Formal **NFL owners' approval** is the only trigger. The fresh search still found only June 29-30 bid-process reports, principally [Seattle Times/Bloomberg, June 29](https://www.seattletimes.com/sports/seahawks/bids-to-buy-seahawks-reportedly-due-monday/), explicitly saying further steps precede any agreement and identifying the known Mittal/Grousbeck, Khosla and Boehly groups. No new official vote, approval, selected buyer or material group change appeared. Bids, trademarks and buyer selection would not be treated as approval; current real group names and residual remain unchanged.

## Shared-search ledger (8/8)

Every call used `max_results=10` and the exact end cap **2026-07-08**.

1. **Apr 1-Jul 8 — `Al Jazeera Liberty Investigates UK universities nationwide FOI highest number students disciplinary investigations pro-Palestine October 2023 November 2025 King's College London numerical ranking universities investigated most`** — three chunks: April 20 monitoring report, April 20 Al Jazeera version, April 22 New Arab KCL/27-case follow-up. No nationwide numerical investigations report found.
2. **Jun 1-Jul 8 — `largest US IPO foreign company record July 2026 Alibaba proceeds rival foreign firm official announcement pricing share sale July 10 SpaceX US company`** — five chunks: SpaceX official closing/Reuters/CNBC and Alibaba $25bn comparison. No qualifying larger foreign-company US IPO found.
3. **Jul 7-8 — `Super Typhoon Bavi July 8 2026 National Meteorological Center NMC updated track landfall forecast Zhejiang Fujian Shanghai Jiangsu Taiwan China eastern coast PAR Philippines`** — nine chunks: Xinhua/NMC response and Fuqing-Wenling landfall band, NMC/CMA expert detail, ECNS Zhejiang count, JMA/Weathernews, JTWC track. All landfall references were forecasts, not completed mainland events.
4. **Jul 7-8 — `台风 巴威 浙江 福建 2026年7月8日 实际 转移 撤离 疏散 人数 应急 防台 渔船 人员 上岸 中国 官方`** — ten chunks: CCTV/Zhejiang >3,000 actual evacuees, Zhejiang/Fujian official responses and Fukien fishing/aquaculture deadlines. No comparable actual Fujian total.
5. **Jun 29-Jul 8 — `Seattle Seahawks sale July 8 2026 NFL owners formal approval vote selected buyer winning bid ownership Mittal Grousbeck Khosla Boehly Walter Apostolopoulos`** — three chunks, all June 29-30 bidding. No formal approval or selected buyer.
6. **Jul 1-8 — `LeBron James official announcement team choice 2026-27 season July 8 2026 Cleveland Cavaliers Golden State Warriors Philadelphia 76ers Miami Heat Minnesota Timberwolves free agency latest`** — eight chunks: July 8 Lakers rights renunciation, ESPN-sourced suitor reporting, Kalshi/Polymarket current prices, earlier AP/CBS candidate lists. No James team-choice announcement.
7. **Apr 1-Jul 8 — `"investigated" "most" students pro-Palestine UK universities "November 2025" FOI "King's College London" Al Jazeera disciplinary investigations number`** — one unrelated April 29 MERIP activist roundtable chunk; no controlling national comparison. This is negative retrieval, not proof about a future report.
8. **Jul 8 only — `巴威 福建 浙江 7月8日 2026 已撤离 已转移 人数 3000人 养殖 渔排 工作人员 上岸 官方 数据`** — nine chunks, duplicating/providing sources for Zhejiang >3,000 and Fujian orders. One Toutiao/Zhejiang Daily item in this result was explicitly timestamped **July 9, 00:02** despite the cap and was excluded from all forecasts.

**Free current-day local-article discovery:** screened `/agent/workspace/articles/2026/07/08/articles.jsonl` by all assigned topic terms and read the full relevant July 8 records. Only Bavi had direct current-day local coverage: the PAGASA/PAR article and Reuters/Straits Times climate/Bavi report above. No current local direct national university FOI ranking, Seahawks vote, eligible foreign IPO challenger or LeBron team announcement was found. Unrelated keyword collisions and NDTV records carrying a later `date_publish` were ignored. Local negatives were not treated as proof of future outcomes.

**Post-cutoff hygiene:** only material dated July 8 or earlier informed predictions. The Search 8 item whose embedded timestamp is **2026-07-09 00:02** was excluded. Taiwan, Guam/Rota and PAR warnings/entry were not counted as mainland landfall. July 11-12 landfall projections and July 9-10 evacuation deadlines were treated as forecasts/plans, not completed events.

## Calls, errors and totals

- **Accepted material qids, exactly one call each:** **446236, 981188**. Exact payloads and results above.
- **Reviewed unchanged, zero calls:** **107473, 279946, 66613, 902592**.
- **Search-tool errors: none. Submission-tool errors: none. Retries/duplicates: none.** Search 7's weak one-chunk result is retrieval, not an error.
- Named totals/residuals: **446236 0.867/0.133; 981188 0.98/0.02; 107473 0.96/0.04; 279946 0.97/0.03; 66613 0.844/0.156; 902592 0.74/0.26**. Every forecast has at most five real names and sum <= 1.0; no placeholder or invalid literal `None`.
- Final accounting: **two accepted updates + four unchanged = six assigned active qids. Zero unassigned qids. No resolved Dugan/Moldova/UK/trade-count topic was touched. No `next_day` or correction call.**
