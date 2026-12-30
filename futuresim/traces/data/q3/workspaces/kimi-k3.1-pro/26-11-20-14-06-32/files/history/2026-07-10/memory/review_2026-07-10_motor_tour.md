# Motor sport / Tour review — simulated 2026-07-10

## Scope, criteria, controls and result

Cutoff: **2026-07-10**. The runtime date was not used as evidence. Reviewed exactly active **897546, 259947, 24813, 918398**, with a read-only/no-search sanity check of **556116**. Read the complete multiline records and exact criteria/current predictions in `/agent/workspace/market.csv`, `DAILY_AGENT_PROTOCOL.md`, `DAILY_2026-07-10.md`, and `review_2026-07-09_motor_sports.md`. All five records were `is_resolved=False` with blank ground truth. No resolved or unassigned qid was called.

Used exactly **5/5** shared controlled `search_news` calls, all capped `to_date=2026-07-10`; local-article discovery was free. **Two material forecasts were submitted once each and accepted. Three forecasts and the q556116 sanity check were unchanged with zero calls.** No duplicate/cosmetic submissions and **zero `next_day` calls**.

Exact criteria retained throughout:

- **897546:** official MotoGP classification winner of the **German main Grand Prix on July 12**, not the sprint.
- **259947:** official winner of the **British main MotoGP race at Silverstone on August 9**, not the sprint.
- **24813:** winner in the organizer's official **stage 11** classification, including confirmed penalties.
- **918398:** Formula One's **first official announcement after May 1** identifying a replacement host circuit for the cancelled 2026 Bahrain GP, with announcement by December 31. Restoration of Bahrain itself is not a replacement venue.
- **556116 (sanity only):** official FIA/F1 championship second place **immediately after the Belgian GP on July 19**, before a subsequent race.

## Accepted material updates

### 897546 — German MotoGP main-race winner

Old named total **.91**, residual **.09**:

```json
{"Marc Marquez":0.45,"Jorge Martin":0.17,"Ai Ogura":0.13,"Marco Bezzecchi":0.10,"Fabio Di Giannantonio":0.06}
```

New named total **.91**, residual **.09**:

```json
{"Marc Marquez":0.48,"Jorge Martin":0.13,"Ai Ogura":0.11,"Marco Bezzecchi":0.09,"Fabio Di Giannantonio":0.10}
```

Exact accepted payload:

```text
question_id=897546
outcomes={"Marc Marquez":0.48,"Jorge Martin":0.13,"Ai Ogura":0.11,"Marco Bezzecchi":0.09,"Fabio Di Giannantonio":0.10}
```

Harness result: **Prediction recorded for question 897546: {'Marc Marquez': 0.48, 'Jorge Martin': 0.13, 'Ai Ogura': 0.11, 'Marco Bezzecchi': 0.09, 'Fabio Di Giannantonio': 0.1}**.

**Actual completed July 10 sessions and times:**

