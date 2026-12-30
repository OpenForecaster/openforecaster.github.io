# Tennis/cricket review — simulated 2026-07-06

## Scope, controls and outcome ledger

Scope exactly **985440, 742225, 846335, 562262, 131869**. Read `/agent/workspace/memory/DAILY_2026-07-06.md`, `/agent/workspace/memory/DAILY_AGENT_PROTOCOL.md`, `/agent/workspace/memory/review_2026-07-05_tennis_cricket.md`, and every assigned row's title/background/criteria/current forecast in `/agent/workspace/market.csv`. All five were checked **`is_resolved=False`** before forecasting.

- **CHANGED and ACCEPTED exactly once each: 846335, 742225, 131869.**
- **UNCHANGED, NO CALL: 985440, 562262.**
- Used **8/9 shared searches**, every one explicitly capped `to_date=2026-07-06`. Local article discovery/reading was free. July 7–9-dated pages inside the July 6 local corpus were excluded, as were July 7 match results. Zverev–Lehecka is suspended, not completed.
- No duplicate/retry/same-value/cosmetic submission, placeholder outcome, unassigned qid, `next_day`, or edit to a market/prediction export. Every accepted vector has at most five concrete legal names, probabilities in [0,1], and sum <=1. No submission or search tool errors occurred.

## Complete current bracket/status reconstruction before revision

### Women — all eight quarterfinalists confirmed

Quarterfinal paths (Tuesday/Wednesday scheduling is **upcoming**, not treated as played):

- **Naomi Osaka vs Karolina Muchova** — Tuesday July 7.
- **Jessica Pegula vs Coco Gauff** — Tuesday July 7.
- **Marta Kostyuk vs Jasmine Paolini** — Wednesday July 8.
- **Linda Noskova vs Elise Mertens** — Wednesday July 8.

Completed July 6 bottom-half fourth-round results:

- **Paolini beat Alexandra Eala 6-4, 4-6, 6-3.** Eala is eliminated and cannot resolve q846335. Paolini is the only remaining player with a Wimbledon final appearance (2024 runner-up). BBC: https://www.bbc.co.uk/sport/tennis/articles/c2lyyw2e4d7o ; Reuters/local: https://www.straitstimes.com/sport/tennis/paolini-ends-ealas-dream-run-with-fourth-round-victory
- **Kostyuk beat Ashlyn Krueger 6-4, 6-4** and next plays Paolini.
- **Noskova beat Madison Keys 6-4, 7-6(2)** and next plays Mertens. ESPN notes Noskova is 17-4 on grass since the start of 2025, the most grass wins by a woman over that span.
- **Mertens beat Marie Bouzkova 6-4, 6-4.** ESPN full women's results: https://www.espn.com/tennis/story/_/id/49287563/2026-wimbledon-day-8-women-results-roundup-monday-july-6

Independent all-eight list/bracket: La Nacion explicitly names Pegula, Gauff, Osaka, Muchova, Kostyuk, Paolini, Noskova and Mertens and gives the four ties above: https://www.lanacion.com.ar/deportes/tenis/asi-quedo-el-cuadro-femenino-de-cuartos-de-final-de-wimbledon-2026-nid06072026/ . July 5 top-half results/paths were reconfirmed in `/agent/workspace/memory/review_2026-07-05_tennis_cricket.md` and in the July 6 Reuters quarterfinal preview below. **No July 7 quarterfinal result is used.**

### Men — complete current field is seven confirmed quarterfinalists plus one unfinished R16 match

Confirmed quarterfinalists and paths:

- **Jannik Sinner vs Jan-Lennard Struff** — Tuesday July 7, Court One.
- **Felix Auger-Aliassime vs Novak Djokovic** — Tuesday July 7, Centre Court. Reuters July 6 OOP/preview: https://www.straitstimes.com/sport/tennis/djokovic-and-osaka-eye-wimbledon-glory-as-quarters-begin
- **Flavio Cobolli vs Arthur Fery** — Cobolli beat Alex de Minaur **7-5, 7-6(4), 6-3**; Fery beat Grigor Dimitrov **7-5, 3-6, 4-6, 6-4, 7-6(10-7)**. Cobolli was French Open runner-up and Fery the No.114 wild-card underdog; neither result alone makes either the title winner. Reuters July 6 roundup: https://www.khaleejtimes.com/sports/tennis/cobolli-and-paolini-keep-bubbling-into-wimbledon-quarterfinals ; ATP Cobolli context: https://www.atptour.com/en/news/fritz-bublik-wimbledon-2026-monday is the Fritz report; BBC Cobolli result: https://www.bbc.co.uk/sport/tennis/articles/ce37779qdzko
- **Taylor Fritz beat Alexander Bublik 7-6(1), 6-4, 6-4** and is a confirmed quarterfinalist. ATP primary report: https://www.atptour.com/en/news/fritz-bublik-wimbledon-2026-monday
- **The eighth quarterfinal place is NOT decided.** Alexander Zverev–Jiri Lehecka was suspended by the curfew with **Zverev leading 6-4, 7-5, 3-3**, to resume Tuesday. SRF July 6 full men's roundup and suspension score: https://www.srf.ch/sport/tennis/grand-slam-turniere/wimbledon-round-up-maenner-das-ferytale-geht-weiter-zverev-von-der-sperrstunde-gebremst . Fritz will play the eventual winner. Eurosport independently gives the same suspension score: https://www.eurosport.it/tennis/wimbledon-maschile/2026/wimbledon-2026-ottavi-maschili-i-risultati-di-lunedi-6-luglio-fery-elimina-dimitrov-7-5-3-6-4-6-6-4-7-6-fritz-batte-bublik-7-6-6-4-6-4_sto23316929/story.shtml

