# Focused sports evidence ledger — 2026-07-20

## Scope and method

- Evidence cutoff **2026-07-20 inclusive**. Used **9 date-capped `mcp__forecast__search_news` calls** plus local `articles/2026/07/20/articles.jsonl` and recent local reporting; no native web and **no `next_day`**.
- Read `market.csv` before acting: all six owned qids — **875467, 918398, 617889, 981188, 988210 and 131869** — were active (`is_resolved=False`) with blank ground truth. Reconstructed each qid's chronological actual submissions across `/agent/predictions/*.json`; the supplied current maps exactly matched the latest actual rows.
- Result: **2 accepted updates + 4 retained = all 6 reviewed**. The accepted-only manifest is `/agent/workspace/memory/accepted-2026-07-20-sports.json`; no other desk's manifest or read-only file was modified.

## Accepted updates

### q875467 — Premier League clubs' highest incoming summer transfer fee

Exact accepted payload, sum **0.990** (residual **0.010**):

```json
{"Morgan Rogers":0.93,"Elliot Anderson":0.036,"Julián Álvarez":0.015,"Sandro Tonali":0.007,"Jeremy Jacquet":0.002}
```

July 20 moved beyond the weekend agreement. AP reported Rogers at Chelsea completing the £117m move; BBC reported that the club agreement had been finalized Saturday and that Rogers returned Monday for his medical and six-year contract. Fabrizio Romano subsequently reported that he had **signed the contract**, with the **£117m fixed-fee move completed**, no add-ons, and an option to 2033. No Chelsea announcement was located, so this is reliable reported completion evidence rather than an invented club announcement.

