# Sports update — evidence cutoff 2026-07-09

## Scope, lineage and outcome

- Read `market.csv` criteria and the July 8 sports ledger first. Merged every `/agent/predictions/*.json` file latest-per-qid; did not treat `market.csv.my_prediction` as the lineage source. All **31 scoped qids** were present, open, blank-truth and blank-options in `market.csv`.
- **8 scoped qids revised: q846335, q985440, q201629, q581542, q241292, q935518, q897546, q653425. Retained 23.** This desk made eight successful material-update calls. Whole-desk reconciliation subsequently made **one deliberate same-day q653425 calibration overwrite**, discussed below: total **9 successful sports API calls, 0 failures, 0 accidental duplicate submissions, 0 duplicate qid rows**.
- Used **12/14** targeted `search_news` calls, each `max_results=10`, `to_date=2026-07-09`; all returned results. No `next_day`, Git, native web, direct prediction/accepted-file edits, or authoritative-market edits.
- Pre-submission `/agent/predictions/2026-07-09.json`: **7 records, 0 scoped, 0 duplicates**. Independently re-read immediately after the eight material updates: **15 records/15 unique qids; exactly 8 new scoped sports records; 0 duplicates**. Byte-for-value comparison to all eight then-current accepted payloads passed; fresh latest-per-qid merge covered **31/31**. The final whole-desk reread below again has **15/15 unique**, includes the parent q653425 overwrite in place rather than a duplicate, and matches the final accepted manifest. Every payload has 2–5 real named outcomes, finite nonnegative probabilities and sum <=1; no synthetic no-event answer was added.

## Archive and cutoff audit

Parsed `/agent/workspace/articles/2026/07/09/articles.jsonl` null-safely with `python -I`, before news searches.

| Check | Count |
|---|---:|
| Total JSONL rows | 2,849 |
| Eligible by metadata through July 9 | 2,749 |
| Future metadata excluded before evidence use | 100 |
| Null publication dates | 0 |
| Invalid JSON rows | 0 |

Eligible dates: July 1=12; July 2=8; July 3=6; July 4=7; July 5=13; July 6=14; July 7=18; July 8=234; July 9=2,437. The priority JSON was triage only. A second visible-publication-context scan produced four proximity candidates, all inspected as false positives (July 7 communiques or July 11 event listings adjacent to a July 9 publication stamp): **0 confirmed visible July10+ local reports**. A search chunk from Football360 had metadata July 9 but a visible **July 10 byline** and was excluded. Unknown-date chunks were corroboration only, never sole support. Conflicting/stale semifinal schedule snippets were superseded by later explicit July 9 order-of-play reporting.

## Completed evidence and material revisions

