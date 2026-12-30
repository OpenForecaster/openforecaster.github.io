# Motorsport review — simulated 2026-06-28

Scope: exactly **747581, 556116, 897546, 259947, 918398**. Used **16 date-capped news searches**, with no evidence later than June 28. Four materially changed forecasts were submitted exactly once and accepted; **918398 was unchanged and received no call**. Every changed payload has five real named candidates, no placeholder, and total probability <=1.0. No market/prediction edits, no other qids, and no date advance.

## Shared June 28 evidence

### Austrian F1 Grand Prix, completed Sunday race

- Russell's pole-to-win result is confirmed by multiple June 28 contemporaneous reports: **George Russell** won by 1.6 seconds over **Max Verstappen**, with **Kimi Antonelli** third only 0.3 seconds behind Verstappen. This was Russell's second GP win of 2026 and first since Australia.
- Verified final top ten: **1 Russell, 2 Verstappen, 3 Antonelli, 4 Oscar Piastri, 5 Lewis Hamilton, 6 Isack Hadjar, 7 Lando Norris, 8 Charles Leclerc, 9 Arvid Lindblad, 10 Liam Lawson**. This is the main race, not Saturday qualifying.
- Official pre-race table was Antonelli 156, Hamilton 115, Russell 106, Leclerc 75, Norris 73, Piastri 68, Verstappen 55. Applying standard main-race points to the final top ten and cross-checking reports of Russell reclaiming second and cutting Antonelli's lead to 40 gives current totals/order: **Antonelli 171, Russell 131, Hamilton 125, Piastri 80, Leclerc 79, Norris 79, Verstappen 73**. Leclerc and Norris are level on points; ordering between them is not material here.
- Russell overcame a broken drinks system and managed the race from pole. Antonelli had early off-track moments (two possible gaining-advantage incidents, both no further action), an unfortunately timed stop before a VSC, and reported poor brake confidence/uneven brake temperature, but recovered to P3 and pressured Verstappen.
- Hamilton battled Verstappen; Verstappen demanded a penalty after running through gravel, but stewards took no further action. Hamilton reported power/temperature concerns, Ferrari struggled with tyre use, and his three-stop strategy left him P5. Leclerc suffered tyre/front-wing problems and four stops en route P8. Norris reported no pace and also went off at T3, finishing P7. These are actual race events, not Friday extrapolation.
- Post-Austria, Russell leads Hamilton by six points for second, reversing Hamilton's prior nine-point lead. Britain and Belgium remain before the Belgian post-race target.

### Dutch MotoGP at Assen, completed Sunday main race

- Official MotoGP's June 28 report confirms **Ai Ogura won his maiden premier-class GP**, ahead of Trackhouse teammate **Raul Fernandez** and **Jorge Martin**. Aprilia swept the podium. Fernandez was the Saturday sprint winner, not Sunday's winner.
- Final relevant classification: **Ogura P1, Raul Fernandez P2, Martin P3, Fabio Di Giannantonio P4, Alex Marquez P5, Enea Bastianini P6, Marc Marquez P7**, Quartararo P8, Binder P9, Rins P10. Bezzecchi, Acosta and Bagnaia retired.
- Marc Marquez crossed sixth but received a **post-race one-position track-limits penalty for the final lap**, dropping him to P7. Di Giannantonio received a **long-lap penalty during the race** for cutting the final chicane without losing sufficient time, served it, and recovered to P4. These penalties are distinct; the Marc penalty was not an injury or pre-race grid sanction.
- Bezzecchi crashed heavily at high-speed Turn 15 on lap 2. Aprilia said he was fully conscious with normal movement in all limbs and no immediate major neuro/systemic findings, but had **strong cervical pain** and was sent to Groningen hospital for diagnostic scans. As of the last June 28 evidence, those results and his Sachsenring fitness were not yet confirmed; no fracture or clearance is assumed.
- Acosta retired after losing feeling in three fingers and unable to sense the brake lever properly. He identified **right-hand carpal tunnel syndrome, not arm pump**, said surgery would occur Tuesday, and expected to be fit for Sachsenring in two weeks. This expectation is not treated as a medical clearance.
- Bagnaia retired with a brake problem, not a reported injury. Fermin Aldeguer did not start after a Friday T7 vertebral fracture; he is outside the submitted top-five sets.
- Post-Assen championship points: **Martin 193, Bezzecchi 186, Di Giannantonio 177, Ogura 168, Marc Marquez 153, Raul Fernandez 138, Acosta 133, Bagnaia 130**. Martin leads Bezzecchi by seven and Ogura is 25 from the lead.