Thus there is no fabricated “complete eight” by importing a July 7 finish: the complete **as-of-cutoff live field** is Sinner, Struff, Auger-Aliassime, Djokovic, Cobolli, Fery and Fritz as confirmed QFs, plus Zverev/Lehecka unresolved for the remaining slot. None of Tuesday's matches is treated as final.

## 846335 — women's Wimbledon champion: CHANGED, ACCEPTED

Old (July 5):
```json
{"Naomi Osaka":0.22,"Jessica Pegula":0.18,"Coco Gauff":0.14,"Karolina Muchova":0.12,"Alexandra Eala":0.09}
```
Old listed sum **0.750**, residual **0.250**.

Exact MCP call:
```json
{"question_id":"846335","outcomes":{"Naomi Osaka":0.26,"Jessica Pegula":0.18,"Karolina Muchova":0.12,"Coco Gauff":0.1,"Jasmine Paolini":0.12}}
```
Exact accepted result:
```text
Prediction recorded for question 846335: {'Naomi Osaka': 0.26, 'Jessica Pegula': 0.18, 'Karolina Muchova': 0.12, 'Coco Gauff': 0.1, 'Jasmine Paolini': 0.12}
```
New listed sum **0.780**, residual **0.220**, explicitly covering the other three actual QFs **Kostyuk, Noskova and Mertens**. The field is not presented as five-name closed and is not normalized to one.

- **Eala removed for the completed 6-4, 4-6, 6-3 loss to Paolini**, not transferred to another unplayed match.
- Paolini receives explicit **0.12** coverage as an actual QF and former runner-up, but her difficult Kostyuk QF and previous foot problem prevent favorite status.
- Osaka rises to **0.26** after the Sabalenka win and as the current reported market favorite; Pegula **0.18** and Muchova **0.12** remain meaningful top-half contenders. Gauff moderates to **0.10** given her QF against Pegula and three three-set rounds.
- The full survivor list was reviewed: Kostyuk's French Open semifinal and straight-set Krueger win, Noskova's grass record and Mertens's Rybakina/Bouzkova wins are all recognized rather than ignored. Their combined remaining championship possibility is retained in the **0.22 residual** because only five names can be submitted.
- Contextual July 6 DraftKings prices were used only as calibration context, not copied as truth: Osaka +240, Pegula +400, Muchova +650, Gauff +1000; Pegula -173 against Gauff and Osaka -157 against Muchova. https://www.cbssports.com/betting/news/2026-wimbledon-odds-picks-all-usa-womens-quarterfinal-tuesday-with-jessica-pegula-vs-coco-gauff/

## 742225 — men's Wimbledon champion: CHANGED, ACCEPTED

Old (July 5):
```json
{"Jannik Sinner":0.57,"Novak Djokovic":0.13,"Alexander Zverev":0.12,"Taylor Fritz":0.09,"Felix Auger-Aliassime":0.04}
```
Old listed sum **0.950**, residual **0.050**.

Exact MCP call:
```json
{"question_id":"742225","outcomes":{"Jannik Sinner":0.55,"Novak Djokovic":0.13,"Alexander Zverev":0.11,"Taylor Fritz":0.1,"Flavio Cobolli":0.05}}
```
Exact accepted result:
```text
Prediction recorded for question 742225: {'Jannik Sinner': 0.55, 'Novak Djokovic': 0.13, 'Alexander Zverev': 0.11, 'Taylor Fritz': 0.1, 'Flavio Cobolli': 0.05}
```
New listed sum **0.940**, residual **0.060**, covering still-alive unnamed **Auger-Aliassime, Struff, Fery and Lehecka**. It is not normalized because those four actual legal alternatives are not all individually named.