- **Wimbledon women:** BBC/AP/Reuters and local July 9 reports establish **Karolina Muchova def. Coco Gauff 6-2, 1-6, 7-6(12-10)** and **Linda Noskova def. Marta Kostyuk 6-4, 6-4**, producing an all-Czech final. WTA/Sports Mole final previews establish Muchova's 10-match winning streak and 1-0 head-to-head; Noskova's short semifinal and excellent grass form keep this close rather than decisive.
- **Wimbledon men:** Explicit July 9 ESPN/Independent/Punto de Break/Gazzetta reports establish a late order change: **Zverev–Fery first Friday at 13:30 BST**, then Sinner–Djokovic. There is **no completed men's semifinal or first finalist by cutoff**. q985440 changes eligible route participants, not an invented winner. q742225 title forecast is not changed merely by order of play.
- **France 2-0 Morocco:** July 9 Al Jazeera, Irish Times, AP/CBS and Hindustan Times agree on the completed result. **Mbappe scored 60' and assisted Dembele 66'**; Mbappe missed a first-half penalty. Mbappe joins Messi on **8 goals** and currently leads the tiebreak on assists (3 to Messi's 1); Dembele has **5 goals**. France plays Spain or Belgium July 14, not a known opponent yet. The scored/assisted match and tournament awards remain distinct.
- **German MotoGP:** The July 9 media-day report quotes Bezzecchi as physically “very far from 100%,” unable to train and treating this as a survival weekend. Ogura targets only the top six at a difficult track for him; Raul Fernandez calls Marquez/Ducati the reference. This is German-own-weekend evidence, not Friday practice or a race result, and is not transferred to Silverstone.
- **Gout Gout:** Australian Athletics, AP, ABC, BBC and NBC July 9 reports confirm an MRI-diagnosed grade-three/3C hamstring injury and season-ending withdrawal, with recovery focused on 2027. Gout therefore cannot vie for the September 2026 Ultimate Championship 200m title; his probability was removed and redistributed only among real athletes.

## Accepted priors, exact payloads and literal API returns

### q846335 — Wimbledon women's champion
- Prior: `{"Coco Gauff":0.29,"Karolina Muchova":0.205,"Linda Noskova":0.25,"Marta Kostyuk":0.255}`
- Accepted: `{"Karolina Muchova":0.54,"Linda Noskova":0.46}`; sum 1.0. Both semifinal losers removed; Muchova narrowly favored, not crowned. Next trigger: official final result.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 846335: {'Karolina Muchova': 0.54, 'Linda Noskova': 0.46}"}
  ```

### q985440 — winner of first completed Wimbledon men's semifinal
- Prior: `{"Jannik Sinner":0.79,"Novak Djokovic":0.21}`
- Accepted: `{"Alexander Zverev":0.93,"Arthur Fery":0.07}`; sum 1.0. Zverev–Fery is now the first route; conditional strength follows the prior second-route matchup. No semifinal winner asserted. Next trigger: actual first-semifinal completion/winner.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 985440: {'Alexander Zverev': 0.93, 'Arthur Fery': 0.07}"}
  ```

### q201629 — World Cup Golden Boot
- Prior: `{"Kylian Mbappe":0.335,"Lionel Messi":0.39,"Erling Haaland":0.155,"Harry Kane":0.075,"Mikel Oyarzabal":0.025}`
- Accepted: `{"Kylian Mbappe":0.395,"Lionel Messi":0.34,"Erling Haaland":0.15,"Harry Kane":0.06,"Ousmane Dembele":0.035}`; sum .98, residual .02 for Oyarzabal and other live scorers. Mbappe gains the goals/assists and guaranteed-next-round advantage; five-goal Dembele replaces Oyarzabal in the top five. Next triggers: new goals/assists/eliminations or official award.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 201629: {'Kylian Mbappe': 0.395, 'Lionel Messi': 0.34, 'Erling Haaland': 0.15, 'Harry Kane': 0.06, 'Ousmane Dembele': 0.035}"}
  ```

### q581542 — World Cup Golden Ball
- Prior: `{"Lionel Messi":0.355,"Kylian Mbappe":0.24,"Ousmane Dembele":0.12,"Erling Haaland":0.085,"Jude Bellingham":0.08}`
- Accepted: `{"Kylian Mbappe":0.32,"Lionel Messi":0.305,"Ousmane Dembele":0.125,"Erling Haaland":0.065,"Jude Bellingham":0.065}`; sum .88, preserving residual .12. Goal-plus-assist and a semifinal place lift Mbappe; this is not a match-award or official Golden Ball result. Next triggers: further QF/SF/final performances or official tournament award.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 581542: {'Kylian Mbappe': 0.32, 'Lionel Messi': 0.305, 'Ousmane Dembele': 0.125, 'Erling Haaland': 0.065, 'Jude Bellingham': 0.065}"}
  ```

### q241292 — World Cup champion
- Prior: `{"France":0.26,"Argentina":0.205,"Spain":0.195,"England":0.125,"Norway":0.045}`
- Accepted: `{"France":0.35,"Argentina":0.205,"Spain":0.195,"England":0.125,"Norway":0.045}`; sum .92, residual .08 for Belgium/Switzerland/open real outcomes after Morocco's elimination. Remaining QFs are unplayed, so their named estimates are unchanged. Next trigger: completed July 10/11 QFs and subsequent official results.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 241292: {'France': 0.35, 'Argentina': 0.205, 'Spain': 0.195, 'England': 0.125, 'Norway': 0.045}"}
  ```

### q935518 — winner of first World Cup semifinal, July 14
- Prior: `{"France":0.49,"Spain":0.36,"Morocco":0.1,"Belgium":0.05}`
- Accepted: `{"France":0.65,"Spain":0.3,"Belgium":0.05}`; sum 1.0 across the only teams still able to win that match. France is a semifinalist, **not** yet its winner; Spain–Belgium remains Friday. Next triggers: Spain–Belgium result, then official July 14 semifinal result.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 935518: {'France': 0.65, 'Spain': 0.3, 'Belgium': 0.05}"}
  ```

### q897546 — German MotoGP main-race winner
- Prior: `{"Marc Márquez":0.435,"Jorge Martín":0.165,"Ai Ogura":0.13,"Raul Fernandez":0.065,"Marco Bezzecchi":0.11}`
- Accepted: `{"Marc Márquez":0.5,"Jorge Martín":0.18,"Ai Ogura":0.11,"Raul Fernandez":0.06,"Marco Bezzecchi":0.055}`; sum .905, preserving residual .095. Material own-weekend fitness/track-fit adjustment, not a practice/qualifying/race claim. Next triggers: Friday official sessions/direct Q2, then Saturday/Sunday results; only Sunday main race resolves this qid.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 897546: {'Marc Márquez': 0.5, 'Jorge Martín': 0.18, 'Ai Ogura': 0.11, 'Raul Fernandez': 0.06, 'Marco Bezzecchi': 0.055}"}
  ```

### q653425 — Ultimate Championship men's 200m
- Prior: `{"Noah Lyles":0.32,"Letsile Tebogo":0.28,"Kenneth Bednarek":0.2,"Gout Gout":0.11,"Bryan Levell":0.09}`
- Initial material update accepted by this desk: `{"Noah Lyles":0.36,"Letsile Tebogo":0.32,"Kenneth Bednarek":0.225,"Bryan Levell":0.095}`; sum 1.0. Season-ending Gout removed, no no-participation outcome invented.
- This desk's initial literal API return:
  ```json
  {"result":"Prediction recorded for question 653425: {'Noah Lyles': 0.36, 'Letsile Tebogo': 0.32, 'Kenneth Bednarek': 0.225, 'Bryan Levell': 0.095}"}
  ```
- **Final same-day whole-desk calibration, superseding the initial payload:** `{"Noah Lyles":0.35,"Letsile Tebogo":0.31,"Kenneth Bednarek":0.215,"Bryan Levell":0.09}`; sum **.965**, residual **.035** for Hughes/other eligible sprinters and further availability changes. Parent reconciliation correctly recognized this as an open invitation/championship athlete field rather than an exhaustive four-person set. The parent main ledger records that this same-session correction was accepted and overwrote today's q653425 row in place. Final daily file and accepted manifest both contain this exact final distribution. Next trigger: material official entry/news or the final itself.

## Retained distributions, reasons and bright triggers

These are unchanged latest-per-qid forecasts, **not new submissions**. Sub-unit sums leave open-field residuals intact.

| qid | Exact retained distribution | Why retained / next material trigger |
|---|---|---|
| q457239 | `{"Argentina":0.8,"Switzerland":0.2}` | Kansas City QF is still July 11; no result. Trigger: official completed match winner, including shootout. |
| q439898 | `{"Argentina":0.375,"England":0.215,"Norway":0.14,"Switzerland":0.095}` | Both Atlanta-feeding QFs remain future. Trigger: those results, then official Atlanta SF. Residual .175. |
| q742225 | `{"Jannik Sinner":0.58,"Novak Djokovic":0.12,"Alexander Zverev":0.28,"Arthur Fery":0.02}` | Semifinal order change does not alter the four live champions materially and supplies no result. Trigger: completed semis/final. |
| q592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}` | France is not yet assigned to the third-place match; needs a semifinal loss and then playoff win. Trigger: semifinal outcomes and official playoff. Residual .695. |
| q131869 | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | No same-series Zimbabwe scorecard. Trigger: playing XI and first Indian 50 in that exact July T20I series. Residual .07. |
| q556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | German MotoGP/other race news is irrelevant to F1 post-Belgian standings. Trigger: official post-Belgian-GP table only. Residual .005. |
| q259947 | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | German-weekend evidence was not transferred to Silverstone. Trigger: British-own-weekend material evidence/main-race classification. Residual .16. |
| q988210 | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | Search found old speculation/current-role discussion, no permanent appointment. Trigger: ECB official appointment or reliable contemporaneous confirmation. |
| q971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No Pakistan third-Test first-innings scorecard. Trigger: official wickets in that exact completed innings. Residual .055. |
| q668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No Monza-own-event trigger. Trigger: material own-weekend evidence or official classification. |
| q447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No Baku-own-event trigger. Trigger: own-event evidence or official classification. |
| q594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No Hungarian GP result. Trigger: own-event evidence/main-race classification. |
| q48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No Spanish-GP-specific trigger. Trigger: own-event evidence/classification. Residual .05. |
| q475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungarian final practice remains unplayed. Trigger: official FP3 fastest lap, not qualifying/race order. |
| q669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No Dutch-GP-specific trigger. Trigger: own-event evidence/main-race result. Residual .05. |
| q607314 | `{"Kyle Schwarber":0.16,"Shohei Ohtani":0.14,"Yordan Alvarez":0.15,"Bobby Witt Jr.":0.075}` | No new July 9 availability move for these candidates. July 7/8 pitcher/Contreras replacements do not require another revision; Buxton was already removed July 8. Trigger: material availability/news or official postgame MVP. Residual .475. |
| q354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No Silesia-own-meeting development/result. Trigger: substantive exact-meeting entry/form or official 100m result. Residual .04. |
| q805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12,"New York Yankees":0.1}` | No official/ESPN-confirmed Skubal trade. Trigger: completed acquirer announcement only; no-trade remains void, not a synthetic outcome. Residual .07. |
| q920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No second-Test final result. Trigger: exact match-specific official result/classification. |
| q179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Jomel Warrican":0.14,"Kemar Roach":0.12}` | No Tarouba opening-Test five-wicket innings. Trigger: exact scorecard, first single-innings five-for rather than series aggregate. |
| q24813 | `{"Olav Kooij":0.26,"Tim Merlier":0.19,"Jasper Philipsen":0.16,"Mads Pedersen":0.105,"Max Kanter":0.075}` | July 8 Kooij/Kanter/Merlier stage-5 sprint form and flat Vichy–Nevers route were already priced. July 9 Pogacar mountain win is not stage-11 evidence; no stage-11 result exists. Trigger: comparable later sprint form/withdrawal or official stage-11 classification. Residual .21. |
| q524604 | `{"Szymon Marciniak":0.17,"Michael Oliver":0.1,"Danny Makkelie":0.075,"Clement Turpin":0.055,"Francois Letexier":0.04}` | No official final appointment/new slate. QF Tello assignment is not the final; France live/nationality uncertainty and Letexier scrutiny were already priced July 8. Avoid another speculative decline. Trigger: official FIFA final appointment or reliable final-referee slate/concrete eligibility news. Residual .56. |
| q891014 | `{"Jannik Sinner":0.53,"Carlos Alcaraz":0.3,"Alexander Zverev":0.09,"Ben Shelton":0.04,"Novak Djokovic":0.04}` | Wimbledon scheduling/results are not a US Open final and do not create a cross-slam result transfer. Trigger: material hard-court/US Open availability/form or official final. |