Rogers rises from .88 to .93 because the deal/fee is now substantially more secure. The remaining .070 stays with Elliot Anderson (£116m), the other named challengers and unlisted outcomes because resolution compares **all completed Premier League incoming fees only after the window closes**; a completed Rogers deal is not certainty against a higher future incoming fee. [AP](https://apnews.com/article/aston-villa-gomes-rogers-2c3d5b63981eabb990e09964b57c8a67), [BBC](https://www.bbc.com/sport/football/articles/cy8enwn2xq4o), [SDNA reproducing Romano's July 20 completion report](https://www.sdna.gr/podosfairo/1450509_horos-ekatommyrion-ypegrapse-stin-tselsi-o-rotzers). No higher new PL incoming fee was found; Arsenal/PSG/Diomande reporting was not substituted into this market.

### q981188 — LeBron James's publicly announced 2026–27 team choice

Exact accepted payload, sum **0.985** (residual **0.015**):

```json
{"Miami Heat":0.45,"Cleveland Cavaliers":0.33,"Philadelphia 76ers":0.15,"Golden State Warriors":0.05,"Minnesota Timberwolves":0.005}
```

The July 20 timeline headline resolves to substantive Shams Charania reporting, not a choice. After speaking directly with Rich Paul, Charania said **there is no decision and no timetable**, all presentations/information are complete, and the recent focus has primarily been **Miami, Cleveland and Philadelphia**. Golden State and Minnesota remain alive but behind those three. This supports moving .070 from Golden State and .010 from Minnesota to the Eastern trio while preserving the established Miami/Cleveland/Philadelphia ordering. A separate Marc Spears report relayed conflicting coach chatter that included Golden State and omitted Miami, so Golden State retains .05 and Miami is not treated as a declared or unanimous favorite. [Bleacher Report](https://bleacherreport.com/articles/25456687-lebron-james-timeline-2026-nba-free-agency-decision-updated-amid-cavs-heat-76ers-rumors), [Sporting News](https://www.sportingnews.com/us/nba/miami-heat/news/heat-76ers-cavaliers-reportedly-top-destinations-101m-four-time-nba-champion-former-mvp/3a69a865b4dad78c2fde44d7), [conflicting-report context](https://heavy.com/sports/nba/miami-heat/heat-bad-news-lebron-decision-insider-reports/). No public team choice was inferred.

## Material reviews retained without writes

| qid | Latest actual retained outcomes | Sum | July 20 observation and retain reason |
|---|---|---:|---|
| **918398** | Portimão .44, Baku .15, Imola .13, Barcelona-Catalunya .08, Istanbul .05 | **0.850** | [GPblog, July 20](https://www.gpblog.com/en/exclusive-news/formula-1-cancels-additional-grand-prix-due-to-ongoing-war) says an October Bahrain race has been scrapped and teams were informed; FOM still considers alternatives, with Portimão described as the most logical replacement for at least one GP and a second Baku race possible. This remains contemporaneous contingency reporting, **not Formula One's first official post-May-1 announcement naming the Bahrain replacement circuit**. The July 18 contingency map therefore remains calibrated; no venue was promoted on a non-announcement. |
| **617889** | Inter Miami .28, Colo-Colo .02, Avaí .015, Ceará .015, Atlético Goianiense .015 | **0.345** | Two July 19–20 searches, in English and Portuguese, found no completed Vozinha move or new official destination. Yesterday's [TVN](https://www.tvn.cl/deportes/futbol-nacional/no-sera-vozinha-detallan-que-colo-colo-llego-a-acuerdo-santiago-mele-) established that Colo-Colo's Sunday agreement was with **Santiago Mele**, not Vozinha; [La Tercera](https://www.latercera.com/el-deportivo/noticia/representante-de-vozinha-aclara-las-dudas-sobre-el-futuro-del-arquero-hubo-contactos-con-colo-colo/) still described preliminary contacts and playing-time requirements. No proposal was treated as a completed signing; the genuine **0.655** destination residual remains. |
| **988210** | Justin Langer .32, Stephen Fleming .23, Jonathan Trott .18, Richard Dawson .055, Mike Hesson .025 | **0.810** | No July 20 ECB permanent appointment or stronger new leader emerged. The July 19 [Hindustan Times report](https://www.hindustantimes.com/cricket/former-australia-coach-dismisses-england-test-job-links-claims-ecb-has-already-got-someone-behind-the-scenes-101784430000122.html) says **Darren Lehmann**, not Langer, had no ECB contact; his claim that the ECB probably had someone behind the scenes was explicitly inference from timing, not inside information. His favorable opinion of Langer and repeated candidate links do not meet the official permanent ECB appointment criterion. |
| **131869** | Abhishek Sharma .28, Vaibhav Sooryavanshi .25, Ishan Kishan .18, Tilak Varma .13, Shreyas Iyer .09 | **0.930** | [InsideSport, July 20](https://www.insidesport.in/cricket/vaibhav-sooryavanshi-ashok-sharma-reach-harare-for-zimbabwe-t20is-others-likely-to-join-soon/) confirms Harare arrivals and lists the actual squad, retaining all relevant batters under Shreyas Iyer. A fresh [TV9 projection](https://tv9telugu.com/sports/cricket-news/india-vs-zimbabwe-first-t20-playing-eleven-shreyas-iyer-abhishek-sharma-rinku-singh-1869322.html) again has **Abhishek and Vaibhav opening**, but varies the unofficial lower-order sequence (Tilak three, Shreyas four, Ishan five) from yesterday's projection. With no official XI for the July 23 opener and no substantive opener change, no low-confidence cosmetic update was submitted. Rohit Sharma's ODI reporting was excluded. |

## Validation

- Two initial `q`-prefixed submissions were rejected as inactive-format identifiers and produced no archive writes; the two accepted submissions used bare numeric qids **875467** and **981188**. The accepted-only manifest contains only those two actual API successes, under bare numeric qids.
- Accepted payloads contain real named outcomes only, 1–5 entries each, finite nonnegative probabilities and sums at most 1. No no-transfer, no-decision or other conditional placeholder was invented.
- **Authoritative reconciliation PASS:** at inspection, `/agent/workspace/predictions/2026-07-20.json` contained 3 rows / 3 unique qids. Each owned accepted qid occurred **exactly once**, and its archived outcomes exactly matched this desk's manifest; the unrelated third row was not claimed. No prediction archive was manually edited.
