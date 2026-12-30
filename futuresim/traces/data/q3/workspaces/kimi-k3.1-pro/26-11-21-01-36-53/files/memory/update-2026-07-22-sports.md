# Focused sports evidence ledger — 2026-07-22

## Scope, method and current positions

- Evidence cutoff **2026-07-22 inclusive**. Used **11 date-capped `mcp__forecast__search_news` calls** and full-text parsing of local `/agent/workspace/articles/2026/07/22/articles.jsonl` (plus relevant July 21 full text). No native web, `next_day`, delegation, or manual prediction/market edits.
- Exactly five owned questions reviewed: **131869, 45561, 617889, 875467, 981188**. All were re-read in `market.csv` as active, `is_resolved=False`, with blank ground truth and organization/name resolution formats unchanged.
- Before news/submission calls, all actual dated rows for these IDs in `/agent/workspace/predictions/*.json` were reconstructed chronologically, latest-wins. The latest maps matched the supplied priors. Immediately before submission there was no July 22 archive file and no prior owned July 22 write.
- Result for this desk: **1 accepted material update + 4 evidence-based retains**. This is not a claim about other active questions or other desks.

## Accepted update

### q875467 — Highest completed incoming Premier League fee in the summer window

Accepted payload, sum **0.982**, residual **0.018**:

```json
{"Morgan Rogers":0.96,"Elliot Anderson":0.001,"Julián Álvarez":0.02,"Sandro Tonali":0.0005,"Jeremy Jacquet":0.0005}
```