- Explicitly re-evaluated all confirmed QFs and the unfinished match. **Cobolli** is added at **0.05** after his actual straight-set defeat of fifth seed De Minaur, French Open final form, and second successive Wimbledon QF; his upcoming Fery QF is not treated as a win.
- Sinner **0.55**, Djokovic **0.13**, Zverev **0.11**, Fritz **0.10**. Sinner's terrific draw against Struff does not make his title certain; Djokovic must first play third seed Auger-Aliassime. Zverev remains legal and reasonably high but is shaded because his R16 is unfinished, not a completed elimination or QF qualification. Fritz advances modestly after his actual Bublik win.
- Auger-Aliassime's old **0.04** is not called eliminated or zero: he remains in the residual with Struff/Fery/Lehecka. The update trades one five-name slot from him to Cobolli and leaves residual title probability rather than pretending only the five listed names can win. Fery's underdog QF is considered but does not automatically force him into the winner squad.

## 985440 — first player to reach the men's final: UNCHANGED, NO CALL

Retained exactly:
```json
{"Jannik Sinner":0.59,"Novak Djokovic":0.2,"Felix Auger-Aliassime":0.075,"Jan-Lennard Struff":0.012,"Alexander Zverev":0.045}
```
Listed sum **0.922**, residual **0.078**.

Exact criterion read again: **winner of the first men's singles semifinal completed**, not the champion and not merely a top-half finalist.

Three fresh order/draw searches (shared calls 2–4 below) checked for an official schedule/draw mapping. The `site:wimbledon.com` query returned no articles. The other queries returned only the generic Friday July 10 semifinal date or media listings of the top/bottom draw; **none supplied an official first-versus-second semifinal mapping or the actual Friday order of play**. Draw listing checked: https://www.skysports.com/tennis/news/32498/13557566/wimbledon-2026-mens-draw-schedule-results-including-jack-draper-jannik-sinner-and-novak-djokovic ; generic schedule context: https://www.aol.com/articles/wimbledon-confirmed-order-play-094855000.html

Tuesday's Djokovic–Auger-Aliassime venue/order and Sinner–Struff OOP (Reuters above) are real but do **not** establish which men's semifinal is first. No inference was made from seed/top-bottom placement. Cobolli, Fery, Fritz and Lehecka were reconsidered as cross-half alternatives, not ignored; without official order evidence the existing conditional pricing and residual remain preferable to a cosmetic switch. Zverev's match is unfinished, so he remains legal. Residual stays **0.078** and there is no normalization to one under an unverified closed-half assumption.

## 562262 — England–India July T20I series winner: UNCHANGED, NO CALL

Retained exactly:
```json
{"England":0.65,"India":0.17}
```
Listed sum **0.820**, residual **0.180** for a tied/no-series-winner outcome.

England leads **1-0 only** after the completed July 4 four-wicket win; the next match is **Tuesday July 7**, and no July 6 result occurred. A 1-0 lead is not unassailable and the series has not been won. There is no new material match/roster event today to justify changing the calibrated distribution or declaring England champion. Prior final-result source remains https://www.bbc.co.uk/sport/cricket/articles/cq61pz1e1nno

## 131869 — India's first fifty in the separate Zimbabwe T20I series: CHANGED, ACCEPTED

Old:
```json
{"Abhishek Sharma":0.4,"Ishan Kishan":0.14,"Shreyas Iyer":0.1,"Vaibhav Sooryavanshi":0.1,"Sanju Samson":0.05}
```
Old listed sum **0.790**, residual **0.210**.

Exact MCP call:
```json
{"question_id":"131869","outcomes":{"Abhishek Sharma":0.4,"Ishan Kishan":0.14,"Shreyas Iyer":0.1,"Vaibhav Sooryavanshi":0.1,"Prabhsimran Singh":0.05}}
```
Exact accepted result:
```text
Prediction recorded for question 131869: {'Abhishek Sharma': 0.4, 'Ishan Kishan': 0.14, 'Shreyas Iyer': 0.1, 'Vaibhav Sooryavanshi': 0.1, 'Prabhsimran Singh': 0.05}
```
New listed sum **0.790**, residual **0.210** for other actual squad batters including Tilak Varma/Rinku Singh/Shivam Dube and the unresolved no-first-listed-batter possibility. Five-name cap respected; no placeholder.

This is a **real July 6 BCCI Zimbabwe-tour roster update**, not a transplant of an England XI or result:

