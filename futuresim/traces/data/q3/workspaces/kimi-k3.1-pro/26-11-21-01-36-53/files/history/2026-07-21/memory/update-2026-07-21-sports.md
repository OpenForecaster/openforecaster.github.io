# Focused sports evidence ledger — 2026-07-21

## Scope, chronology and method

- Evidence cutoff **2026-07-21 inclusive**. Sources were 16 date-capped `mcp__forecast__search_news` searches plus full-text parsing of `/agent/workspace/articles/2026/07/21/articles.jsonl`; no native web and no `next_day`.
- Exact owned set: **131869, 45561, 179451, 920782, 696503, 988210, 918398, 162316, 810891, 449245, 970163**. All 11 rows were re-read from `market.csv`: active, `is_resolved=False`, blank ground truth. No off-desk qid was reviewed for a write.
- All 30 historical rows in `/agent/predictions/*.json` for these qids were read chronologically using `question_id`, latest-wins. Latest effective maps matched the probabilities supplied for this desk. Immediately before submission, `/agent/predictions/2026-07-21.json` had zero rows and no owned forecast.
- **Result: 5 accepted updates + 6 evidence-based retains = all 11 reviewed.** Accepted-only manifest: `/agent/workspace/memory/accepted-2026-07-21-sports.json`.

## Accepted updates

### q810891 — Mohamed Salah's first post-Liverpool club

Accepted payload, sum **0.920**, residual **0.080**:

```json
{"Besiktas":0.62,"Al Hilal":0.12,"Fenerbahce":0.08,"Al Ittihad":0.06,"San Diego FC":0.04}
```

