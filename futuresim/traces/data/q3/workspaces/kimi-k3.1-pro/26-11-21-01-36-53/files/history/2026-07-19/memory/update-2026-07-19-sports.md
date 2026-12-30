# Sports desk ledger — 2026-07-19

## Scope and reconstruction

- Evidence cutoff **2026-07-19 inclusive**. Used **25 targeted `mcp__forecast__search_news` calls** and filtered local `articles/YYYY/MM/DD/articles.jsonl`; no native web and no `next_day`.
- Read the actual `market.csv` and reconstructed chronological latest-wins across the 25 prediction files predating today's submissions, rather than relying on `my_prediction`. All **33 owned qids** were present, active (`is_resolved=False`) and had blank ground truth.
- Did not submit any parent/near-desk qid, including q605397, q875467, q918398, q903529, q126882, q709570, q202511, q844962, q971524, q565579 or q988210. Did not modify `market.csv`, prediction files or other desk manifests.
- Result: **7 accepted updates + 26 retained = all 33 reviewed**. Seven first-attempt API successes, no duplicate submissions and no API failures. Accepted-only manifest: `/agent/workspace/memory/accepted-2026-07-19-sports.json`.

## Seven accepted updates

### q131869 — India's first fifty in the Zimbabwe T20I series

Exact accepted payload, sum **0.930**:

```json
{"Abhishek Sharma":0.28,"Vaibhav Sooryavanshi":0.25,"Ishan Kishan":0.18,"Tilak Varma":0.13,"Shreyas Iyer":0.09}
```

Latest actual schedule is Harare on **July 23, 25 and 26**, not a match already played. CricketAddictor's July 19 expected XI has Abhishek and Vaibhav opening, Ishan at three, Shreyas four and Tilak five; it also says Vaibhav is expected to retain an opening role after a poor England debut. ABP independently confirms Shreyas captain, VVS Laxman's temporary coaching role and the three-match schedule. The shift is deliberately moderate because the XI is projected, not an official team sheet. No India's-England ODI score was substituted, and no first fifty has been invented. Sources: [CricketAddictor](https://cricketaddictor.com/cricket-news/vaibhav-sooryavanshi-next-match-full-schedule-match-details-and-playing-xi-461609/), [ABP](https://news.abplive.com/sports/cricket/zimbabwe-vs-india-t20i-series-team-india-leaves-as-vvs-laxman-takes-charge-head-coach-not-gautam-gambhir-1857334).

### q259249 — Sindhu's furthest individual round at the Asian Games

Exact accepted payload, sum **1.000**:

```json
{"Quarterfinals":0.30,"Round of 16":0.16,"Semifinals":0.28,"Final":0.24,"Round of 32":0.02}
```

