# Wimbledon / Bavi / Seahawks review — simulated 2026-07-10

## Scope, controls and dispositions

Cutoff is **2026-07-10 only**. Runtime November dates were not evidence. Reviewed exactly **742225, 846335, 66613, 902592**. Read the current multiline `/agent/workspace/market.csv` records (background, resolution criteria, active flags, current prediction), `/agent/workspace/memory/DAILY_AGENT_PROTOCOL.md`, `/agent/workspace/memory/DAILY_2026-07-10.md`, `/agent/workspace/memory/review_2026-07-09_wimbledon_bavi.md` and `/agent/workspace/memory/review_2026-07-09_motor_sports.md`. All four reviewed rows are `is_resolved=False` with blank ground truth.

**Dispositions:** accepted material updates **742225** and **66613**, exactly one forecast call each. Unchanged/no-call: **846335** and **902592**. **8/8 shared news searches**, all with `max_results=10` and explicit `to_date=2026-07-10`. Search errors **0**; submission errors/retries/duplicates/blocked calls **0**. One domain-restricted search returned no articles (negative retrieval, not a tool error or proof of nonoccurrence). **No calls to newly resolved `985440` (Zverev) or `446236` (Zhejiang), and no call to any unassigned/resolved qid. No `next_day` call.** Read-only market/prediction files were not altered.

## 742225 — men's singles champion: UPDATED AND ACCEPTED

Old, sum 1.00:
```json
{"Jannik Sinner":0.6,"Alexander Zverev":0.24,"Novak Djokovic":0.11,"Arthur Fery":0.05}
```

Exact submitted payload:
```json
{"question_id":"742225","outcomes":{"Jannik Sinner":0.78,"Alexander Zverev":0.22}}
```

Exact acceptance result:
```text
Prediction recorded for question 742225: {'Alexander Zverev': 0.22, 'Jannik Sinner': 0.78}
```
The accepted field contains exactly the actual two finalists, two real labels, sum **1.00**, residual **0.00**. Fery and Djokovic are eliminated and both removed; the stale Fery .05 was not renormalized mechanically.

### Completed results and current performance

