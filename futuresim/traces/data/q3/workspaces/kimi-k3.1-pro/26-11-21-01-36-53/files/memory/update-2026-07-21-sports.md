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

[The Gymternet, July 20](https://thegymter.net/2026/07/20/everything-you-need-to-follow-the-2026-commonwealth-games/) establishes that the men's team final/individual qualification starts **Friday July 24**, with Australia, Canada, Cyprus, England, Scotland and Wales in the 17:30 subdivision, and lists complete expected rosters. [Gymnastics Canada, July 20](https://gymcan.org/canadas-artistic-gymnasts-ready-to-begin-competition-at-the-2026-commonwealth-games/) officially reaffirms the men's five—Jordan Carroll, René Cournoyer, Félix Dolci, William Émard and Ethan Ikeda—and readiness for competition beginning July 24, but announces no result or medal. Dolci is Canada's leading international contender.

The Gymternet roster still contains Max Whitlock even though [BBC, July 13](https://www.bbc.com/sport/gymnastics/articles/cm2jljwnz1lo) directly confirms his hand-injury withdrawal; the earlier withdrawal already reflected in England .55 is not reversed by a stale roster entry. Swimming reports and generic Games optimism are not men's gymnastics medals or form. No final standings exist yet.

### q179451 — First West Indies bowler to an innings five-for in the Tarouba Test

Retained exhaustive forecast, sum **1.000**:

```json
{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.20,"Jomel Warrican":0.14,"Kemar Roach":0.12}
```

The [July 18 Select squad report](https://trinidadexpress.com/sports/local/emrit-challenges-select-xi/article_9bff4a38-26c5-4691-ae10-74ca43e81b22.html) contains Warrican but not Seales, Shamar Joseph, Alzarri Joseph or Roach. Warrican took one wicket during Pakistan's 455-4 declaration in the warm-up, not five in a Test innings; Seales and the other principal pace candidates supplied no new actual warm-up performance or official Test XI. The opening Test begins July 25, so its first five-wicket haul remains future. No shorthand such as “Shamar” was submitted, and no Test XI/five-for was inferred from a Select match.

### q918398 — Official F1 venue replacing Bahrain

Retained, sum **0.850**, residual **0.150**:

```json
{"Portimão":0.44,"Baku":0.15,"Imola":0.13,"Barcelona-Catalunya":0.08,"Istanbul":0.05}
```

[GPblog, July 21](https://www.gpblog.com/en/analysis/why-formula-1-abandoned-bahrain-as-millions-hang-on-qatar-and-abu-dhabi-decision) says Bahrain will not return and FOM told teams so. Crucially, the same report says **no replacement has yet been officially confirmed**, multiple contingency plans remain alive, Portimão remains strongest if another race is required, and a second Baku race is under discussion. This does not satisfy the exact gate of Formula One's first official post-May-1 announcement naming the replacement host circuit. The Portimão lead is therefore retained without promoting a contingency to an announcement.

### q449245 — Commonwealth men's javelin final gold

Retained, sum **0.950**, residual **0.050**:

```json
{"Rumesh Tharanga Pathirage":0.33,"Arshad Nadeem":0.25,"Neeraj Chopra":0.17,"Anderson Peters":0.15,"Keshorn Walcott":0.05}
```

### q970163 — Commonwealth men's javelin overall qualification topper

Retained independently of q449245, sum **0.945**, residual **0.055**:

```json
{"Rumesh Tharanga Pathirage":0.32,"Arshad Nadeem":0.235,"Neeraj Chopra":0.18,"Anderson Peters":0.15,"Keshorn Walcott":0.06}
```

[July 21's on-the-ground Glasgow diary](https://www.hindustantimes.com/sports/others/glasgow-diary-city-awaits-cwg-buzz-as-athletes-trickle-in-101784626931027.html) says Pathirage had **not yet arrived** in Glasgow and repeats his Rome Diamond League **92.62m** win; Sri Lanka's manager calls him the gold hope. This confirms the known form already incorporated on July 15, not a fresh throw or qualification result. [July 13–14 Nadeem reporting](https://www.telecomasia.net/blog/exclusive-pakistan-s-arshad-nadeem-targets-commonwealth-games-title-defence-amid-rising-competition/) confirms his preparation and planned Swiss tune-up, with earlier 83.05m Riyadh and 86.40m Gumi results. A direct July 15–21 Swiss/results search found no actual meeting outcome, so no later performance was fabricated. The broader July 21 Indian-athletics optimism article contains no new men's-javelin form and was not used to boost Chopra generically.

The final remains a separate six-throw competition from overall qualification; their nonidentical Chopra/Nadeem/Walcott weightings are preserved rather than synchronized.

## API receipts and final reconciliation

Five `submit_forecasts` calls all returned **`Prediction recorded`** for the exact bare numeric qids and payloads above:

- **810891:** Besiktas .62 / Al Hilal .12 / Fenerbahce .08 / Al Ittihad .06 / San Diego FC .04.
- **162316:** Liverpool .50 / Arsenal .40.
- **696503:** Paris Saint-Germain .58 / Liverpool .17 / Arsenal .085 / Manchester City .05 / Manchester United .035.
- **920782:** West Indies .33 / Pakistan .38 / Draw .29.
- **988210:** Justin Langer .42 / Stephen Fleming .22 / Jonathan Trott .16 / Richard Dawson .05 / Mike Hesson .02.

At final inspection `/agent/predictions/2026-07-21.json` contained **5 total rows / 5 unique qids**, all five owned accepted records and exactly one row per qid. A programmatic comparison found **EXACT=True** for every accepted manifest outcome map, **0 archive rows** for each of the six retained owned qids, finite nonnegative values, 1–5 genuine outcomes per payload and sums <=1. The active/blank-truth market statuses remained unchanged at final inspection.

The accepted-only JSON contains no rejected or planned write. No prediction archive or `market.csv` was manually edited, no other desk's manifest was changed, and no off-desk qid—including the explicitly excluded 872/149/339/617/981 families—received a submission. No `next_day` call or delegation occurred.