## Exact accepted material revisions

### qid 747581 — Who will win the 2026 Formula One British Grand Prix?

Old: Antonelli .38, Hamilton .23, Russell .21, Leclerc .07, Norris .03 (total .92).

New conclusion: Antonelli remains the narrow win leader after recovering to P3 despite actual race complications. Russell rises materially after pole/victory; Verstappen's upgraded Red Bull earned P2 and is now explicitly included. Hamilton's fading P5 and Ferrari's race deficits lower him; Piastri replaces the P8 Leclerc in the five-name set. Norris's P7/no-pace evidence remains in residual mass rather than treating it as zero.

**Exact accepted call:**
```json
{"question_id":"747581","outcomes":{"Kimi Antonelli":0.32,"George Russell":0.28,"Max Verstappen":0.15,"Lewis Hamilton":0.15,"Oscar Piastri":0.04}}
```
Tool outcome: `Prediction recorded for question 747581: {'Kimi Antonelli': 0.32, 'George Russell': 0.28, 'Max Verstappen': 0.15, 'Lewis Hamilton': 0.15, 'Oscar Piastri': 0.04}`

Total **0.94** (residual .06 includes all unlisted drivers).

### qid 556116 — Which driver will rank second in the Formula One drivers' championship immediately after the 2026 Belgian Grand Prix?

Old: Hamilton .42, Russell .40, Antonelli .09, Leclerc .03, Norris .02 (total .96).

New conclusion: Russell is now six points ahead of Hamilton after a 25-to-10 Austrian points swing and Mercedes won while Ferrari finished P5/P8. Russell therefore becomes the clear but not overwhelming leader for second after the remaining two rounds. Antonelli is 40 clear of Russell and 46 clear of Hamilton, reducing his chance of falling to second by Belgium but retaining accident/non-score scenarios.

**Exact accepted call:**
```json
{"question_id":"556116","outcomes":{"George Russell":0.55,"Lewis Hamilton":0.31,"Kimi Antonelli":0.07,"Charles Leclerc":0.02,"Lando Norris":0.01}}
```
Tool outcome: `Prediction recorded for question 556116: {'George Russell': 0.55, 'Lewis Hamilton': 0.31, 'Kimi Antonelli': 0.07, 'Charles Leclerc': 0.02, 'Lando Norris': 0.01}`

Total **0.96** (residual .04).

### qid 897546 — Who will win the 2026 MotoGP German Grand Prix?

Old: Marc Marquez .55, Bezzecchi .17, Jorge Martin .08, Bagnaia .07, Acosta .03 (total .90).

New conclusion: Marc remains the single most likely winner due to established Sachsenring-specific strength, but falls after an actual P7/penalty and Aprilia's Assen 1-2-3. New championship leader Martin and Assen winner Ogura gain. Near-term Bezzecchi uncertainty is material because his hospital scans were pending only two weeks before the German GP. Di Giannantonio (P4, third in points) replaces Bagnaia in the five-name set; surgery-bound Acosta is left in residual mass.

**Exact accepted call:**
```json
{"question_id":"897546","outcomes":{"Marc Marquez":0.45,"Jorge Martin":0.17,"Ai Ogura":0.13,"Marco Bezzecchi":0.09,"Fabio Di Giannantonio":0.06}}
```
Tool outcome: `Prediction recorded for question 897546: {'Marc Marquez': 0.45, 'Jorge Martin': 0.17, 'Ai Ogura': 0.13, 'Marco Bezzecchi': 0.09, 'Fabio Di Giannantonio': 0.06}`

Total **0.90** (residual .10 includes Bagnaia, Acosta and other riders).

### qid 259947 — Who will win the main MotoGP race at the 2026 British Grand Prix?

Old: Bezzecchi .25, Marc Márquez .19, Jorge Martín .17, Fabio Di Giannantonio .095, Francesco Bagnaia .065 (total .77).