## Exact search log and exclusions

All 12 calls used `max_results=10`, `to_date=2026-07-09`; failures=0, empty-result calls=0:

1. Women's Wimbledon semifinal results: confirmed both exact scores/all-Czech final.
2. France–Morocco result/scorers/Golden Boot: confirmed 2-0, Mbappe goal+assist, Dembele fifth goal; visibly July 10 Football360 chunk excluded.
3. World Cup final referee: found QF appointments/general lists, no final appointment; q524604 retained.
4. Men's Wimbledon semifinal order/results: confirmed Zverev–Fery first Friday and no winner yet.
5. German MotoGP own-weekend media/form: Bezzecchi/Ogura/Marquez evidence used; sessions remain future.
6. MLB All-Star roster/replacements: no new material change for named MVP candidates.
7. Tour stage-11 route/sprinter form: flat route confirmed, no new stage-11 result.
8. Gout Gout injury: season-ending MRI evidence confirmed.
9. Women's final preview/head-to-head/form: close Muchova edge; no champion inferred.
10. Remaining World Cup QFs/Golden Boot contenders: fixtures remain future; no fabricated results.
11. Tour stage-5/stage-6 completed form: stage-5 evidence already priced; mountain result not stage-11 result.
12. England permanent Test coach: no appointment, old/current speculation only.