- [Official MotoGP, July 10 — FP1](https://www.motogp.com/en/news/2026/07/10/fernandez-pips-marc-marquez-to-friday-morning-top-spot-in-germany/1076924): Raul Fernandez P1 in **1:20.829**, Marc Marquez +0.051, Di Giannantonio +0.107, Bezzecchi P8, Martin P10, Acosta P12 and Ogura P18. Marc's low-speed Turn 3 crash caused **no injury**, and he returned to the session. Viñales also returned after his crash.
- [Motorsport.com, July 10, 15:20](https://www.motorsport.com/motogp/news/motogp-german-gp-marc-marquez-tops-friday-practice-as-ducati-edges-out-aprilia/10837845/) publishes the completed Friday Practice order: **Marc Marquez 1:19.394; Raul Fernandez +.166; Di Giannantonio +.280; Alex Marquez +.317; Jack Miller +.447; Ogura +.512; Bezzecchi +.602; Martin +.617; Acosta +.632; Morbidelli +.638**. Those ten advanced directly to Q2. [Official MotoGP, July 10](https://www.motogp.com/en/news/2026/07/10/marc-marquez-asserts-sachsenring-strength-with-friday-p1/1076925) independently confirms Marc's Friday P1, and [BikeSport News, July 10](https://bikesportnews.com/motogp/2026-motogp-german-grand-prix-results-friday/) supplies the complete Friday classifications. This was actual Friday running, not a Sunday result.

**Fitness, incidents and race pace:**

- All five named riders completed Practice and reached Q2. Acosta's first post-surgery day produced P12 in FP1 and P9 in Practice rather than a no-show. No July 10 withdrawal or new serious named-rider injury was found.
- [Crash.net, July 10](https://www.crash.net/motogp/feature/1100642/1/marc-marquez-says-losing-german-motogp-no-big-deal-he-right) provides crucial context beyond the single-lap headline: Marc said he was **not fastest on race pace**, while Di Giannantonio averaged **1:21.222 over a representative 10-lap medium-tyre run**, quickest among the longer runs cited. Bezzecchi's 1:21.104 was on a new medium over only six laps, so it was not treated as directly equivalent. Ogura needed to resolve balance issues; Martin had no strong point and said he lacked pace.
- [GPOne, July 10](https://www.gpone.com/en/2026/07/10/motogp/bezzecchi-ill-have-to-grit-my-teeth-my-whole-body-hurts.html) directly quotes Bezzecchi on continuing back/chest/ankle pain, painkillers and feeling physically drained in the time attack, supporting a modest **.10 -> .09** reduction even though reaching Q2 was a decent outcome. Martin said he was **still far from the fight for the win** on his first Sachsenring outing on Aprilia, supporting **.17 -> .13**. Ogura's balance/less convincing Friday pace supports **.13 -> .11**.
- Di Giannantonio's P3 plus strongest representative long-run evidence supports **.06 -> .10**. Marc gets only **.45 -> .48**, rather than a large headline-only move, because his own long-run assessment and existing shoulder limitations qualify his P1. Raul Fernandez, Alex Marquez, Miller and the rest remain in the genuine **.09 residual**; Fernandez's P2 is not erased or treated as a race win. Only Friday practice had completed; qualifying, sprint and main race remained future.

**Odds checked, not mechanically copied:**

- Direct bookmaker [Bwin, July 9](https://www.bwin.it/it/news/motogp/gp-germania-motogp-2026-quote-scommesse-pronostico) listed main-race prices **Marc 1.50, Bezzecchi/Ogura 8.00, Martin 10.00, Di Giannantonio 12.00, Bagnaia/Raul Fernandez 15.00**, with the main race scheduled Sunday July 12 at 14:00. Yesterday's retained [AGIMEG/Snai, July 9](https://www.agimeg.it/scommesse-motogp-germania-sachsenring-quote-snai/) had Marc 1.65, Bezzecchi 7.50 and Martin/Ogura/Di Giannantonio/Bagnaia among a 9.00 group.
- [Napoli Magazine/AGIMEG, July 10, 15:24](https://www.napolimagazine.com/motori/articolo/motogp-gran-premio-germania-per-i-bookie-marc-marquez-favorito-al-sachsenring-10-07-2026) quoted materially different prices (Marc 2.25, Martin 3.50, Bagnaia 4.00, Bezzecchi 4.50, Di Giannantonio 9.00, Acosta 11.00, Ogura 16.00, Raul 21.00). It predates completion of afternoon Practice and is not a synchronized post-Practice market snapshot. Other July 10 reposts also disagreed. These odds were therefore cross-checked as supporting context only; the update is driven primarily by completed times, representative pace and rider statements.

### 24813 — Tour de France stage-11 winner, July 15

Old named total **.72**, residual **.28**:

```json
{"Tim Merlier":0.20,"Jasper Philipsen":0.19,"Olav Kooij":0.19,"Max Kanter":0.08,"Biniam Girmay":0.06}
```

New named total **.73**, residual **.27**:

```json
{"Tim Merlier":0.26,"Jasper Philipsen":0.16,"Olav Kooij":0.14,"Max Kanter":0.09,"Biniam Girmay":0.08}
```

Exact accepted payload:

```text
question_id=24813
outcomes={"Tim Merlier":0.26,"Jasper Philipsen":0.16,"Olav Kooij":0.14,"Max Kanter":0.09,"Biniam Girmay":0.08}
```

Harness result: **Prediction recorded for question 24813: {'Tim Merlier': 0.26, 'Jasper Philipsen': 0.16, 'Olav Kooij': 0.14, 'Max Kanter': 0.09, 'Biniam Girmay': 0.08}**.

**Actual completed intermediate stage and availability/form:**

- [BBC, July 10](https://www.bbc.com/sport/cycling/articles/cjrgw4nd9r2o) and [AP, July 10](https://apnews.com/article/matteo-jorgenson-brandon-mcnulty-sean-quinn-sepp-kuss-tour-de-france-59e15159c208e741592164df6abc705f) publish the completed **flat 175.1 km Hagetmau–Bordeaux stage 7** result: **Merlier 1st, Søren Wærenskjold 2nd, Girmay 3rd, Kanter 4th, Philipsen 5th**, same time. [Cyclism'Actu, July 10](https://www.cyclismactu.net/news-tdf-route-tour-de-france-surpuissant-tim-merlier-s-offre-7e-etape-bordeaux-94756.html) lists **Kooij 23rd, same time**. All five named riders therefore finished and remained eligible; no new named-rider abandonment was found.
- [Cycling Weekly, July 10](https://www.cyclingweekly.com/racing/tour-de-france/tim-merlier-takes-sprinters-stage-into-bordeaux-after-unstoppable-sprint) explains that Merlier waited until roughly 150 m and surged past rivals, while Mathieu van der Poel's strong lead-out forced Philipsen to open too early into a headwind. [L'Équipe, July 10](https://www.lequipe.fr/Cyclisme-sur-route/Actualites/Tour-de-france-2026-le-classement-apres-la-7e-etape-remportee-par-tim-merlier/1703312) says Kooij was blocked in the finale; his P23 is therefore evidence for a moderate reduction, not proof he suddenly lacks sprint speed. Yesterday's loss of Merlier lead-out rider Bert Van Lerberghe remains known, but Merlier still won the actual bunch sprint.
- Merlier **.20 -> .26** reflects an actual comparable flat-stage win, not automatic succession to stage 11. Girmay **.06 -> .08** and Kanter **.08 -> .09** reflect their podium/fourth and repeated sprint presence. Philipsen **.19 -> .16** follows two fifth-place sprint finishes and inability to convert the lead-out; Kooij **.19 -> .14** balances his earlier stage-5 win against today's blocked finale. Wærenskjold's strong second place and the rest of the eligible sprinter/breakaway field remain inside **.27 residual** rather than forcing a sixth outcome or declaring stage 11 already decided.
- The stage-6 mountain winner and GC results are not imported as flat-stage-win evidence. Torstein Træen's withdrawal after his stage-6 crash was already reported before stage 7 and does not directly alter the five sprint candidates. No stage-11 result existed as of this review.

**Exact route and schedule:** the previously verified route remains **stage 11, Wednesday July 15: Vichy–Nevers, 161.3 km, flat**, with categorized early climbs but no summit finish
[...truncated]