New conclusion: Jorge Martín becomes the narrow leading named candidate after P3/the championship lead, with new Assen main-race winner Ai Ogura explicitly added. Bezzecchi retains substantial Silverstone/Aprilia upside despite three consecutive Sunday zeros and pending cervical scans, but is lowered less severely than for Germany because Britain is farther away. Marc and Bagnaia weaken after P7/DNF; Di Giannantonio remains close to prior after recovering from an in-race long lap to P4.

**Exact accepted call:**
```json
{"question_id":"259947","outcomes":{"Marc Márquez":0.15,"Marco Bezzecchi":0.16,"Jorge Martín":0.22,"Fabio Di Giannantonio":0.1,"Ai Ogura":0.17}}
```
Tool outcome: `Prediction recorded for question 259947: {'Marc Márquez': 0.15, 'Marco Bezzecchi': 0.16, 'Jorge Martín': 0.22, 'Fabio Di Giannantonio': 0.1, 'Ai Ogura': 0.17}`

Total **0.80** (residual .20 includes Raul Fernandez, Bagnaia and other riders).

## Unchanged assigned question

### qid 918398 — Which circuit will Formula One announce as the replacement venue for the 2026 Bahrain Grand Prix?

The criteria require **Formula One's first official announcement after May 1, 2026** identifying the circuit. Three dedicated June 24-28 / after-May-1 searches found no such announcement: the Formula1.com domain search returned only a Las Vegas extension, and two broader replacement-venue searches returned no matching article. There is therefore no verified official new development or basis for a material revision.

Retained prediction, **not submitted today**:
```json
{"Istanbul Park":0.26,"Algarve International Circuit":0.07,"Imola Circuit":0.025}
```

No alternative circuit inscriptions are appropriate before an official F1 announcement, and no `None` outcome was inserted because the criteria request a circuit.

## Key dated sources

1. **2026-06-28**, Field Level Media, Russell win / top five / current second / Hamilton-Verstappen battle: https://fieldlevelmedia.com/formula-1/george-russell-nabs-austrian-grand-prix-for-first-win-since-season-opener/
2. **2026-06-28**, Total Motorsport, Austrian final top ten: https://www.total-motorsport.com/who-won-austrian-gp-2026/
3. **2026-06-28**, Sportstar, Russell win, Antonelli lead cut to 40, Hamilton P5 and Leclerc P8: https://sportstar.thehindu.com/motorsport/f1/austrian-grand-prix-2026-george-russell-wins-redbull-ring-verstappen-hamilton-podium-results/article71158366.ece
4. **2026-06-28**, PlanetF1 full race account: Antonelli offs/brake temperature, Hamilton issues, no-penalty decisions and pit strategy: https://www.planetf1.com/news/2026-austrian-grand-prix-report
5. Formula1.com official pre-race driver points baseline: https://www.formula1.com/en/results/2026/drivers
6. **2026-06-28**, official MotoGP (Spanish/Portuguese path), Ogura main-race win, Bezzecchi crash, Acosta/Bagnaia retirement, Di Giannantonio and Marc penalties: https://www.motogp.com/pt/news/2026/06/28/golden-ai-ogura-clinches-maiden-motogp-victory-as-bezzecchi-crashes/1074988
7. **2026-06-28**, Motorsport-Magazin, full Assen final classification and Marc's final-lap penalty: https://www.motorsport-magazin.com/motogp/news-299149-motogp-ergebnis-zum-rennen-in-assen-so-ging-die-dutch-tt-2026-aus/
8. **2026-06-28**, Corriere di Bologna/askanews quoting Aprilia's Bezzecchi medical statement and pending hospital scans: https://ilcorrieredibologna.it/motogp-assen-brutta-caduta-per-bezzecchi-portato-in-ospedale/
9. **2026-06-28**, Crash.net, Acosta carpal tunnel diagnosis, scheduled surgery and expected German return: https://www.crash.net/motogp/news/1099844/1/pedro-acosta-undergo-surgery-after-assen-motogp-retirement
10. **2026-06-28**, Autosport Web via NTT Docomo, complete post-Assen points table: https://topics.smt.docomo.ne.jp/article/asweb/sports/asweb-20260628_1329483

**Accepted qids: 747581, 556116, 897546, 259947. Unchanged: 918398. No submission errors or retries.**
