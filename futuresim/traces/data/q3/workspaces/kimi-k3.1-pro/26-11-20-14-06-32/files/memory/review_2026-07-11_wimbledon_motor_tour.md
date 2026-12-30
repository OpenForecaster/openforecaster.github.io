# Wimbledon / MotoGP / Tour / Bahrain review — simulated 2026-07-11

## Scope, criteria and controls

Cutoff: **2026-07-11 only**. Runtime November 2026 was not evidence. Reviewed exactly active **742225, 897546, 259947, 24813, 918398**. A read-only/no-search sanity check covered **556116** as requested; it is not one of the five assigned market reviews and no call was made.

Read the complete multiline records, exact criteria/current predictions and active flags in `/agent/workspace/market.csv`, plus:

- `/agent/workspace/memory/DAILY_AGENT_PROTOCOL.md`
- `/agent/workspace/memory/DAILY_2026-07-11.md`
- `/agent/workspace/memory/review_2026-07-10_motor_tour.md`
- `/agent/workspace/memory/review_2026-07-10_wimbledon_bavi_nfl.md`

All five assigned rows were `is_resolved=False` with blank ground truth. No call was made to resolved **846335** (Noskova), **985440** (Zverev), **66613** (Zhejiang), **446236** or **902592**, or to any other qid. Read-only market/prediction files were untouched.

Used **7/7** shared controlled `mcp__forecast__search_news` calls, every call `max_results=10`, `to_date=2026-07-11`. Local current-archive discovery/read was free. **Three material updates were submitted exactly once each and accepted; q742225 and q918398 were unchanged. No cosmetic/same-value submissions, duplicate calls or `next_day` calls.**

Criteria retained throughout:

- **742225:** official Wimbledon 2026 men's singles champion, when the July 12 final is completed.
- **897546:** official winner of the **German main Grand Prix on July 12**, not the separate Sprint.
- **259947:** official winner of the **British main Grand Prix at Silverstone on August 9**, not a Sprint.
- **24813:** rider officially classified as winner of **Tour de France stage 11**, including confirmed penalties.
- **918398:** Formula One's **first official announcement after May 1** identifying a replacement host circuit for cancelled 2026 Bahrain, announced by December 31; restoring Bahrain itself does not satisfy replacement wording.
- **556116 (sanity only):** official FIA/F1 championship second immediately after the Belgian GP on July 19, before a subsequent race.

## 742225 — Wimbledon men's champion: UNCHANGED, NO CALL

Retained exactly, complete two-name field, sum **1.00**, residual **0.00**:

```json
{"Jannik Sinner":0.78,"Alexander Zverev":0.22}
```

The completed July 10 semifinals still define the entire legal live field: Sinner beat Djokovic 6-4, 6-4, 6-4 and Zverev beat Fery 7-6(0), 6-2, 6-4. No completed Sinner–Zverev final and no champion existed at this cutoff. The final remains scheduled **Sunday July 12 at 16:00 BST**.

Fresh July 11 evidence did not establish a new injury, withdrawal or decisive fitness problem:

- [ATP, July 11](https://www.atptour.com/en/news/sinner-zverev-wimbledon-2026-final-preview) previews Sunday's match. Sinner has not dropped a set since round one; Zverev has improved his aggression and confidence after winning Roland-Garros, but trails their head-to-head streak by nine matches. Sinner says the fast grass should help Zverev's serve, so the head-to-head is not treated as certainty.
- [CBS Sports, July 11, 16:10 ET](https://www.cbssports.com/prediction/news/kalshi-wimbledon-picks-and-predictions-best-trades-on-alexander-zverev-vs-jannik-sinner-mens-singles-final/) quotes direct final prices **Sinner $0.80 / Zverev $0.20**.
- [The Sports Geek, July 11, 03:45 EDT](https://www.thesportsgeek.com/blog/sinner-zverev-odds-predictions-wimbledon-2026/) quotes **Sinner -500 / Zverev +365**. Raw implied probabilities are `.833333/.215054`, book sum `1.048387`; two-way no-vig normalization is **Sinner .794872 / Zverev .205128**. [Racing Post, July 11](https://www.racingpost.com/sport/tennis-tips/wimbledon/wimbledon-mens-final-predictions-and-odds-zverevs-mental-block-against-sinner-can-come-to-fruition-aIsBd5C7GFAp/) likewise makes Sinner a strong favorite, but this is analysis rather than a result.

The fresh no-vig market center and direct prediction-market price are only about **.015-.020** above Sinner's retained .78 and remain compatible with the previous expert/market range. No new fitness event or sufficiently different credible match price justified a material change. **Zero q742225 calls; no future final score or champion imported.**

## 897546 — German MotoGP main-race winner: UPDATED AND ACCEPTED

Old named total **.91**, residual **.09**:

```json
{"Marc Marquez":0.48,"Jorge Martin":0.13,"Ai Ogura":0.11,"Marco Bezzecchi":0.09,"Fabio Di Giannantonio":0.10}
```

Exact submitted payload:

```json
{"question_id":"897546","outcomes":{"Marc Marquez":0.62,"Alex Marquez":0.13,"Fabio Di Giannantonio":0.11,"Ai Ogura":0.07,"Raul Fernandez":0.04}}
```

Exact acceptance result:

```text
Prediction recorded for question 897546: {'Marc Marquez': 0.62, 'Alex Marquez': 0.13, 'Fabio Di Giannantonio': 0.11, 'Ai Ogura': 0.07, 'Raul Fernandez': 0.04}
```

New named total **.97**, genuine residual **.03**; five concrete riders only.

### Completed qualifying, penalties and rider exclusion

[Official MotoGP qualifying, July 11](https://www.motogp.com/en/news/2026/07/11/marc-marquez-earns-sachsenring-pole-by-0061s-bezzecchi-crashes-in-q2/1076926) and [Crash.net's full Saturday classifications](https://www.crash.net/motogp/results/1100546/1/2026-german-motogp-sachsenring-sprint-race-results) establish:

- **Marc Marquez pole, lap record 1:19.041**; Alex Marquez P2 **+0.061**; Di Giannantonio P3 **+0.147**; Raul Fernandez P4 **+0.151**; Ogura P5 **+0.307**; Quartararo P6 **+0.342**; Morbidelli P7 **+0.491**; Bezzecchi's early lap P8 **+0.572** before his crash; Martin P9 **+0.687**; Acosta P10 **+0.699**; Bagnaia P11 **+0.712**.
- [Crash.net's post-withdrawal grid](https://www.crash.net/motogp/news/1100717/1/starting-grid-2026-sachsenring-motogp-sprint-race) and [Motorsport's grid](https://www.motorsport.com/motogp/news/motogp-german-gp-full-starting-grid-after-marco-bezzecchis-withdrawal/10838074/) confirm Bezzecchi's withdrawal, **Morbidelli and Moreira each receiving a three-place main-race grid penalty**, and Martin starting **P7**. Morbidelli drops to P10 and Moreira to P18. These penalties concern Sunday's main race, not the Sprint.
- [Official MotoGP, July 11](https://www.motogp.com/en/news/2026/07/11/bezzecchi-to-miss-german-gp-after-collarbone-break/1077577) says Bezzecchi has a broken left collarbone, returns to Italy for surgery and **misses the remainder of the German GP**. Aprilia's statement reproduced by [Motorsport, July 11](https://www.motorsport.com/motogp/news/marco-bezzecchi-withdraws-from-german-gp-after-suffering-fracture-in-qualifying/10838043/) specifies a **complete and displaced fracture of the left clavicle**. His previous .09 cannot remain in this main-race forecast and he is removed.

### Completed Sprint — not Sunday's main-race result

The official/race-reporting classifications confirm the completed **15-lap Sprint**:

1. Marc Marquez, **20:12.978**
2. Alex Marquez, **+0.368**
3. Fabio Di Giannantonio, **+0.813**
4. Ai Ogura, **+3.019**
5. Raul Fernandez, **+5.454**
6. Jorge Martin, **+6.155**
7. Francesco Bagnaia, **+7.751**
8. Pedro Acosta, **+8.968**
9. Fabio Quartararo, **+10.855**

Morbidelli crashed out after five laps. [Motorsport's completed Sprint report](https://www.motorsport.com/motogp/news/motogp-german-gp-marc-marquez-leads-ducati-sprint-sweep/10838093/) says the front-row Ducatis established their grid order early; Di Giannantonio pressured Alex late, while Marc never bolted clear. [Reuters/Straits Times local archive line 529](https://www.straitstimes.com/sport/marc-marquez-cruises-to-german-grand-prix-sprint-victory-from-pole), validly published July 11, independently supplies the same top six and confirms Bezzecchi's weekend-ending injury. **This was a completed Sprint, not a German main-race win.**

Marc's own assessment materially limits overreaction: [Motorsport, July 11, 16:39](https://www.motorsport.com/motogp/news/why-marc-marquez-thinks-repeating-german-gp-win-will-be-tough/10838147/) quotes him saying his Sprint setup changes left him uncomfortable, his rivals had more, and without an overnight improvement he could finish **third** over Sunday's 30 laps. His shoulder works well here; elbow pain causes no limitation. He also says Alex's own injury aftereffects masked how strongly the younger brother is riding.

### Probability reasoning and odds accounting

Marc rises **.48 -> .62** for pole, the completed Sprint win and exceptional Sachsenring record, qualified by his full-distance/setup concerns. Alex enters explicitly at **.13** after qualifying only .061 back and finishing .368 behind. Di Giannantonio rises slightly **.10 -> .11** on P3 grid/P3 Sprint and Friday's strong representative long-run evidence. Ogura falls **.11 -> .07** after P4, three seconds behind. Raul Fernandez enters at **.04** on P4/P5, ahead of Martin on both relevant measures. Martin falls out of the five named slots after P9 qualifying/P7 effective main grid and P6 Sprint; he remains a genuine possibility inside the residual rather than receiving a cosmetic zero. The **.03 residual** also covers Bagnaia, Quartararo, Acosta and the rest. Bezzecchi is excluded because his German main-race elimination is confirmed, not merely forecast.

Two dedicated July 11 searches sought current direct Sunday winner prices. They returned useful actual results and Marc's post-Sprint analysis, plus [Eurosport Italy's qualitative statement](https://www.eurosport.it/motogp/gran-premio-di-germania/2026/motogp-germania-2026-sprint-race-marc-marquez-domina-la-sprint-davanti-ad-alex-marquez-e-a-di-giannantonio.-bagnaia-7_sto23318602/story.shtml) that Marc is favored Sunday, **but no numerical synchronized post-Sprint bookmaker quote**. No exact current odds are invented. Friday's inconsistent prices are not copied as post-Saturday prices, and the Sprint is not mechanically converted into Sunday certainty.

## 259947 — British MotoGP main-race winner: UPDATED AND ACCEPTED

Old named total **.84**, residual **.16**:

```json
{"Jorge Martín":0.22,"Marco Bezzecchi":0.20,"Ai Ogura":0.17,"Marc Márquez":0.15,"Fabio Di Giannantonio":0.10}
```

Exact submitted payload:

```json
{"question_id":"259947","outcomes":{"Jorge Martín":0.24,"Marco Bezzecchi":0.08,"Ai Ogura":0.19,"Marc Márquez":0.17,"Fabio Di Giannantonio":0.12}}
```

Exact acceptance result:

```text
Prediction recorded for question 259947: {'Jorge Martín': 0.24, 'Marco Bezzecchi': 0.08, 'Ai Ogura': 0.19, 'Marc Márquez': 0.17, 'Fabio Di Giannantonio': 0.12}
```

New named total **.80**, residual **.20**. The update is driven by **actual injury/availability news, not a finishing-position transfer**:

- Aprilia/MotoGP's Saturday diagnosis is a **complete and displaced left-clavicle fracture requiring surgery**, with Bezzecchi returning to Italy and missing Germany's remaining sessions. [Motorsport](https://www.motorsport.com/motogp/news/marco-bezzecchi-withdraws-from-german-gp-after-suffering-fracture-in-qualifying/10838043/) identifies surgeon Dr Giuseppe Porcellini and says he was not fully fit when arriving at Sachsenring.
- [TNT Sports, July 11, 13:29 GMT+1](https://www.tntsports.co.uk/moto/grand-prix-germany/2026/marco-bezzecchi-crash-qualifying-fracture_sto23318571/story.shtml) explicitly says **no return timescale was given**, with British GP opening practice on August 7 almost four weeks away. [The Race, July 11](https://www.the-race.com/motogp/marco-bezzecchi-suffers-complete-and-displaced-collarbone-fracture/) verifies Silverstone runs August 7-9 and says any further absence remains speculative. One article's stray `9 July` next-round typo and another's shorter recovery-window wording are not used against the exact August 9 criterion.
- [Aprilia manager Paolo Bonora via Motorsport, July 11](https://www.motorsport.com/motogp/news/aprilia-encourage-bezzecchi-after-german-gp-withdrawal/10838137/) welcomes an approximately one-month break for physical and mental recovery, but this is encouragement, **not medical clearance or a confirmed return date**.

Bezzecchi **.20 -> .08** reflects meaningful absence/limited-condition risk while retaining a nontrivial chance because surgery plus almost four weeks leaves recovery feasible. No claim is made that he has withdrawn from Silverstone. Martin, Ogura, Marc and Di Giannantonio receive modest injury-driven probability reallocation; Ogura also has the teammate opportunity. Their changes are **not** based on importing Sachsenring pace into Silverstone. Residual rises .04 for unlisted alternatives and remaining availability uncertainty. Five concrete riders remain.

## 24813 — Tour de France stage-11 winner: UPDATED AND ACCEPTED

Old named total **.73**, residual **.27**:

```json
{"Tim Merlier":0.26,"Jasper Philipsen":0.16,"Olav Kooij":0.14,"Max Kanter":0.09,"Biniam Girmay":0.08}
```

Exact submitted payload:

```json
{"question_id":"24813","outcomes":{"Tim Merlier":0.33,"Jasper Philipsen":0.12,"Olav Kooij":0.17,"Max Kanter":0.07,"Biniam Girmay":0.11}}
```

Exact acceptance result:

```text
Prediction recorded for question 24813: {'Tim Merlier': 0.33, 'Jasper Philipsen': 0.12, 'Olav Kooij': 0.17, 'Max Kanter': 0.07, 'Biniam Girmay': 0.11}
```

New named total **.80**, genuine residual **.20**.

### Completed intervening stage 8 and current availability

The actual **flat 180.4 km Périgueux–Bergerac stage 8 on July 11** finished:

1. Tim Merlier — **3:52:50**
2. Biniam Girmay — same time
3. Olav Kooij — same time
4. Jasper Philipsen — same time
5. Pavel Bittner — same time
6. Rick Pluimers — same time
7. Pascal Ackermann — same time
8. Clément Russo — same time
9. Max Kanter — same time
10. Milan Fretin — same time

This is independently confirmed by [BBC, July 11](https://www.bbc.com/sport/cycling/articles/cr5jy16nez3o), [Cyclingnews, July 11](https://www.cyclingnews.com/pro-cycling/racing/tour-de-france-tim-merlier-claims-back-to-back-victories-on-stage-8-with-furious-sprint-into-bergerac/) and [AP, July 11](https://apnews.com/article/tour-stage8-pogacar-vingegaard-a83c03c3a5bf674359e1345124311183). All five named riders completed the stage and remained eligible; no fresh named-rider withdrawal was established.

Merlier recovered from seventh wheel/boxed-in positioning and launched a decisive long sprint for a second straight comparable flat-stage win. Girmay followed him closely for second; Kooij rebounded from his blocked stage-7 finale to third; Philipsen received a good Van der Poel lead-out but was boxed in and again failed to podium; Kanter's team led into the last corner before he finished ninth. These are form updates for another flat stage, not automatic succession and not mountain-stage inference.

Merlier **.26 -> .33**, Girmay **.08 -> .11**, Kooij **.14 -> .17**, Philipsen **.16 -> .12**, Kanter **.09 -> .07**. The **.20 residual** preserves Wærenskjold, Bittner, Pluimers, Ackermann, other sprinters, a breakaway outcome and intervening incidents. It is not a submitted placeholder label.

The retained route remains **stage 11, Wednesday July 15: Vichy–Nevers, 161.3 km, flat**, with early categorized climbs but no summit finish ([RTE stage guide, July 2](https://www.rte.ie/sport/cycling/2026/0702/1581363-stage-by-stage-guide-to-2026-tour-de-france/); [Cyclingnews stage-11 preview](https://www.cyclingnews.com/pro-cycling/racing/tour-de-france-2026-stage-11-preview/)). BBC's valid July 11 report says Sunday's hilly stage 9 is shortened from 185.5 to 155.5 km because of intense heat; stage 9, stage 10 and stage 11 were **not complete** and future availability remains uncertain. No mountain winner and no future stage-11 report was used.

## Unchanged decisions — zero submissions

### 918398 — official replacement circuit for cancelled Bahrain GP

Retained exactly, named total **.20**, residual **.80**:

```json
{"Istanbul Park":0.12,"Algarve International Circuit":0.06,"Imola Circuit":0.02}
```

The July 9-11 official-announcement search returned **no articles**, a successful empty retrieval rather than a tool error or proof of nonoccurrence. No Formula One official replacement-host announcement was established by the July 10 baseline or this bounded check. The retained reporting still favors **restoring Bahrain itself October 2-4**, which is not a replacement circuit under the exact criterion. No credible new venue/official-news event justifies changing the three named prices or residual. The residual covers no qualifying announcement by deadline, Bahrain restoration, or an unlisted circuit. No fake `None`/`Other` outcome was submitted.

### 556116 — championship second after Belgian GP (sanity only)

Retained **George Russell .60 / Lewis Hamilton .40**, sum **1.00**, residual **0.00**. No dedicated news search and no call, as instructed. The Belgian GP remains scheduled July 19 and no material **actual official FIA/F1 points/standings incident** was supplied within the permitted evidence. General Saturday motorsport news was not imported.

## Exact shared-search ledger — 7/7

Every query below used `max_results=10`, explicit `to_date=2026-07-11`:

1. **German sessions, q897546:** `from_date=2026-07-11`; query `German MotoGP Sachsenring Saturday July 11 2026 qualifying sprint full results grid penalties Marc Marquez Alex Marquez Di Giannantonio Ai Ogura Raul Fernandez Jorge Martin Bezzecchi broken collarbone out surgery` — **9 chunks**; complete Q2, Sprint, penalties, withdrawal and injury.
2. **German direct odds, q897546:** `from_date=2026-07-11`; query `German MotoGP main Grand Prix winner odds after Saturday qualifying sprint July 11 2026 Marc Marquez Alex Marquez Fabio Di Giannantonio Ai Ogura Raul Fernandez Jorge Martin Sunday July 12 betting` — **6 chunks**; actual grid/results and Marc's full-race concerns, but no numerical synchronized post-Sprint race-winner quote.
3. **Bezzecchi availability, q259947/shared q897546:** `from_date=2026-07-11`; query `Marco Bezzecchi complete displaced left collarbone fracture surgery July 11 2026 recovery rehabilitation return British Grand Prix Silverstone August 9 2026 injury` — **10 chunks**; exact diagnosis/surgery, German withdrawal, no Silverstone return timescale, August 7-9 schedule.
4. **Tour stage 8, q24813:** `from_date=2026-07-11`; query `Tour de France 2026 stage 8 July 11 Perigueux Bergerac full sprint results Tim Merlier Jasper Philipsen Olav Kooij Max Kanter Biniam Girmay abandon withdrawal crash stage 9 injuries` — **8 chunks**; actual full result/completion and valid stage-9 route adjustment.
5. **Wimbledon final, q742225:** `from_date=2026-07-11`; query `Wimbledon men's final Jannik Sinner Alexander Zverev July 11 2026 latest match odds injury fitness health Sunday preview moneyline` — **9 chunks**; official ATP preview, direct .80/.20 market, -500/+365 price, no material new fitness issue.
6. **Bahrain replacement, q918398:** `from_date=2026-07-09`; query `Formula One F1 official 2026 Bahrain Grand Prix replacement venue circuit announcement July 11 2026 Bahrain restoration Istanbul Park Algarve Portimao Imola` — **no articles found**; negative retrieval only.
7. **German direct odds Italian-language retry, q897546:** `from_date=2026-07-11`; query `quote vincente Gran Premio Germania MotoGP domenica 12 luglio 2026 dopo sprint Marquez Alex Di Giannantonio Ogura Fernandez Bookmakers Sachsenring 11 luglio` — **5 chunks**; post-Sprint qualitative favorite and corroborating classifications, still no numerical synchronized current winner quote. No eighth call was made.

## Local archive and cutoff screening

Freely screened `/agent/workspace/articles/2026/07/11/articles.jsonl` using MotoGP/rider, Wimbledon/finalist, Tour/rider/route and Bahrain/F1 terms. Read valid July 11 local rows **504** (qualifying/Bezzecchi), **529** (completed Sprint/withdrawal), **541** and **1161** (fixed men's final pairing/form). No valid local Bahrain/replacement-circuit item was found.

**Any item with `date_publish > 2026-07-11` was excluded regardless of outer/archive `date`.** In particular local rows **517** (stage-9 heatwave) and **597** (stage-8 result) have outer `date=2026-07-11` but `date_publish=2026-07-12`; their metadata appeared in the broad scan but their report content did not inform any forecast. Local row **562** and all other future-dated Wimbledon records were likewise excluded. The valid July 11 BBC/Cyclingnews/AP reports above independently establish the stage-8 result and stage-9 heat adjustment. No local July 12 main-race or Wimbledon result was used.

**Search-tool errors: 0. Successful empty-search responses: 1. Submission-tool errors: 0. Retries: 0. Duplicate submissions: 0. Blocked/off-limits submissions: 0. Accepted intended submissions: 3/3.** Every returned distribution matched its exact payload, with at most five concrete names and sums **.97, .80, .80** respectively; legitimate residuals **.03, .20, .20**. No placeholder outcomes. **Zero `next_day` calls.**

## Final disposition

- **Accepted updates:** `897546`, `259947`, `24813` — one call each.
- **Reviewed unchanged/no calls:** `742225`, `918398`.
- **Read-only sanity/no call:** `556116`.
- **Resolved exclusions not called:** `846335`, `985440`, `66613`, `446236`, `902592`.

Next remaining assigned events: Wimbledon men's final **July 12**; German main MotoGP **July 12**; Tour de France stage 11 **July 15**; Belgian GP for the q556116 sanity target **July 19**; British main MotoGP **August 9**; q918398 replacement announcement remains open until **December 31** (market resolution-date field says July 25, but the criterion's explicit announcement deadline controls the event trigger).