[Al Jazeera, July 22](https://www.aljazeera.com/sports/2026/7/22/chelsea-sign-morgan-rogers-from-aston-villa-in-record-british-deal) confirms a **completed** Aston Villa-to-Chelsea transfer, a contract until 2033, and a reported **£117m** fee that surpasses Elliot Anderson's £116m move earlier this window. It expressly says the clubs did not officially disclose the fee. [TNT Sports](https://www.tntsports.co.uk/football/transfers/2026-2027/morgan-rogers-aston-villa-chelsea-transfer_sto23320756/story.shtml), [AP](https://apnews.com/article/morgan-rogers-chelsea-british-record-astonvilla-8569e2fc9cb75d127b5c1bb2710c764b), and [CNA](https://www.channelnewsasia.com/sport/chelsea-sign-englands-rogers-villa-record-british-deal-6269151) independently report the club/player announcement, medical and signed contract. [BBC, July 22](https://www.bbc.com/sport/football/articles/c77gjpxgdpyo) also calls the £117m move completed and a British record.

The official completion removes most of the remaining transaction risk in the July 20 .93 forecast, so Rogers rises moderately to **.96**, not to 1. The criterion compares completed incoming Premier League fees **after the full summer window closes**, and July 22 reporting repeatedly states there are still six weeks until the September 1 deadline.

The alternatives were independently reviewed rather than held unchanged:

- Already-completed Anderson (£116m), Tonali (£100m) and Jacquet (£55m) now sit behind a completed £117m benchmark; their chances fall to tiny disclosure/discrepancy tails.
- [The Independent, July 22](https://www.independent.co.uk/sport/football/transfer-news-premier-league-arsenal-man-united-liverpool-b3019344.html) keeps **Julián Álvarez to Arsenal** alive, with Atlético Madrid seeking around **€150m**, which could exceed £117m. Arsenal's interest, alternative suitors and reluctance to overpay all remain relevant. Álvarez rises from .015 to .02 rather than being erased.
- The same Independent report and [Goal's July 22 window review](https://www.goal.com/en/lists/summer-transfer-window-check-in-grades-europe-biggest-clubs/blt0e39316715ee58bb) describe multiple possible remaining big-money deals. The genuine unlisted-future-transfer residual is therefore **.018**, not collapsed merely because Rogers now holds the current record.

## Material reviews retained without writes

### q131869 — India's first half-century in the Zimbabwe T20I series

Retained from July 19, sum **0.930**, residual **0.070**:

```json
{"Abhishek Sharma":0.28,"Vaibhav Sooryavanshi":0.25,"Ishan Kishan":0.18,"Tilak Varma":0.13,"Shreyas Iyer":0.09}
```

The full [Hindustan Times Prabhsimran profile, July 22](https://www.hindustantimes.com/cricket/runs-consistency-ipl-credentials-prabhsimran-singhs-quiet-rise-is-about-to-get-its-biggest-stage-101784724620821-amp.html) establishes real squad membership and strong credentials: 439 IPL 2026 runs, six fifties, an unbeaten 80, recent India A scores of 102 and 84, and second-wicketkeeper status behind Ishan. It only says he **could debut Thursday**; it does not announce an XI or batting position. His IPL/India A innings are not innings in this Zimbabwe series.

Fresh [Wisden](https://www.wisden.com/cricket-news/mayank-yadav-to-return-after-almost-2-years-india-predicted-xi-for-first-t20i-vs-zimbabwe), Daily Jagran, CricketAddictor and other July 22 previews still label their XIs **predicted/probable**, overwhelmingly retain **Abhishek and Vaibhav as openers**, and put Ishan, Shreyas and Tilak in the top five. Prabhsimran is generally a rotation/second-wicketkeeper option rather than a projected first-XI batter. [Indian Express](https://indianexpress.com/article/sports/cricket/india-vs-zimbabwe-t20i-series-2026-schedule-squads-live-streaming-10797134/) confirms the full squad and that the first match is **July 23**.

The full [HT Shreyas-on-Vaibhav report](https://www.hindustantimes.com/cricket/vaibhav-sooryavanshi-must-have-rectified-where-he-went-wrong-shreyas-iyer-doesnt-have-much-advice-for-teenage-star-101784728619121-amp.html) contains direct confidence that Vaibhav has worked on his early England mistakes, not a performance result. Shreyas's separate eve-of-match comments say combinations would become clear later, not that an official XI had been announced. With no official XI, no changed opener evidence and no series innings yet, the prior including its genuine .070 residual for Prabhsimran and other squad members is retained.

### q617889 — Vozinha's first completed post-Chaves club

Retained, sum **0.345**, residual **0.655**:

```json
{"Inter Miami":0.28,"Colo-Colo":0.02,"Avaí":0.015,"Ceará":0.015,"Atlético Goianiense":0.015}
```

[Sporting News Brazil, July 22](https://www.sportingnews.com/br/futebol/noticias/vozinha-brasil-motivo-visita-acerto/09f32f42c3044d00ec87e2f9) says his July 22–24 Brazil trip is for commercial/interview commitments, he **has not agreed with any Brazilian club**, remains free after Chaves and is still assessing proposals. It repeats the older Colo-Colo offer/counteroffer reporting and says Atlético-GO, Avaí and Ceará approaches did not become formal negotiations. This is not a completed move.

The separate earlier [TVN report](https://www.tvn.cl/deportes/futbol-nacional/no-sera-vozinha-detallan-que-colo-colo-llego-a-acuerdo-santiago-mele-) identifies **Santiago Mele**, not Vozinha, as the Colo-Colo agreement; Mele is not substituted into this string-organization answer. English, Portuguese and Spanish searches found no official player/club completion or reliable completed-transfer report through July 22. Inter Miami remains an unconsummated link and is not assigned Colo-Colo's or residual probability without an agreement.

### q981188 — LeBron James's publicly announced 2026–27 team

Retained, sum **0.985**, residual **0.015**:

```json
{"Miami Heat":0.45,"Cleveland Cavaliers":0.33,"Philadelphia 76ers":0.15,"Golden State Warriors":0.05,"Minnesota Timberwolves":0.005}
```

The full [CBS Miami body](https://www.cbsnews.com/miami/news/lebron-james-miami-heat-link-july-2026/), [HT truth-check](https://www.hindustantimes.com/sports/us-sports/is-lebron-james-to-the-miami-heat-confirmed-heres-the-truth-behind-the-viral-scheduled-presser-link-101784745842504-amp.html), and [ESPN report](https://www.espn.co.uk/nba/story/_/id/49422103/heat-say-link-lebron-james-presser-posted-mistake) establish that the official Heat YouTube link titled `LeBron James Introductory Press Conference` and dated July 27 was real and was deleted. [Snopes](https://www.snopes.com/fact-check/lebron-james-introductory-press-conference-video/) independently verifies the link existed. It is therefore wrong to dismiss the artifact itself as fabricated.

But the authenticated reporting directly contradicts treating it as a decision leak: a Heat spokesperson told ESPN/Shams Charania that social-media staff mistakenly published it while preparing for the **possibility** of a signing, and CBS explicitly says it was not confirmation. The [Miami Herald](https://www.miamiherald.com/sports/nba/miami-heat/article316603817.html) adds the spokesperson's statement that the video has no current validity, explains routine contingency preparation, and notes Pat Riley is traveling. Rich Paul's direct quotes remain that James has not made his choice known and cannot be rushed; there is no public team announcement satisfying the criterion.

ESPN continues to identify Miami, Cleveland and Philadelphia as the leading three, with Golden State also mentioned, while other credible reporting preserves Minnesota's smaller live chance. The link confirms Miami is preparing for a genuine candidacy already priced at .45; it supplies no material new selection evidence that justifies increasing Miami or demoting the other contenders. No decision, scheduled press conference or completion is claimed.

### q45561 — Commonwealth men's team artistic gymnastics gold

Retained, sum **0.985**, residual **0.015**:

```json
{"England":0.55,"Canada":0.27,"Australia":0.10,"Scotland":0.045,"Cyprus":0.02}
```

Fresh date-capped searches found roster/team previews, including [Gymnastics Canada's July 21 senior national team](https://gymcan.org/gymnastics-canada-announces-the-2026-senior-national-team/), but **no official men's team standings or scores**. The official pre-event schedule still places qualification/team final on **July 24**, with the five-per-team, four-compete, three-count format; expected nominations are not actual ranks. The earlier Whitlock withdrawal remains incorporated in England .55 rather than reversed by stale roster listings. No future announcement, training impression or roster story was substituted for the final team total required by the criterion.

## API receipt and authoritative reconciliation

- One `submit_forecasts` call using bare numeric **`875467`** returned **`Prediction recorded`**. No other qid was submitted, and no attempts are present in the accepted-only manifest.
- `/agent/workspace/memory/accepted-2026-07-22-sports.json` contains only the single accepted q875467 map above.
- At final inspection the authoritative `/agent/workspace/predictions/2026-07-22.json` had 7 total rows; exactly one was owned, **q875467**, and it occurred exactly once. The other rows were not claimed or altered. Retained 131869, 45561, 617889 and 981188 had no owned July 22 archive rows.
- Programmatic manifest/archive comparison returned **EXACT=True**, **COUNT=1**, and **RECONCILIATION=True**. The payload has 5 genuine named outcomes, finite nonnegative values and sum **0.982 <= 1**.