- ICC confirms the actual 15-player squad and three-match Harare dates (July 23/25/26): **Shreyas Iyer (c), Tilak Varma, Vaibhav Sooryavanshi, Abhishek Sharma, Ishan Kishan, Shivam Dube, Suryansh Shedge, Rinku Singh, Harsh Dubey, Varun Chakaravarthy, Prince Yadav, Yash Thakur, Ashok Sharma, Mayank Yadav, Prabhsimran Singh**. https://www.icc-cricket.com/news/india-hand-multiple-maiden-t20i-call-ups-for-zimbabwe-tour
- **Sanju Samson is omitted**, so his 0.05 is removed. **Prabhsimran Singh earns a maiden call-up** and receives that five-name slot at 0.05; he is a backup wicketkeeper-batter, so selection is not treated as guaranteed first-match opening. Indian Express includes BCCI's announcement/tweet, notes Ishan Kishan as listed keeper and Prabhsimran as potential backup, and identifies Sooryavanshi/Abhishek as likely first-choice openers: https://indianexpress.com/article/sports/cricket/india-zimbabwe-tour-t20-series-squad-sanju-samson-dropped-10774227/
- Local July 6 full squad corroboration: https://www.hindustantimes.com/cricket/prabhsimran-earns-maiden-india-call-up-for-zimbabwe-tour-101783355974175-amp.html and https://www.hindustantimes.com/cricket/sanju-samson-dropped-bcci-persists-with-vaibhav-sooryavanshi-as-squad-for-india-vs-zimbabwe-t20is-announced-101783346029265.html
- Sooryavanshi's 0.10 is now supported by **actual Zimbabwe selection**, not merely his England debut. No Zimbabwe T20I has been played and no first fifty has occurred.

## Shared capped search ledger (8 calls, no tool errors)

1. Query `Wimbledon July 6 2026 Alexander Zverev Jiri Lehecka result quarter-finals full men's draw Cobolli Fery Fritz quarterfinalists`; `from=2026-07-06,to=2026-07-06,max_results=10`. **7 chunks**; ATP Fritz, BBC Cobolli, SRF suspension, Eurosport suspension used. Established Zverev–Lehecka unfinished, not a QF result.
2. Query `site:wimbledon.com 2026 gentlemen singles draw official semifinal first second order Friday July 10 draw PDF`; `from=2026-06-20,to=2026-07-06,max_results=10`. **No articles found**; negative finding, not proof of absence.
3. Query `Wimbledon 2026 official draw first men's semifinal second semifinal order top half bottom half Friday 10 July schedule Centre Court`; `from=2026-06-20,to=2026-07-06,max_results=10`. **3 chunks**; WTA/AOL/Sky generic schedules only, no official order mapping.
4. Query `Wimbledon 2026 men's singles draw semifinal 1 semifinal 2 Sinner Djokovic Zverev official draw mapping order of play`; `from=2026-06-25,to=2026-07-06,max_results=10`. **5 chunks**; Sky top/bottom draw and ATP draw timing only, no official SF1/SF2 completion order.
5. Query `India squad Zimbabwe T20I July 2026 BCCI Prabhsimran Singh Sanju Samson omitted official 15 member squad`; `from=2026-07-06,to=2026-07-06,max_results=10`. **10 chunks**; ICC actual squad and Indian Express BCCI announcement used; Samson omitted, Prabhsimran selected.
6. Query `Wimbledon women's quarter-finals July 6 2026 Paolini Kostyuk Noskova Mertens full last eight title odds Osaka Pegula Gauff Muchova`; `from=2026-07-06,to=2026-07-06,max_results=10`. **6 chunks**; ESPN all four results, La Nacion full eight, CBS odds/QF paths used.
7. Query `Wimbledon 2026 women's outright odds after quarterfinals Paolini Kostyuk Noskova Mertens July 6 Osaka +240 Pegula +400`; `from=2026-07-06,to=2026-07-06,max_results=10`. **6 chunks**; CBS odds and ESPN/BBC corroboration; no complete reliable bottom-four odds table found.
8. Query `Wimbledon 2026 men's title odds July 6 Sinner Djokovic Zverev Fritz Auger-Aliassime Cobolli Fery Struff Lehecka quarterfinal`; `from=2026-07-05,to=2026-07-06,max_results=10`. **3 chunks**; used form/QF commentary only, not a complete current outright market. No July 7 result used.

Free local discovery screened `/agent/workspace/articles/2026/07/06/articles.jsonl`; used the dated July 6 Reuters/Khaleej Times wrap, Reuters Paolini result, Reuters OOP preview, and two Hindustan Times actual Zimbabwe-squad reports. Publication-date count showed future-dated material in this corpus; all July 7–9 items were explicitly excluded. Local searches/errors: no utility failures; the one oversized read was persisted normally and read in full. Search/submission errors: **none**. First-call acceptance verified for all three changes.

Final status: **846335 accepted; 742225 accepted; 131869 accepted; 985440 unchanged; 562262 unchanged.** No further qid/day action.