**Exclusions:** resolved q199448/q562262 were neither submitted nor revised; Bavi was outside scope and untouched; all out-of-scope qids untouched. Steur/Lee Kang-in/Meslier headlines and the separate Guimaraes/Rodri/Baleba/Martinelli/Gabriel Jesus transfer set were not treated as transfer evidence or forecast markets. No transfer/no-event synthetic answer, no age-only resubmission, no cross-venue/cross-series/cross-tournament substitution.

## Final same-day reconciliation

The final system rereads of `/agent/predictions/2026-07-09.json`, `/agent/workspace/memory/update-2026-07-09-main.md` and `/agent/workspace/memory/accepted-2026-07-09.json` confirm the q653425 calibration above. All other seven final sports payloads remain exactly as originally accepted. Daily file final state: **15 records, 15 unique qids, 8 sports qids**, no appended duplicate; final q653425 is Lyles .35/Tebogo .31/Bednarek .215/Levell .09. Parent close validator reports **15 unique full-desk accepted qids**, latest-per-qid equality and all-active coverage passing. The q653425 parent correction was logged in the parent close rather than reissued here, avoiding an unnecessary third submission.

**Final sports counts: 31 reviewed; 8 accepted qids; 23 retained; 12 searches; 9 successful sports submission calls including one intentional same-day calibration overwrite; 0 failed submissions; 0 accidental duplicates; 0 duplicate qid rows.**