- **Zverev beat Fery 7-6(0), 6-2, 6-4.** [Irish Times/Guardian, July 10, local archive line 333](https://www.irishtimes.com/sport/tennis/2026/07/10/arthur-ferys-magical-run-ends-with-crushing-wimbledon-defeat-by-alexander-zverev/) says Fery played well into the first-set tiebreak, then Zverev took control with excellent serving and relentless forehand aggression. [Hindustan Times/AP, July 10, local line 1610](https://www.hindustantimes.com/sports/tennis/alexander-zverev-ends-arthur-ferys-run-at-wimbledon-and-will-play-for-2nd-straight-grand-slam-title-101783702450241.html) reports a serve up to 139 mph and confirms Fery is out and Zverev advanced to Sunday's final. The resolved first-semifinal qid was used only to confirm status, not submitted as an active question.
- **Sinner beat Djokovic 6-4, 6-4, 6-4 in 2h20.** [Al Jazeera/AFP, July 10, local line 592](https://www.aljazeera.com/sports/2026/7/10/clinical-sinner-demolishes-djokovic-to-set-up-wimbledon-final-with-zverev) reports completion, 40 winners and only one break point faced. [BBC, July 10, 18:55 BST](https://www.bbc.com/sport/tennis/articles/c04y0pyqk6zo) independently confirms the exact score and final pairing, 16 aces, 40 winners to 15 unforced errors, and no break point offered until midway through the third set. [CNN/AP, July 10, 2:57-2:58 p.m. ET](https://www.cnn.com/2026/07/10/sport/wimbledon-men-semifinals-sinner-zverev) confirms both completed match scores and Sinner-Zverev final.

Thus the second semifinal is **not pending**. The legal live title field is exactly **Sinner/Zverev**; no semifinal loser remains explicitly or residually, and no Sunday champion is assumed.

### Championship probability and calculation

- [Bleacher Report, July 10](https://bleacherreport.com/articles/25453353-wimbledon-tennis-2026-mens-final-bracket-tv-schedule-start-time-and-live-stream) explicitly previews the Sinner-Zverev final and quotes **Sinner -465 at FanDuel**. Raw American-odds conversion: `465/(465+100) = 0.8230088496`; this includes bookmaker margin and is not copied directly. The same report notes Sinner's nine straight wins over Zverev and unbroken sets since round one.
- [Ubitennis/Steve Flink, published and updated July 10, 22:50](https://www.ubitennis.net/2026/07/video-exclusive-why-alexander-zverev-has-a-25-chance-of-beating-sinner-in-the-wimbledon-final/) gives an independent direct assessment of **Zverev 25%**, i.e. Sinner .75. [Tennishead, July 10, 23:00 UK](https://tennishead.net/jannik-sinner-has-noticed-a-change-in-alexander-zverev-recently-ahead-of-their-wimbledon-final/) records a 10-4 Sinner head-to-head lead, nine straight wins and the last six in straight sets, while quoting Sinner on Zverev's improved aggression/confidence.

The final **.78/.22** lies between the .75 expert assessment and the vig-inclusive .823 raw market conversion, allowing for margin while respecting Zverev's strong current serve/form. It is a material post-result title recalibration and an exhaustive two-name normalization, not a same-value or cosmetic field edit.

## 846335 — women's singles champion: UNCHANGED, NO CALL

Carried exactly, sum **1.00**:
```json
{"Karolina Muchova":0.531,"Linda Noskova":0.469}
```

**Muchova and Noskova alone remain legal.** The July 9 completed semifinals remain Muchova over Gauff 6-2, 1-6, 7-6(12-10), and Noskova over Kostyuk 6-4, 6-4. Gauff and Kostyuk were not reintroduced explicitly or residually. The final is scheduled **Saturday July 11**; no final or champion had occurred by the cutoff.

Fresh July 10 checks found no confirmed withdrawal, new diagnosed injury or decisive fitness event:

- [Sports Illustrated, July 10](https://www.si.com/betting/karolina-muchova-vs-linda-noskova-prediction-odds-for-women-s-wimbledon-final-01kx682kderf) quotes **Muchova -122 / Noskova +102**, a two-way no-vig calculation of:
  - raw Muchova `122/(122+100)=0.54954955`; raw Noskova `100/(102+100)=0.49504950`; book sum `1.04459905`;
  - normalized **Muchova .52608659 / Noskova .47391341**, only about .005 from the retained .531/.469.
- [FanDuel Research, July 10](https://www.fanduel.com/research/wimbledon-womens-final-prediction-pick-and-odds-for-muchova-vs-noskova) still lists Muchova as a modest favorite (**-120**) based on grass-court variety, form and experience. [Action Network, updated July 10, 06:13 EDT](https://www.actionnetwork.com/tennis/karolina-muchova-vs-linda-noskova-prediction-pick-odds-womens-wimbledon-final-saturday-july-11) quotes -114/-106 via DraftKings; [Racing Post, published/updated July 10, 16:00](https://www.racingpost.com/sport/tennis-tips/wimbledon/wimbledon-womens-final-predictions-and-odds-muchova-ready-for-belated-major-triumph-in-all-Czech-thriller-aiLVe9g9CH0O/) calls her an ever-so-slight favorite; [Livesport/CTK, July 10](https://www.livesport.cz/zpravy/tenis-wimbledon-wta-dvouhry-ceske-finale-ve-wimbledonu-bude-vyrovnane-tvrdi-bookmakeri-mirnou-favoritkou-je-muchova/ELBiKIbE/) reports a very even match, Tipsport 1.88/2.02, and Noskova looking fresher at the end of her semifinal than an exhausted Muchova.
- [Last Word on Sports, July 10](https://lastwordonsports.com/tennis/2026/07/10/wimbledon-final-prediction-noskova-muchova/) says the key question is whether Muchova is 100% after appearing to labour late in the semifinal. This is observational uncertainty, not a confirmed new injury. [Al Jazeera, July 10, local line 501](https://www.aljazeera.com/sports/2026/7/10/muchova-beats-gauff-in-tie-break-thriller-to-reach-first-wimbledon-final) describes her dive/bruises, grass allergy and 2h35 semifinal but no retirement or final fitness ruling.

Current prices and fitness commentary are consistent with the existing narrow Muchova edge. No material probability change was justified; **zero q846335 submission calls**.

## 66613 — Bavi's first mainland-China provincial landfall: UPDATED AND ACCEPTED

Old, named sum .944, residual .056:
```json
{"Fujian":0.56,"Zhejiang":0.36,"Jiangsu":0.02,"Liaoning":0.003,"Guangdong":0.001}
```

Exact submitted payload:
```json
{"question_id":"66613","outcomes":{"Zhejiang":0.48,"Fujian":0.44,"Jiangsu":0.02,"Liaoning":0.003,"Guangdong":0.001}}
```

Exact acceptance result:
```text
Prediction recorded for question 66613: {'Fujian': 0.44, 'Guangdong': 0.001, 'Jiangsu': 0.02, 'Liaoning': 0.003, 'Zhejiang': 0.48}
```
Five concrete provinces, named sum **.944**, residual **.056**. The remaining residual still covers other provinces/no qualifying July landfall; no forbidden placeholder was supplied.

### Latest dated official track and why the province balance moved

- The [official NMC weather interview, published July 10, 17:52](http://www.nmc.cn/publish/cms/view/193c7732328c43d5bc675d708db35c3e.html) is explicitly titled that Bavi is approaching the Zhejiang-Fujian coast and is expected to land **from Xiapu, Fujian to Wenling, Zhejiang**.
- [China Weather/NMC 18:00 orange warning, published July 10, 18:10:07](http://news.weather.com.cn/2026/07/4711816.shtml) locates the center at **17:00 July 10, 22.2 N / 126.6 E**, about **830 km southeast of the Zhejiang-Fujian border**, still over the northwest Pacific. Maximum wind was 40 m/s, pressure 960 hPa. The current forecast is NW movement at 20-25 km/h and **landfall early July 12 between Wenling, Zhejiang and Xiapu, Fujian**, with no completed mainland landfall stated.
- [Xinhua, July 10, 21:08:26](https://www.news.cn/politics/20260710/a891beba8b104f25a64ebe3a5c3bd1df/c.html) independently reports the NMC 18:00 band and **12 July early-morning** timing. This supersedes the July 10 06:00 bulletin (Fuqing-Wenling, July 11 night) and July 9 band; [China Daily/CCTV, July 10, 17:18](http://cn.chinadaily.com.cn/a/20260710/WS6a50ba60a310d709c2fbced2.html) had already noted the path change and the Xiapu-Wenling range at the 10:00 warning.
- [AP/Hindustan Times, July 10, local line 1827](https://www.hindustantimes.com/world-news/typhoon-bavi-heads-for-china-with-155-kmph-winds-after-50-killed-in-storms-101783678198865.html) say
[...truncated]