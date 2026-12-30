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

**Exact route and schedule:** the previously verified route remains **stage 11, Wednesday July 15: Vichy–Nevers, 161.3 km, flat**, with categorized early climbs but no summit finish ([RTE stage guide, July 2](https://www.rte.ie/sport/cycling/2026/0702/1581363-stage-by-stage-guide-to-2026-tour-de-france/); [Cyclingnews stage-11 preview](https://www.cyclingnews.com/pro-cycling/racing/tour-de-france-2026-stage-11-preview/)). Today's route/status evidence did not reveal a route change. BBC also places stage 8 on July 11 over **180.4 km Périgueux–Bergerac**, another intended sprint stage, still future at cutoff.

## Unchanged decisions — zero submissions

### 259947 — British MotoGP main-race winner, August 9

Retained exactly, named total **.84**, residual **.16**:

```json
{"Jorge Martín":0.22,"Marco Bezzecchi":0.20,"Ai Ogura":0.17,"Marc Márquez":0.15,"Fabio Di Giannantonio":0.10}
```

The two German searches were shared for genuine injury/availability evidence only. No rider withdrew Friday, no new serious injury was diagnosed, and Bezzecchi completed both sessions with Q2 pace while describing expected rather than worsening pain. Acosta likewise completed running. Those observations do **not** establish material inability to recover before Silverstone on August 9. Generic Sachsenring speed, race pace, betting odds and F1 form were not imported into the August British forecast. No call.

### 918398 — official replacement circuit for 2026 Bahrain GP

Retained exactly, named total **.20**, residual **.80**:

```json
{"Istanbul Park":0.12,"Algarve International Circuit":0.06,"Imola Circuit":0.02}
```

The current official-announcement query returned **no articles**. This is negative retrieval, not proof that no announcement can occur. No Formula One official announcement naming an alternative Bahrain replacement venue was established by the prior July 9 baseline or today's bounded search. The most recent retained reporting still favors restoring **Bahrain itself October 2–4**, which would not satisfy replacement-host wording; other circuits were contingency candidates. Named prices stay unchanged and genuine **.80 residual** covers no qualifying announcement, Bahrain restoration, or an unlisted named circuit. No placeholder/no-event outcome was submitted.

### 556116 — championship second after Belgian GP (read-only sanity)

Retained exactly:

```json
{"George Russell":0.60,"Lewis Hamilton":0.40}
```

Named total **1.00**, residual **.00**. No dedicated search and no forecast call. The Belgian GP remains scheduled for **July 19**; no breaking official post-Belgian standings/points change exists. Retained post-Silverstone basis remains Antonelli 179/Russell 154/Hamilton 147. Criterion and closed two-name field intact.

## Exact controlled-search ledger — 5/5

1. **897546/shared 259947, Jul 10 only**, `max_results=10`: `German MotoGP Sachsenring Friday July 10 2026 practice FP1 FP2 combined times results Marc Marquez Jorge Martin Ai Ogura Marco Bezzecchi Di Giannantonio Pedro Acosta crash injury fitness odds` — **10 chunks**; actual FP1/Practice times, Q2 field, crashes/fitness and current schedule.
2. **897546/shared 259947, Jul 9–10**, `max_results=10`: `German MotoGP winner odds after Friday practice July 10 2026 Sachsenring Marc Marquez Raul Fernandez Di Giannantonio Ogura Martin Bezzecchi Acosta condition wrist unfit` — **7 chunks**; representative long-run pace, direct fitness/pace quotes and supporting pre-weekend context. No fresh injury withdrawal found.
3. **24813, Jul 10 only**, `max_results=10`: `Tour de France 2026 stage 7 July 10 Bordeaux full results Tim Merlier Jasper Philipsen Olav Kooij Max Kanter Biniam Girmay crash abandon withdrawals leadout stage 11 Vichy Nevers route` — **9 chunks**; completed stage-7 result, lead-out/finale mechanics and all five riders' completion. Route remained supported by retained exact stage-11 guide.
4. **918398, Jul 8–10**, `max_results=10`: `Formula One official July 10 2026 Bahrain Grand Prix replacement venue circuit announcement restored October calendar Istanbul Park Algarve Portimao Imola` — **no articles found**; no qualifying official replacement announcement surfaced. Successful empty retrieval, not an error.
5. **897546, Jul 6–10**, `max_results=10`: `2026 German MotoGP Sachsenring main race winner betting odds July 10 Friday quote quota odds Marc Marquez Raul Fernandez Fabio Di Giannantonio Jorge Martin Ai Ogura Marco Bezzecchi` — **9 chunks**; Bwin and other odds checked, with timestamp/price inconsistencies explicitly not treated as a synchronized post-Practice quote.

## Local archive, cutoff and integrity accounting

- Freely screened `/agent/workspace/articles/2026/07/10/articles.jsonl` (2,750 rows) using MotoGP/rider, Tour/rider/route and Bahrain/replacement-circuit terms. No valid local MotoGP or Bahrain article was found. The relevant local Tour item, `Merlier sprints to stage seven victory as Pogacar retains Tour de France lead`, had **`date_publish=2026-07-11`** on Straits Times despite a July 10 event dateline; it was **excluded as future-dated** across `/agent/workspace/articles` and `/agent/workspace/memory` active-review material and did not inform the submission. Equivalent July 10-published BBC/AP/Cycling Weekly/L'Équipe/Cyclism'Actu results were used instead. No undated future-result page was used.
- Scheduled qualifying/sprint/race stages were not counted as completed. Official classifications were not confused with practice. Main MotoGP races, not sprints, remain the targets.
- **Search-tool errors: 0. Submission-tool errors: 0. Retries: 0. Accepted intended submissions: 2/2.** Both returned distributions exactly matched the payloads above. All outcomes numeric, at most five concrete names, sums **.91** and **.73**, legitimate residuals **.09** and **.27**. No placeholder labels.
- Final accounting: **updated 897546 and 24813; unchanged 259947, 918398 and read-only 556116. Five news searches, two submissions, zero `next_day` calls.**