Sindhu beat world No. 3 and reigning world champion Akane Yamaguchi **21-17, 21-17 in 50 minutes**, winning the Japan Open Super 750. This follows two other 2026 semifinal runs and supports moving the full future Asian Games distribution toward later rounds while retaining early-exit mass. Her first completed win over Yamaguchi in four years and recovered attacking form are material; her continuing injury-management comments and 0-10 record against An Se Young prevent a winner-or-bust forecast. `Final` is a furthest-round outcome, not a fabricated Japan-to-Asia champion resolution. Sources: [Sportstar result](https://sportstar.thehindu.com/badminton/pv-sindhu-japan-open-2026-final-score-result-yamaguchi-match-report/article71240594.ece), [India Today form history](https://www.indiatoday.in/sports/badminton/story/pv-sindhu-japan-open-title-akane-yamaguchi-end-drought-2951154-2026-07-19), [Sportstar interview](https://sportstar.thehindu.com/badminton/pv-sindhu-japan-open-winner-interview/article71242111.ece).

### q259947 — British MotoGP main race

Exact accepted payload, sum **0.890**:

```json
{"Marc Marquez":0.34,"Jorge Martin":0.22,"Ai Ogura":0.16,"Marco Bezzecchi":0.09,"Raul Fernandez":0.08}
```

GPOne July 19 reports a routine knee-wound check,continued home rehabilitation for the fractured left clavicle, and Bezzecchi's recent assurance that he will be on the Silverstone grid. This is stronger participation evidence than yesterday's merely `not ruled out`; his main-race win probability rises only .02, remaining below his pre-crash estimate because fitness is not proven mobile. No race or qualifying result was assumed. Source: [GPOne](https://www.gpone.com/en/2026/07/19/motogp/bezzecchis-medical-check-up-and-hes-already-back-home.html).

### q475441 — Hungarian GP final practice

Exact accepted payload, sum **0.880**:

```json
{"Kimi Antonelli":0.29,"Charles Leclerc":0.22,"Lewis Hamilton":0.16,"George Russell":0.11,"Lando Norris":0.10}
```

The official Belgian report establishes Antonelli first, **Leclerc second**, Verstappen third and Hamilton fourth; the user-supplied Hamilton-runner-up shorthand was not used. Leclerc's pace and Antonelli's explicit Hungary-specific warning that Ferrari will be very strong at the higher-downforce Hungaroring justify adding Leclerc prominently. Russell's DNF was collision-related and Norris retains nonzero mass despite his P7. Residual **0.120** covers Verstappen, Piastri and the rest. This is a separate FP3 distribution, not the race forecast. Sources: [Formula 1 race report](https://www.formula1.com/en/latest/article/antonelli-beats-leclerc-to-belgian-grand-prix-win-to-extend-title-lead-as-russell-retires.MAqSJSgXvRP6dLbwiRbWI), [Hungary-specific Ferrari assessment](https://scuderiafans.com/kimi-antonelli-warns-ferrari-will-be-extremely-strong-at-hungarian-gp-after-spa-victory/), [Formula 1 team comments](https://www.formula1.com/en/latest/article/what-the-teams-said-race-day-in-belgium-2026.4Z1G8I8Y5QKDKGeCBDlbIX).

### q594916 — Hungarian GP winner

Exact accepted payload, sum **0.870**:

```json
{"Kimi Antonelli":0.30,"Charles Leclerc":0.22,"Lewis Hamilton":0.16,"George Russell":0.10,"Lando Norris":0.09}
```

Same direct Hungary evidence as above, with a distinct winner distribution and **0.130 residual** for Verstappen, Piastri and others. Antonelli remains favorite after his sixth win, but Ferrari's circuit fit and Leclerc nearly winning at Spa reduce him from .39. Russell's collision DNF is not treated as a mechanical race-pace failure; Norris's podium-capable underlying pace and McLaren upgrades preserve a named place. Belgian GP results were not copied as a Hungarian result. Sources as q475441.

### q617889 — Vozinha's next club

Exact accepted payload, sum **0.345**:

```json
{"Inter Miami":0.28,"Colo-Colo":0.02,"Avaí":0.015,"Ceará":0.015,"Atlético Goianiense":0.015}
```

TVN Chile July 19 reports **Santiago Mele**, not Vozinha, has agreed to join Colo-Colo on a one-year loan with purchase option, and says Vozinha never advanced beyond an offer. La Tercera's interview also has Vozinha's agent calling the contacts preliminary and stressing guaranteed playing time. Colo-Colo therefore falls from .42 to .02; no Vozinha signing is declared. Inter Miami stays .28 rather than inheriting Colo-Colo's mass, while the larger **0.655 residual** reflects other Venezuelan, Brazilian, South American and global possibilities. Sources: [TVN](https://www.tvn.cl/deportes/futbol-nacional/no-sera-vozinha-detallan-que-colo-colo-llego-a-acuerdo-santiago-mele-), [La Tercera](https://www.latercera.com/el-deportivo/noticia/representante-de-vozinha-aclara-las-dudas-sobre-el-futuro-del-arquero-hubo-contactos-con-colo-colo/).

### q969395 — St Jude Championship winner

Exact accepted payload, sum **0.500**:

```json
{"Scottie Scheffler":0.14,"Cameron Young":0.12,"Matt Fitzpatrick":0.10,"Wyndham Clark":0.08,"Ryan Fox":0.06}
```

Fox's Open win is form evidence, not a St Jude result. PGA Tour's official accounting gives him **750 FedExCup points**, a rise of 38 places to **21st**, and a career-best OWGR **22nd**; Cameron Young was runner-up and Scheffler T4. Fox consequently enters the five named slots, Young rises .02, and Hovland moves into the genuine wider-field residual, not to a declared zero. The full **0.500 residual** preserves the large future playoff field and avoids star-only concentration. Sources: [PGA Tour points and payouts](https://www.pgatour.com/article/news/betting-dfs/2026/07/19/points-and-payout-see-what-each-player-earned-at-british-open-royal-birkdale), [official Open report](https://www.theopen.com/latest/ryan-fox-wins-the-open-day-four-report).

## Twenty-six retained forecasts

Each map below is the actual latest-wins forecast reconstructed before today's accepted writes.

| qid | Retained exact outcomes and sum | Review reason |
|---|---|---|
| **805635** | Braves .28, Cubs .23, Rays .18, Dodgers .13, Astros .06 = **.880** | MLB July 19 confirms Houston's general pitching priority and current suitor reporting still names Rays/Dodgers/Braves/Phillies; no completed Skubal trade or direct new Skubal-specific odds. Conditional field retained, no no-trade outcome invented. |
| **855662** | Cincinnati .80, US Open .13, DC .005, Los Cabos .001 = **.936** | Latest public comeback plan remains Cincinnati. Muchova's surgery/Canadian Open withdrawal is not an Alcaraz return declaration. |
| **449245** | Pathirage .33, Nadeem .25, Chopra .17, Peters .15, Walcott .05 = **.950** | No Commonwealth javelin final or material new own-event field/fitness evidence. Nominations are not results. |
| **970163** | Pathirage .32, Nadeem .235, Chopra .18, Peters .15, Walcott .06 = **.945** | Separate qualification-first criterion; no qualification has occurred. Retained independently of q449245. |
| **108618** | Arsenal .25, Man City .22, Man United .14, PSG .14, Real Madrid .10 = **.850** | No completed permanent Bruno Guimaraes transfer. The La Masia/World Cup lead is unrelated. |
| **160265** | Fenerbahce .34, Man United .235, Newcastle .175, Milan .135, Arsenal .05 = **.935** | No completed Watkins move. England-France World Cup coverage is not transfer evidence. |
| **770763** | Man City .34, Liverpool .28, Arsenal .10, Chelsea .075, Tottenham .075 = **.870** | No completed Konsa permanent signing; breakout-player article does not establish a move. |
| **450664** | Juventus .82, Inter .07, Man United .05, Atletico .03 = **.970** | No confirmed permanent Emiliano Martinez transfer. Conditional on leaving; no no-transfer destination invented. |
| **45561** | England .55, Canada .27, Au
[...truncated]