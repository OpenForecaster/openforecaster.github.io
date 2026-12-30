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
| **45561** | England .55, Canada .27, Australia .10, Scotland .045, Cyprus .02 = **.985** | Official schedule confirms men's team final July 24. Whitlock strengthens England and Canada's actual Pan Am champion roster is already reflected; no team final result yet. Sources: Commonwealth Sport and Gymnastics Canada. |
| **920782** | West Indies .36, Pakistan .34, Draw .30 = **1.000** | Actual warmup is July 18-21; Tarouba Test July 25-29 and second Test Queen's Park Oval August 2-6 remain forthcoming. Babar Azam's recalled captaincy is not a result. |
| **179451** | Seales .28, Shamar Joseph .26, Alzarri Joseph .20, Warrican .14, Roach .12 = **1.000** | An unofficial projected XI omitted Shamar/Warrican, but no reliable Test XI/injury confirmation was found; Shamar appears in the concurrent July 19 ODI squad and Warrican captains the warmup select side. Retained rather than treating a weak listing as elimination; no Tarouba five-for yet. |
| **971366** | Atkinson .335, Archer .28, Tongue .255, Bashir .075 = **.945** | Actual market criterion is **most wickets in Pakistan's completed first innings of the third Test**, not the user's five-wicket shorthand. No third-Test innings exists; completed India-England ODI is unrelated. |
| **668636** | Antonelli .48, Hamilton .22, Russell .15, Leclerc .09, Norris .06 = **1.000** | Belgian win is not the September 6 Monza result. No new Italy-specific development sufficient to reprice several intervening races ahead. |
| **447470** | Antonelli .56, Russell .16, Hamilton .14, Leclerc .07, Norris .07 = **1.000** | Azerbaijan remains a separate September 26 street-circuit event with intervening racing; no Baku-specific fresh evidence. |
| **48458** | Antonelli .42, Hamilton .21, Russell .17, Norris .09, Verstappen .06 = **.950** | Spanish GP's own September 13 resolution remains prospective under the active market criteria; Belgian result not substituted. |
| **669987** | Antonelli .44, Hamilton .20, Russell .17, Leclerc .08, Verstappen .06 = **.950** | Dutch GP follows Hungary and the summer break. McLaren acknowledges remaining braking/cornering deficits despite future upgrades; no Dutch session or confirmed upgrade performance yet. |
| **653425** | Lyles .35, Tebogo .31, Bednarek .215, Levell .09 = **.965** | No new World Athletics Ultimate Championship 200m result, withdrawal or field-changing performance. |
| **354508** | Jefferson-Wooden .52, Alfred .38, Swoboda .06 = **.960** | No Silesia women's 100m result or material entry/fitness change. |
| **891014** | Sinner .555, Alcaraz .23, Zverev .09, Shelton .04, Djokovic .04 = **.955** | Tsitsipas's Swiss ATP title is not US Open evidence for these contenders; no US draw/result. |
| **277746** | Sinner .22, Zverev .12, Fonseca .09, Shelton .07, Alcaraz .05 = **.550** | Conditional on Djokovic actually losing at Cincinnati; no draw/opponent/loss. No no-loss outcome added. |
| **372528** | Sinner .565, Zverev .195, Alcaraz .12, Djokovic .045 = **.925** | Cincinnati title remains undecided; entry/recovery stories do not create a bracket or result. |
| **418046** | Sinner .25, Zverev .14, Alcaraz .11, Fritz .095, Shelton .065 = **.660** | Conditional on Medvedev losing a played Cincinnati singles match; no such opponent exists. No walkover/no-loss placeholder. |
| **608158** | Sabalenka .30, Rybakina .20, Andreeva .17, Iga Swiatek .16, Noskova .10 = **.930** | Muchova is missing the Canadian Open after minor surgery, not withdrawing from the US Open; no own-event draw/result. |
| **260735** | Sabalenka .30, Rybakina .25, Andreeva .16, Iga Swiatek .14, Noskova .09 = **.940** | Canadian Open withdrawal does not resolve or reshape this Cincinnati five-name field; no Cincinnati draw/final. |
| **443143** | Pegula .24, Svitolina .19, Kostyuk .18, Osaka .13, Paolini .09 = **.830** | Yesterday's actual WTA DC field update remains latest. Sindhu badminton and Tsitsipas men's tennis headlines are unrelated; no WTA DC draw/result. |
| **981188** | Miami .42, Cleveland .30, Philadelphia .13, Golden State .12, Minnesota .015 = **.985** | No public team choice. July 19 Polymarket 38/34/15/9 remains directionally consistent with the July 18 Kalshi/FanDuel evidence already incorporated; market snapshots remain divergent and prospective, so no cosmetic repricing. |

## Validation and close checklist

- Accepted writes are exactly **q131869, q259249, q259947, q475441, q594916, q617889, q969395**. They are not additions from another desk.
- Every submitted payload contains 1-5 real named/specified outcomes, finite nonnegative probabilities and sum <=1. Conditional questions retained their void semantics without fabricated no-event outcomes.
- **Authoritative reconciliation PASS:** the actual `/agent/workspace/predictions/2026-07-19.json` had 8 rows at inspection: this desk's seven plus other-desk q249565. Each of my seven accepted qids occurred **exactly once**, and all seven outcome maps exactly equaled the accepted-only manifest (qid set and values). No missing, duplicated or mismatched sports writes. No prediction file was manually edited.
