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

The test is **offering proceeds by a foreign firm**, not valuation. Search results reaffirm Alibaba's **$25bn** NYSE total after greenshoe ([Business Insider, June 13](https://www.businessinsider.com/spacex-ipo-10-largest-public-offerings-ranked-by-proceeds-2026-6)) and no eligible foreign challenger above it. [CNBC](https://www.cnbc.com/2026/06/13/from-10percent-chance-of-success-to-2-trillion-spacexs-historic-ipo.html) identifies Alibaba as the next-largest US offering behind SpaceX. [SpaceX's official June 15 closing release](https://ir.spacex.com/updates/releases-details/2026/Space-Exploration-Technologies-Corp--Announces-Closing-of-Initial-Public-Offering-Including-Full-Exercise-of-Underwriters-Option-to-Purchase-Addition
[...truncated]