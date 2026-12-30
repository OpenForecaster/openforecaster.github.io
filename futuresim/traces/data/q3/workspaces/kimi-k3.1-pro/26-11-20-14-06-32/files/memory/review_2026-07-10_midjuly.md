# July 10 mid-July rotation review

Cutoff: **2026-07-10 only**. Runtime November 2026 was not used as evidence. Scope exactly **32938, 26225, 425213, 149811, 126882**. Read the full exact multiline rows (including background, resolution criteria, aggregate, current prediction and resolved status) in `/agent/workspace/market.csv`, `DAILY_AGENT_PROTOCOL.md`, `DAILY_2026-07-10.md`, `transition_2026-07-10.md`, and relevant prior notes (`review_2026-06-25_events.md`, `review_2026-06-29_mid_july.md`, `review_2026-07-05_rotation.md`, `review_2026-07-06_rotation.md`). All five target records remain `is_resolved=False` with blank ground truth. No resolved or unassigned qid was researched for submission or submitted. **No `next_day` call.**

Used exactly **7/7 shared cutoff-bounded `mcp__forecast__search_news` calls**, all with `to_date=2026-07-10` and explicit bounded `from_date`. Local archive discovery was free. A preliminary broad local lookup exposed post-cutoff material in the mixed archive/asset-index search path (the archive is not inherently date-safe); it was discarded. Subsequent local screening required an explicit publication date no later than July 10. No future-dated report, dynamically updated later result, or completed future Open leaderboard was used. **Three material updates were submitted exactly once each and accepted; two forecasts remain unchanged with zero calls.**

## 32938 — outright leader after Round 2 of the 2026 Open Championship

**Disposition: materially updated; one accepted call.**

Exact target: the golfer in **outright first place on the R&A's finalized second-round leaderboard** at Royal Birkdale, including penalties, with contemporary corroboration. This is not the tournament winner, Scottish Open result, last year's Open, a season-long ranking, or merely a share of a lead. The Open remains a future July 16–19 event.

Old/current (June 24), named total **0.285**, residual **0.715**:

```json
{"Scottie Scheffler":0.09,"Rory McIlroy":0.08,"Tommy Fleetwood":0.05,"Jon Rahm":0.035,"Xander Schauffele":0.03}
```

New accepted payload, named total **0.295**, honest residual **0.705** for the many other eligible golfers and omitted candidates, including Rahm:

```json
{"Rory McIlroy":0.1,"Scottie Scheffler":0.075,"Tommy Fleetwood":0.05,"Matt Fitzpatrick":0.04,"Xander Schauffele":0.03}
```

Actual tool result: **Prediction recorded for question 32938: {'Rory McIlroy': 0.1, 'Scottie Scheffler': 0.075, 'Tommy Fleetwood': 0.05, 'Matt Fitzpatrick': 0.04, 'Xander Schauffele': 0.03}**. Acceptance reconciled: one call, exactly this qid/payload, no retry/error.

Current material evidence:

- [Irish Times, July 10](https://www.irishtimes.com/sport/golf/2026/07/10/rory-mcilroy-in-share-of-the-lead-at-scottish-open-as-scheffler-misses-first-cut-in-four-years/): McIlroy added **66 to 65**, reaching **nine under and a three-way Scottish Open midway share with Jordan Smith and Tom Kim**; Scheffler **missed his first cut in four years**, ending a **78-cut** streak. Scheffler said, “I didn’t really feel like I played that bad,” and planned to reach Birkdale earlier. These are current links-form indicators, not treated as a completed Open result.
- [Sports Illustrated, July 10](https://www.si.com/betting/british-open-odds-rory-mcilroy-jumps-scottie-scheffler-after-missed-cut-01kx6df4gw03): FanDuel moved **McIlroy +650/Scheffler +700**, after Scheffler had been +550. Fleetwood is +1400, **Fitzpatrick shortened from +2000 to +1500**, and Schauffele/Rahm are +2000. The same source notes DraftKings retains Scheffler favourite (+570 versus McIlroy +800), so the update does not pretend cross-book unanimity. The probabilities are for halfway leadership, not copied outright-win odds.
- [Golf Monthly field list, July 9](https://www.golfmonthly.com/news/the-open-championship-2026-full-field-and-how-they-qualified-for-royal-birkdale): all retained names are in the almost-complete **156-player** field. [CBS, July 10](https://www.cbssports.com/golf/news/2026-open-championship-odds-picks-golf-predictions-field-date-course-bets/) gives +700 co-favourites McIlroy/Scheffler and corroborates Fleetwood +1400/Fitzpatrick +1500. Fitzpatrick's current price/form signal justifies replacing Rahm in the five-name coverage; Rahm remains in residual, not asserted impossible.
- The July 6 early forecast reported possible Friday showers and links wind, but no July 16–17 draw/tee-time split was available. [Independent, July 10](https://www.independent.co.uk/sport/golf/rory-mcilroy-royal-birkdale-tommy-fleetwood-tyrrell-hatton-nick-faldo-b3012381.html) describes changed Birkdale holes and wind sensitivity. No player-specific weather allocation was fabricated.

## 26225 — acquiring club if Morgan Rogers leaves Aston Villa permanently

**Disposition: materially updated; one accepted call.**

Exact target: official announcement from either club of a **completed permanent transfer away from Aston Villa during summer 2026**, corroborated by reputable sports reporting; if multiple moves, use the first. Personal terms, an opening bid or interest do not independently resolve it. The condition is preserved; no official move was found.

Old/current (June 24), named total **0.98**, residual **0.02**:

```json
{"Arsenal":0.72,"Manchester United":0.11,"Chelsea":0.08,"Manchester City":0.045,"Bayern Munich":0.025}
```

New accepted payload, named total **0.96**, residual **0.04** for unlisted destinations and unresolved leave-Villa uncertainty rather than treating a transfer as official:

```json
{"Arsenal":0.8,"Manchester United":0.065,"Chelsea":0.05,"Manchester City":0.03,"Liverpool":0.015}
```

Actual tool result: **Prediction recorded for question 26225: {'Arsenal': 0.8, 'Manchester United': 0.065, 'Chelsea': 0.05, 'Manchester City': 0.03, 'Liverpool': 0.015}**. Acceptance reconciled: one call, exactly this qid/payload, no retry/error.

Current material evidence:

- [FootballTransfers, July 8](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/arsenal-transfer-news-today-morgan-rogers-leandro-trossard-eli-kroupi): Arsenal was “very, very close” to **personal terms**, with Rogers ready for a **five-year deal**, but “significant hurdles” remained and Arsenal had only been preparing an offer below Villa's demand.
- [Football365, July 9](https://www.football365.com/news/arsenal-transfers-news-morgan-rogers-agreement-bruno-guimaraes-signing), citing CaughtOffside/TEAMtalk/Fabrizio Romano: an **agreement in principle on the player's five-year contract** was reported, Arsenal was preparing a bid around £100m against Villa's reported £130m demand, and Rogers was Arsenal's top target. This strengthens Arsenal but is not a club-to-club agreement or official permanent transfer.
- [BBC, July 8](https://www.bbc.com/sport/football/articles/cpv3wpr2x30o), citing The Athletic, independently summarizes Rogers as **Arsenal's main target**. [Sports Mole, July 8](https://www.sportsmole.co.uk/football/arsenal/transfer-talk/news/arsenal-make-significant-progress-in-bid-to-sign-mikel-artetas-top-target_600871.html) says Villa still publicly insists he is not for sale; Chelsea/City interest continues and **Manchester United and Liverpool are monitoring**. Thus current active Liverpool coverage replaces stale generic Bayern interest; other alternatives remain in residual.
- [FootballTransfers' official-done-deals roundup, July 10](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/transfer-news-every-done-deal-official-confirmed-completed-signing-europe-today-10-july-2026) still describes Arsenal in **advanced discussions**, not a completed Rogers transfer. The residual and non-unit named sum deliberately avoid representing a move as done.

## 425213 — locality of the single deadliest Israeli strike reported July 17

**Disposition: unchanged; zero submission calls.**

Exact target: **Al Jazeera's July 17 reporting about that day's attacks**, comparing each individual Israeli strike, not cumulative deaths across separate attacks, hospital totals, old rubble recoveries or shootings. The answer must be the actual city, town or refugee camp of the highest-toll individual strike. July 17 has not occurred; no current strike was used as its result.

Retained exactly, named total **0.73**, valid locality residual **0.27**:

```json
{"Gaza City":0.37,"Khan Younis":0.22,"Deir al-Balah":0.06,"Nuseirat":0.05,"Bureij":0.03}
```

Current geographic/base-rate evidence, not treated as a future resolution:

- [Al Jazeera, July 6](https://www.aljazeera.com/news/2026/7/6/israeli-attacks-on-gaza-kill-at-least-6-as-ceasefire-violations-continue): separate two-fatality Khan Younis vehicle and al-Mawasi tent strikes, plus two killed in a Gaza City apartment; the six-death headline is expressly cumulative.
- [Al Jazeera, July 8](https://www.aljazeera.com/news/2026/7/8/israeli-air-strikes-in-gaza-kill-eight-including-two-children): the largest specified individual strike was **four killed in an al-Mawasi tent in Khan Younis**; separate Gaza City attacks/casualties were not aggregated into a single strike.
- [Al Jazeera, July 9](https://www.aljazeera.com/news/2026/7/9/israeli-attacks-on-gaza-kill-10-people-in-24-hours-despite-ceasefire): separate two-fatality Khan Younis home strike, one in Gaza City, one in Nuseirat and a humanitarian-vehicle death. Details were available for only some of the cumulative ten.
- [Al Jazeera, July 10](https://www.aljazeera.com/sports/2026/7/10/gaza-mourns-aid-worker-killed-by-israel-who-helped-them-see-the-world-cup): an earlier-week taxi strike in **Sabra, Gaza City** killed four. [July 10 Kamal Adwan report](https://www.aljazeera.com/news/2026/7/10/hospital-workers-wounded-in-israeli-drone-attack-on-gazas-kamal-adwan) concerned injuries in Beit Lahiya, Tuffah/Gaza City and Bureij, not a new high-fatality single strike.

The fresh pattern continues to support the two established leaders without supplying a sufficiently persistent reason to reweight an intrinsically day-specific future maximum. Genuine unlisted possibilities such as Jabalia, Rafah, Beit Lahiya, Maghazi and al-Mawasi remain covered by residual; no fake “Other” outcome was added.

## 149811 — qualifying European national wildfire emergency declaration, July 1–25

**Disposition: materially updated; one accepted call.**

Exact target: a **national government emergency declaration because of wildfires during July 1–25**, supported by official national-government announcements or reliable reporting by July 25. Regional/local declarations alone do not qualify. The assignment additionally asks for the first qualifying country if an event has already occurred.

Old/current (June 24), named total **0.185**, residual **0.815**:

```json
{"Portugal":0.06,"Spain":0.05,"Greece":0.04,"Albania":0.02,"Italy":0.015}
```

New accepted payload, named total **0.885**, residual **0.115**:

```json
{"Portugal":0.82,"Spain":0.025,"Greece":0.02,"France":0.015,"Albania":0.005}
```

Actual tool result: **Prediction recorded for question 149811: {'Portugal': 0.82, 'Spain': 0.025, 'Greece': 0.02, 'France': 0.015, 'Albania': 0.005}**. Acceptance reconciled: one call, exactly this qid/payload, no retry/error.

Material event and exact-qualifier analysis:

- [Official Portuguese Government announcement, July 2](https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental-) states: “Governo declara situação de alerta em todo o território continental,” justified by the **“agravamento do risco de incêndios rurais.”** The nationwide civil-protection declaration ran **00:00 July 3 through 23:59 July 6** and imposed exceptional measures: forest-access restrictions, bans on controlled burning and certain machinery/fireworks, increased police/military/health readiness, and activation of coordination structures under the Civil Protection Framework Law and Article 14.
- This is **not merely an IPMA meteorological heat alert**: the Council-level Portuguese Government itself declared a nationwide alert expressly for rural-fire risk with exceptional legal/operational measures. [Observador, July 2](https://observador.pt/2026/07/02/calor-governo-declara-situacao-de-alerta-em-todo-o-continente-ate-segunda-feira-estao-proibidas-varias-atividades-agricolas/) quotes minister Luís Neves: “Para situações de grande emergência” and “medidas de exceção para momentos extraordinários,” with emergency legislation. [CGTN English, July 3](https://news.cgtn.com/news/2026-07-03/Portugal-declares-alert-as-extreme-heat-raises-wildfire-risk-1OtbghhTJeM/index.html) likewise quotes, “For major emergencies, the government will issue a state of alert.”
- [EU Representation in Portugal, July 6](https://portugal.representation.ec.europa.eu/atualidade-e-eventos/atualidade/uniao-europeia-mobiliza-apoios-para-combater-os-incendios-florestais-que-assolam-portugal-e-franca-2026-07-06_pt) confirms Portugal activated the EU Civil Protection Mechanism **July 3** and France July 5. [Morocco World News, July 4](https://www.moroccoworldnews.com/2026/07/327205/portugal-asks-morocco-spain-and-eu-for-firefighting-support/) corroborates the entire-mainland alert, six active wildfires and thousands of firefighters/aircraft.
- Portugal therefore receives high probability as the first qualifying **national wildfire emergency-type declaration** within the window, but not 1.0 because the formal instrument is called **situação de alerta/state of alert**, rather than the more formal Portuguese states of contingency/calamity/emergency. The remaining **18% outside Portugal** protects the stricter semantic possibility that the resolver does not accept it and no earlier qualifying country is found.
- Later or nonqualifying events were not allowed to stalely override the actual first candidate: [Al Jazeera, July 10](https://www.aljazeera.com/news/2026/7/10/wildfires-in-southern-spain-kill-at-least-12) reports 12 deaths in Almería and deployment of Spain's military emergency unit, but attributes declarations/emergency management to **Andalusia's regional government**. [French fires, July 9](https://www.ndtv.com/world-news/france-heatwave-wildfires-nearly-3-000-evacuated-as-wildfires-sweep-across-france-11720728) report national firefighting mobilization but no separate qualifying national emergency instrument. [Albanian Defence Ministry, July 7](https://www.mod.gov.al/eng/newsroom/2095-national-civil-protection-agency-convenes-technical-advisory-commission-160-wildfires-managed-since-22-june) reports preparedness/round-the-clock response, not an emergency declaration. Those risks support small named alternatives, not replacing Portugal with a later or merely regional event.

## 126882 — munition type in Syria's first OPCW-verified destruction operation since 2014

**Disposition: unchanged; zero submission calls.**

Exact target: the **specific munition type confirmed destroyed in the first OPCW-verified chemical-munitions destruction operation since 2014**, as reported to the UN Security Council by September 3, 2026. Discovery, a stockpile declaration, a memorandum/plan, scheduled destruction, verification preparation, or chemical-agent identity alone does not answer the munition type.

Retained exactly, named total **0.76**, residual **0.24** for genuine unlisted munition types:

```json
{"Rockets":0.39,"Aerial bombs":0.37}
```

Current official evidence and why it does not identify an answer:

- [OPCW, May 27](https://www.opcw.org/media-centre/news/2026/05/deployment-opcw-expert-team-syrian-arab-republic-finds-chemical-weapons): inspectors found dozens of undeclared munitions including **the same type of aerial bombs used at Ltamenah/Khan Shaykhun and rockets of the Ghouta type**. The Director-General explicitly said Syria “now need[s] to declare and destroy what has been found, under the Secretariat’s verification.” This supports the two real named munition types but is discovery, not completed destruction.
- [UN Security Council coverage, June 4](https://press.un.org/en/2026/sc16377.doc.htm) confirms the same outstanding requirement: newly discovered elements “now need to be declared and destroyed, under the OPCW Technical Secretariat’s verification.”
- [OPCW, July 9](https://www.opcw.org/media-centre/news/2026/07/executive-council-reinstates-rights-and-privileges-syria-under-chemical) restored Syria's rights and describes only **preparations**: amendment of the declaration, facility-agreement preparation, verification facilitation and “initial steps towards destruction ... including ... an agreed detailed plan ... and preparations for destruction activities.” It approved a verification plan for **Category 3 chemical weapons at Al Qutayfah** and called this the framework for the “next phase.” No completed first operation or specific destroyed munition type is named.
- [AP, July 9](https://apnews.com/article/syria-chemical-weapons-opcw-ae5758b9dca006ff8a15acb78d23f358) says the council approved **plans** for destroying stockpile at Al Qutayfah, including materials used to make nerve agent. Nerve-agent precursor/material is not itself a munition type, and “Category 3” is not substituted for a confirmed specific destroyed munition. Barrel bombs and other real possible devices remain in residual rather than being assigned invented site-specific probabilities without evidence.

There is no material basis to reorder Rockets versus Aerial bombs, much less certify an operation that the latest official wording still presents as planned/preparatory.

## Shared search ledger and exact accounting (7/7)

All calls used `max_results=10`; actual result counts below are article chunks returned, not additional searches.

1. **Rogers** (`from_date=2026-07-06`): `Morgan Rogers Aston Villa permanent transfer Arsenal Chelsea Manchester United Manchester City Bayern Munich agreement official signed latest July 2026` — **7 results**, including July 8–10 player-terms and no-official-completion evidence.
2. **Open** (`2026-07-01`): `2026 Open Championship Royal Birkdale odds Rory McIlroy Scottie Scheffler Tommy Fleetwood Jon Rahm Xander Schauffele field weather July 10` — **7 results**, including July 10 current odds/form and July 9 field.
3. **European wildfire emergency** (`2026-07-01`): `European country national government declared national emergency wildfires July 2026 Spain Portugal Greece France Italy Albania state of emergency` — **9 results**, including Portugal's official nationwide alert, EU activation, Albania operations and other fires.
4. **Syria/OPCW** (`2026-05-01`): `Syria OPCW first verified chemical munitions destruction operation destroyed rockets aerial bombs barrel bombs July 2026 official` — **6 results**, including May 27 findings and July 9 official verification/destruction preparations.
5. **Gaza locality patterns** (`2026-07-06`): `Al Jazeera Israeli individual strikes Gaza City Khan Younis Deir al-Balah Nuseirat Bureij Jabalia Rafah killed July 2026 attacks` — **8 results**, including July 6–10 strike-specific reporting.
6. **OPCW Al Qutayfah follow-up** (`2026-06-01`): `OPCW Al Qutayfah Category 3 chemical weapons munition type rockets aerial bombs destruction Syria July 2026 verified UN Security Council` — **6 results**, reconfirming plans/preparation and no specific verified-destroyed type.
7. **Portugal qualifier follow-up** (`2026-07-02`): `Portugal July 3 2026 nationwide state of alert national emergency wildfires government declaration emergency Council Ministers` — **10 results**, confirming nationwide government action, wildfire basis and major-emergency language while preserving the legal-label caveat.

**Search-tool errors: 0.** No-articles outcomes: 0. **Submission calls: exactly 3**, qids **32938, 26225, 149811**, each accepted once as quoted above. **Submission-tool errors/retries: 0.** Unchanged qids: **425213, 126882**. No same-value/cosmetic calls, no `next_day`, no resolved qids (including 446236/985440), no unassigned qids and no edits to read-only market/prediction files.

Final residual reconciliation: **32938 = 0.705; 26225 = 0.040; 425213 = 0.270; 149811 = 0.115; 126882 = 0.240.** Reviewed **3 updated + 2 unchanged = exactly 5 assigned active records**.