The substantive article—not merely its headline—changes the destination field. [Al Jazeera, July 21](https://www.aljazeera.com/sports/2026/7/21/salah-to-besiktas-footballs-transfer-window-centre-stage-after-world-cup) says **Besiktas are believed to be leading the candidates**, while carefully qualifying the claimed verbal agreement as social-media reporting. It also preserves Saudi and MLS possibilities and says Salah has not clearly rejected Saudi Arabia. [Daily Sabah, July 21](https://www.dailysabah.com/sports/football/besiktas-renew-salah-pursuit-with-sponsor-backed-ronaldo-model) reports Salah's approval and advanced, sponsor-supported negotiations but also says the club denied a completed agreement and agent commissions had stalled the deal. [Hürriyet](https://www.hurriyet.com.tr/sporarena/besiktastan-salaha-son-teklif-ve-ultimatom-43246356) reports agreement on €10m salary plus €2m bonuses and two years, a final **12% commission offer**, and a response sought by July 22. [Liverpool.com](https://www.liverpool.com/liverpool-fc-news/transfer-news/salah-next-club-odds-besiktas-34329867) reports Besiktas shortened to **-333**, while noting the agent's denial that he knows Salah's destination and the president's statement that negotiations remain ongoing.

Besiktas therefore enters as the clear but far-from-resolved favorite at .62; the previous Saudi/Turkish/MLS leaders are reduced, not erased. Verbal salary approval, a betting favorite and an outstanding agent-fee dispute do **not** meet the completed-senior-contract gate. No no-transfer outcome was invented.

### q162316 — Conditional Bradley Barcola permanent-transfer destination

Accepted payload, sum **0.900**, residual **0.100**:

```json
{"Liverpool":0.50,"Arsenal":0.40}
```

[David Ornstein's July 20 remarks, reproduced by Liverpool.com](https://www.liverpool.com/liverpool-fc-news/transfer-news/liverpool-transfer-news-live-barcola-34317597), say Liverpool really like Barcola and there are **no known active Arsenal movements at present**. PSG would rather retain and renew him, their sale price would be considerably above roughly $155m, and he appears open to moving with two years left on contract. The full [July 21 Al Jazeera report](https://www.aljazeera.com/sports/2026/7/21/salah-to-besiktas-footballs-transfer-window-centre-stage-after-world-cup) puts Barcola among Liverpool's leading Salah-replacement candidates, while also saying Iraola may avoid an immediate replacement and that Barcola is linked with leaving PSG for first-team football.

Under the question's conditional **if he leaves PSG permanently** structure, Liverpool now leads Arsenal .50/.40. PSG's desire not to sell is not converted into a synthetic no-transfer answer; residual is retained for other genuine destinations.

### q696503 — Yan Diomande's permanent destination

Accepted payload, sum **0.920**, residual **0.080**:

```json
{"Paris Saint-Germain":0.58,"Liverpool":0.17,"Arsenal":0.085,"Manchester City":0.05,"Manchester United":0.035}
```

[Fabrizio Romano's July 20 update](https://www.empireofthekop.com/2026/07/20/agreed-personal-terms-fabrizio-hints-at-surprise-liverpool-transfer-twist-on-monday-morning/) confirms PSG personal terms but **no PSG–RB Leipzig agreement**, continuing talks, Leipzig's desire to retain him and more clubs calling. [TEAMtalk, July 21](https://www.teamtalk.com/news/liverpool-arsenal-man-city-yan-diomande-hijack-decision-made-psg-transfer) adds that fresh approaches from **Liverpool, Arsenal and Manchester City** all received the same response—Diomande remains committed to PSG. It says PSG's president has taken control of talks, an agreement is drawing near, Leipzig internally accepts a Paris move is close, and PSG is prepared to pay about €110m.

There is meaningful contrary evidence: [FootballTransfers, July 20](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/psg-drop-yan-diomande-pursuit-as-liverpool-arsenal-boosted) relays Malick Traoré's claim that PSG will pass because of image-rights/representation complexity, while its own report also gives Romano's opposite clear-favourite view. PSG therefore rises from .36 only to **.58**, not to certainty. The current suitor set is reweighted, the EPL alternatives remain, and no permanent club-to-club completion is claimed.

### q920782 — Second Test, West Indies v Pakistan

Accepted exhaustive payload, sum **1.000**:

```json
{"West Indies":0.33,"Pakistan":0.38,"Draw":0.29}
```

[Geo Super's day-three warm-up report, published July 20/21 within the evidence cutoff](https://www.geosuper.tv/latest/58059-pakistan-bowlers-keep-west-indies-xi-under-pressure-after-first-innings-declaration), records **Pakistan 455-4 declared** against West Indies Select, with Azan Awais 100, Babar Azam 100, Shan Masood 70 and Abdullah Fazal 50. The Select side was **268-8**, trailing 187, with Mohammad Ali taking three wickets and Ali Usman and Aamir Jamal two each. This is actual tour preparation evidence at the tour venue, not another Test series.

It modestly reverses the old .36/.34 West Indies/Pakistan ordering to .33/.38. The opponent was a Select XI rather than the senior Test team, the warm-up had not produced a final July 21 result in the indexed evidence, and the target is the **second Test's final result at Queen's Park Oval on August 2–6**; these constraints prevent a large move or treating the warm-up as the Test result.

### q988210 — England men's permanent Test head coach

Accepted payload, sum **0.870**, residual **0.130**:

```json
{"Justin Langer":0.42,"Stephen Fleming":0.22,"Jonathan Trott":0.16,"Richard Dawson":0.05,"Mike Hesson":0.02}
```

[July 21 reporting citing TOI](https://crictoday.com/news/lsg-head-coach-justin-langer-leading-race-england-test-job-rahul-dravid-ravi-shastri-not-in-fray-12185293) calls **Langer the ECB's No.1 choice** and pole-position candidate if terms are finalized. Discussions with ECB bosses were still to start, and his IPL/Hundred commitments remain unresolved; Rahul Dravid and Ravi Shastri were reportedly not approached. [Wisden, July 21](https://www.wisden.com/cricket-news/mark-butcher-the-idea-of-justin-langer-taking-over-as-england-test-head-coach-is-very-funny) independently presents Langer and Fleming as leading contenders while stressing that the next Test series begins August 19; its candidate commentary is not an appointment.

The stronger current leader signal raises Langer from .32 to .42 and trims alternatives. There is still no ECB permanent appointment announcement or reliable report that one has occurred, so the many open-process possibilities remain outside the five names in residual.

## Material reviews retained without writes

### q131869 — First Indian half-century in the Zimbabwe T20 series

Retained from the latest actual July 19 record, sum **0.930**, residual **0.070**:

```json
{"Abhishek Sharma":0.28,"Vaibhav Sooryavanshi":0.25,"Ishan Kishan":0.18,"Tilak Varma":0.13,"Shreyas Iyer":0.09}
```

[AajTak, July 21](https://www.aajtak.in/sports/cricket/story/india-vs-zimbabwe-2026-team-india-first-practice-vaibhav-sooryavanshi-focus-tspok-dskc-2605898-2026-07-21) reports the squad's first Harare practice from BCCI's video, with all players in the nets and no official XI. [NewsBytes, July 21](https://www.newsbytesapp.com/news/sports/indian-team-squad-analysis-for-zimbabwe-t20is/story) projects **Vaibhav and Abhishek opening**, Ishan at three, with Shreyas/Tilak in the middle order. Other July 19–21 projections vary the lower-order sequence but preserve the opening pair. Vaibhav's 42 runs in three England T20Is and Abhishek's prior Harare success do not constitute a new innings result. There is no actual official-XI/opener change sufficient to alter the distribution before the July 23 opener, much less a first series fifty.

### q45561 — Commonwealth men's team gymnastics gold

Retained, sum **0.985**, residual **0.015**:

```json
{"England":0.55,"Canada":0.27,"Australia":0.10,"Scotland":0.045,"Cyprus":0.02}
```

[The Gymternet, July 20](https://thegymter.net/2026/07/20/everything-you-need-to-follow-the-2026-commonwealth-games/) establishes that the men's team final/individual qualification starts **Friday July 24**, with Australia, Canada, Cyprus, England, Scotland and Wales in the 17:30 subdivision, and lists complete expected rosters. [Gymnastics Canada, July 20](https://gymcan.org/canadas-artistic-gymnasts-ready-to-begin-competition-at-the-2026-commonwealth-games/) officially reaffirms the men's five—Jordan Carroll, René Cournoyer, Félix Dolci, William Émard and Ethan Ikeda—and readiness for competition beginning July 24, but announces no result or medal. Dolci is Canada's leading international contend
[...truncated]