# Sports update — evidence cutoff 2026-07-11

## Scope and result

- Reviewed **37 active qids**: the original 33 (`742225,897546,439898,201629,241292,581542,592683,24813,524604,653425,891014,277746,372528,418046,32938,607314,354508,805635,920782,179451,971366,556116,259947,988210,668636,447470,594916,48458,475441,669987,674079,906651,131869`) plus coordinator additions **q443143 (DC WTA champion), q608158 (US Open women's champion), q260735 (Cincinnati women's champion), q855662 (Alcaraz's confirmed comeback tournament as of August 20)**.
- Excluded resolved q457239/Argentina, q846335/Noskova, q902592/Khosla Group, q446236/Zhejiang, q985440/Alexander Zverev and q66613/Zhejiang. None received a sports submission.
- Re-read `market.csv` resolution gates/status and merged all prediction files chronologically, latest per qid, rather than using stale cached predictions or treating the accepted manifest as sports lineage. All 37 remain open with blank ground truth.
- Result: **12 material submissions accepted, 25 distributions retained, 0 failed calls, 0 duplicate sports qids**. Every call used one bare active qid. Payloads contain at most five genuine answers, finite nonnegative probabilities and totals <=1. Exhaustive sums are used only for the two known Atlanta semifinalists and four surviving World Cup teams.
- No edits to `market.csv`, prediction files, accepted manifests, parent/main/near ledgers; no simulation advance. This is the only ledger written by this review.

## Local archive and temporal validation

Read `/agent/workspace/articles/2026/07/11/articles.jsonl` null-safely with `python -I` before searches, using `content or description or ''` and excluding publication metadata after July 11.

| Check | Count |
|---|---:|
| Total rows | 2,005 |
| Invalid JSON rows | 0 |
| Eligible through July 11 | 1,937 |
| Future-date rows excluded | 68 (July 12=64; July 20=2; July 31=2) |

Eligible publication dates: July 1=5; July 2=2; July 3=8; July 4=6; July 5=4; July 6=7; July 7=7; July 8=11; July 9=120; July 10=320; July 11=1,447. Visible publication/update timestamps were separately checked; metadata alone did not make a report eligible.

## Verified evidence and implications

- **Wimbledon men:** ATP's July 11 [final preview](https://www.atptour.com/en/news/sinner-zverev-wimbledon-2026-final-preview) leaves Sinner–Zverev scheduled for Sunday July 12 at 4 p.m. BST. Sinner leads the H2H 10–4, with nine straight wins/14 straight sets; this is their first grass meeting. July 10–11 odds around 1.19–1.231 versus 4.33–4.805, and a separate -500/+365 quote, imply roughly 78–80% no-vig for Sinner. Retain **Sinner .79/Zverev .21**: no July 12 champion was inferred.
- **Wimbledon women / future hard courts:** Reuters/Khaleej Times, Al Jazeera and Guardian/Irish Times on July 11 verify **Noskova def. Muchova 6–2, 5–7, 6–3**, surviving five second-set match points against her. The Guardian also documents Noskova's Berlin title and Muchova's semifinal comeback against Gauff. This earns Noskova a modest named slot in q608158/q260735, not favorite status or a mechanical grass-to-hard conversion. There is no verified DC entry, so q443143 retains its field.
- **German MotoGP:** [Official qualifying](https://www.motogp.com/en/news/2026/07/11/marc-marquez-earns-sachsenring-pole-by-0061s-bezzecchi-crashes-in-q2/1076926) and [Grid/sprint reporting](https://www.motorsport.com/motogp/news/motogp-german-gp-full-starting-grid-after-marco-bezzecchis-withdrawal/10838074/) give Marc Márquez pole in 1:19.041, Alex Márquez P2 +.061, Di Giannantonio P3 +.147, Raul P4 +.151 and Ogura P5 +.307; Martín qualifies ninth but starts seventh. Sprint: Marc 20:12.978, Alex +.368, Di Giannantonio +.813, Ogura +3.019, Raul +5.454, Martín +6.155, Bagnaia +7.751. [Official injury report](https://www.motogp.com/en/news/2026/07/11/bezzecchi-to-miss-german-gp-after-collarbone-break/1077577) confirms a displaced/complete left-clavicle fracture and withdrawal for surgery. Sunday's 20-rider **main race** remains unresolved; no evidence was automatically transferred to Silverstone q259947.
- **World Cup:** July 11 [AP](https://apnews.com/article/world-cup-norway-england-score-f246f138c3a8563cb5a0e3f4037e930a) confirms **England 2–1 Norway after extra time**. Schjelderup opened the scoring; Bellingham equalized late in the first half and scored again in the third minute of extra time. Bellingham entered on four and thus reaches six; Kane and Haaland did not score and Norway is eliminated. Pre-quarterfinal Boot table: Mbappé 8/3 assists, Messi 8/1, Haaland 7/0, Kane 6/1, Dembélé 5/2, Bellingham 4/1 ([USA Today](https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/11/world-cup-golden-boot-race-2026-messi-mbappe-haaland-goals-tracker/90888188007/); [Al Jazeera](https://www.aljazeera.com/sports/2026/7/8/fifa-world-cup-golden-boot-race-messi-leads-mbappe-haaland-before-quarterfinals)). Haaland is therefore mathematically out of the Boot race because Mbappé and Messi are already above seven, but retains only a small tournament-award chance. The resolved q457239 truth authoritatively establishes **Argentina** as the other Atlanta semifinalist, but **no timestamp-valid retrieved report established Argentina–Switzerland's final score or scorers**. Argentina's advancement alone informs bracket/opportunity forecasts; no Messi goal or assist was invented. Atlanta is Argentina–England on July 15; France–Spain remains the other semifinal. q592683 still awaits actual semifinal losers.
- **Tour de France:** Official Tour's July 11 [stage report](https://www.letour.fr/en/news/2026/merlier-unleashed/1341487) and July 11 [AP](https://apnews.com/article/tour-stage8-pogacar-vingegaard-a83c03c3a5bf674359e1345124311183) verify **stage 8: Merlier 1st, Girmay 2nd, Kooij 3rd, Philipsen 4th, Kanter 9th**, with Merlier winning consecutive sprints. q24813 remains the flat **stage 11, Vichy–Nevers on July 15**. This is form evidence only, not a stage-11 result.
- **MLB All-Star Game:** July 11 [AP](https://apnews.com/article/all-star-game-replacements-20ffd316361f71b1f2fa55f4d36a1752) says Iván Herrera replaces **Shohei Ohtani** on the NL roster as an injury replacement. Ohtani is removed from q607314. Schwarber remains the home/Phillies NL DH, Alvarez the AL starting DH and Witt the AL starting shortstop. Other replacements include Martinez, Rafaela, Murakami and Peters for Kurtz. Home Run Derby outcomes were not substituted for the post-All-Star-Game MVP gate.
- **Alcaraz / hard courts:** July 9–11 Marca/TNT/Punto de Break reporting reiterates Montreal withdrawal and a **conditional Cincinnati target**, not achieved medical clearance. July 11 [Tennis365](https://www.tennis365.com/tennis-news/greg-rusedski-deeply-concerned-for-carlos-alcaraz-after-watching-him-practice) and [Punto de Break](https://www.puntodebreak.com/en/2026/07/11/i-would-be-very-surprised-if-alcaraz-plays-the-us-open) quote Rusedski after footage of light groundstrokes/movement and no completed real serve; he would be surprised/shocked if Alcaraz played the US Open. q372528/q418046 had not incorporated the direct Cincinnati availability/rust evidence since June 24 and receive a measured discount. q891014/q277746 already received it on July 10, so they were not discounted twice. q855662 moves away from impossible Montreal toward Cincinnati while retaining US Open/other genuine uncertainty. No Cincinnati draw, opponent, completed match loss, walkover or official US Open result was invented.
- **India–Zimbabwe:** ICC's July 6 squad retains Iyer (captain), Tilak, Sooryavanshi, Abhishek and Kishan. July 11 [The Hindu](https://www.thehindu.com/sport/cricket/bishnoi-set-to-replace-injured-varun-in-zimbabwe-tour/article71211287.ece) reports Bishnoi replacing injured Chakaravarthy, with Harshit Rana also out. These bowling changes do not materially reorder likely first-half-century batters. The series starts July 23 in Harare; India–England is separate.

## Exact accepted payloads and literal API returns

| qid | Accepted outcomes; rationale |
|---|---|
| **897546** | `{"Marc Márquez":0.66,"Alex Márquez":0.1,"Fabio Di Giannantonio":0.075,"Ai Ogura":0.06,"Raul Fernandez":0.04}`; sum **.935**. Saturday pole/sprint and Bezzecchi withdrawal; residual .065 includes Martín/Bagnaia/others. Main race still future. |
| **439898** | `{"Argentina":0.55,"England":0.45}`; sum **1**. Authoritative Argentina advancement plus verified England AET win establish an exhaustive two-team Atlanta semifinal; its winner is not claimed. |
| **241292** | `{"France":0.325,"Spain":0.315,"Argentina":0.225,"England":0.135}`; sum **1**. The four surviving teams; calibrated from prior weights after removing Norway/Switzerland's live paths, not a final result. |
| **201629** | `{"Kylian Mbappe":0.42,"Lionel Messi":0.375,"Harry Kane":0.075,"Jude Bellingham":0.07,"Ousmane Dembele":0.04}`; sum **.98**. Haaland removed as mathematically unable to win; Bellingham enters on six. Messi's move reflects bracket opportunity only, not an unverified Argentina goal. |
| **581542** | `{"Kylian Mbappe":0.32,"Lionel Messi":0.32,"Ousmane Dembele":0.115,"Erling Haaland":0.02,"Jude Bellingham":0.12}`; sum **.895**. Bellingham's brace/semifinal raises his Golden Ball case; eliminated Haaland retains only a small award chance. |
| **24813** | `{"Tim Merlier":0.325,"Olav Kooij":0.195,"Biniam Girmay":0.1,"Jasper Philipsen":0.13,"Mads Pedersen":0.075}`; sum **.825**. Stage-8 form introduces Girmay and lifts Merlier; residual .175 includes Kanter/other sprinters. Stage 11 remains future. |
| **607314** | `{"Kyle Schwarber":0.2,"Yordan Alvarez":0.18,"Bobby Witt Jr.":0.095}`; sum **.475**. Ohtani's replacement is binding; broad residual .525 retains the actual All-Star field. |
| **372528** | `{"Jannik Sinner":0.565,"Carlos Alcaraz":0.12,"Alexander Zverev":0.195,"Novak Djokovic":0.045}`; sum **.925**. First direct availability/rust update to this stale Cincinnati champion field; no actual entry or match inferred. |
| **418046** | `{"Jannik Sinner":0.25,"Carlos Alcaraz":0.11,"Alexander Zverev":0.14,"Taylor Fritz":0.095,"Ben Shelton":0.065}`; sum **.66**. Alcaraz discounted as a possible actual conqueror, but this remains conditional on Medvedev losing a completed match; withdrawal/walkover does not qualify. |
| **608158** | `{"Aryna Sabalenka":0.3,"Elena Rybakina":0.2,"Mirra Andreeva":0.17,"Iga Swiatek":0.16,"Linda Noskova":0.1}`; sum **.93**. Adds the new major champion modestly without changing hard-court favorite order; Gauff/other players remain genuine residual. |
| **260735** | `{"Aryna Sabalenka":0.3,"Elena Rybakina":0.25,"Mirra Andreeva":0.16,"Iga Swiatek":0.14,"Linda Noskova":0.09}`; sum **.94**. Separate Cincinnati weighting, not a copy of US Open or Wimbledon strength; residual .06 includes Gauff/others. |
| **855662** | `{"Cincinnati Open":0.65,"US Open":0.18,"Mubadala Citi DC Open":0.01,"Mifel Tennis Open, Los Cabos":0.005}`; sum **.845**. Montreal removed after withdrawal; Cincinnati is the current intended target, but full clearance and the final August 20 confirmation remain uncertain. |

Literal API responses, in call order:

```json
{"result":"Prediction recorded for question 897546: {'Marc Márquez': 0.66, 'Alex Márquez': 0.1, 'Fabio Di Giannantonio': 0.075, 'Ai Ogura': 0.06, 'Raul Fernandez': 0.04}"}
{"result":"Prediction recorded for question 439898: {'Argentina': 0.55, 'England': 0.45}"}
{"result":"Prediction recorded for question 241292: {'France': 0.325, 'Spain': 0.315, 'Argentina': 0.225, 'England': 0.135}"}
{"result":"Prediction recorded for question 201629: {'Kylian Mbappe': 0.42, 'Lionel Messi': 0.375, 'Harry Kane': 0.075, 'Jude Bellingham': 0.07, 'Ousmane Dembele': 0.04}"}
{"result":"Prediction recorded for question 581542: {'Kylian Mbappe': 0.32, 'Lionel Messi': 0.32, 'Ousmane Dembele': 0.115, 'Erling Haaland': 0.02, 'Jude Bellingham': 0.12}"}
{"result":"Prediction recorded for question 24813: {'Tim Merlier': 0.325, 'Olav Kooij': 0.195, 'Biniam Girmay': 0.1, 'Jasper Philipsen': 0.13, 'Mads Pedersen': 0.075}"}
{"result":"Prediction recorded for question 607314: {'Kyle Schwarber': 0.2, 'Yordan Alvarez': 0.18, 'Bobby Witt Jr.': 0.095}"}
{"result":"Prediction recorded for question 372528: {'Jannik Sinner': 0.565, 'Carlos Alcaraz': 0.12, 'Alexander Zverev': 0.195, 'Novak Djokovic': 0.045}"}
{"result":"Prediction recorded for question 418046: {'Jannik Sinner': 0.25, 'Carlos Alcaraz': 0.11, 'Alexander Zverev': 0.14, 'Taylor Fritz': 0.095, 'Ben Shelton': 0.065}"}
{"result":"Prediction recorded for question 608158: {'Aryna Sabalenka': 0.3, 'Elena Rybakina': 0.2, 'Mirra Andreeva': 0.17, 'Iga Swiatek': 0.16, 'Linda Noskova': 0.1}"}
{"result":"Prediction recorded for question 260735: {'Aryna Sabalenka': 0.3, 'Elena Rybakina': 0.25, 'Mirra Andreeva': 0.16, 'Iga Swiatek': 0.14, 'Linda Noskova': 0.09}"}
{"result":"Prediction recorded for question 855662: {'Cincinnati Open': 0.65, 'US Open': 0.18, 'Mubadala Citi DC Open': 0.01, 'Mifel Tennis Open, Los Cabos': 0.005}"}
```

## Exact retained forecasts and own-event triggers

These are unchanged latest values, not age-only submissions.

| qid | Exact retained outcomes | Why / next material trigger |
|---|---|---|
| 742225 | `{"Alexander Zverev":0.21,"Jannik Sinner":0.79}` | Final remains July 12 and prices support .79/.21. Trigger: official final result. |
| 592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}` | No semifinal losers/Third-place participants yet; residual .705. |
| 524604 | `{"Szymon Marciniak":0.17,"Danny Makkelie":0.075,"Michael Oliver":0.1,"Clement Turpin":0.055,"Francois Letexier":0.04}` | No FIFA appointment of the main on-field final referee; residual .56. |
| 653425 | `{"Noah Lyles":0.35,"Letsile Tebogo":0.31,"Kenneth Bednarek":0.215,"Bryan Levell":0.09}` | No new own-race result/field evidence; residual .035. |
| 891014 | `{"Alexander Zverev":0.09,"Ben Shelton":0.04,"Carlos Alcaraz":0.23,"Jannik Sinner":0.555,"Novak Djokovic":0.04}` | July 10 availability/rust discount already applied; today's commentary is not double-counted. Trigger: achieved clearance/entries/results; residual .045. |
| 277746 | `{"Alexander Zverev":0.12,"Ben Shelton":0.07,"Carlos Alcaraz":0.05,"Jannik Sinner":0.22,"João Fonseca":0.09}` | July 10 Alcaraz discount retained; no Djokovic completed-match loss/draw. Conditional market voids if no qualifying loss; residual .45, no synthetic void answer. |
| 32938 | `{"Jon Rahm":0.06,"Rory McIlroy":0.09,"Scottie Scheffler":0.09,"Tommy Fleetwood":0.045,"Viktor Hovland":0.04}` | No Royal Birkdale outright R2 leaderboard yet; Scottish Open remains only form evidence. Residual .675. |
| 354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No new official Silesia women's 100m classification; residual .04. |
| 805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}` | No completed Skubal trade/acquiring club. No-trade condition voids; residual .07, no synthetic answer. |
| 920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No final Tarouba Test result. |
| 179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | Await first WI single-innings five-for in that exact Test. |
| 971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No Pakistan completed first-innings third-Test bowling figures; residual .055. |
| 556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | Await official standings immediately after Belgium only; residual .005. |
| 259947 | `{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}` | British main race is **August 9**; only Bezzecchi's German-weekend withdrawal is confirmed and no recovery timetable/British withdrawal was found. Do not mechanically transfer German form/injury; residual .16. Next: actual Silverstone availability/form or official race. |
| 988210 | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | No ECB permanent appointment. |
| 668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No material Italian-GP own-event trigger. |
| 447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No material Azerbaijan-GP own-event trigger. |
| 594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No material Hungarian main-race trigger. |
| 48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No material Spanish-GP own-event trigger; residual .05. |
| 475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungarian FP3 has not occurred; qualifying/race does not substitute. |
| 669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No material Dutch-GP own-event trigger; residual .05. |
| 674079 | `{"Dricus du Plessis":0.75,"Kamaru Usman":0.25}` | No official UFC Oklahoma City middleweight main-event result. |
| 906651 | `{"Hicham El Guerrouj":0.88,"Josh Kerr":0.07,"Jakob Ingebrigtsen":0.02,"Yared Nuguse":0.01,"Cole Hocker":0.01}` | No outdoor mile record at London; incumbent remains live; residual .01. |
| 131869 | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | Zimbabwe-series bowling replacements do not change this materially; no first fifty yet, and England-series results are excluded; residual .07. |
| 443143 | `{"Marta Kostyuk":0.29,"Leylah Fernandez":0.18,"Victoria Mboko":0.14,"Emma Raducanu":0.13,"Iva Jovic":0.12}` | Coordinator addition. No verified Noskova DC entry/draw or own-event result, so no field insertion merely from Wimbledon; residual .14. Trigger: official DC field/results. |

## Search ledger and cutoff exclusions

Used **14/14 targeted `search_news` calls**, each `max_results=10`, `to_date=2026-07-11`, no `from_date`. Last displayed global counter after the cap was **1,714 remaining of 3,000**. Queries, verbatim:

1. `Jannik Sinner Alexander Zverev Wimbledon men's final July 12 2026 preview odds favorite final not yet played`
2. `German MotoGP 2026 Saturday Marc Marquez pole sprint results Bezzecchi crash Sunday main race grid Raul Fernandez Ogura Martin`
3. `Argentina Switzerland World Cup quarterfinal July 11 2026 final score result scorers Messi completed match`
4. `England Norway World Cup quarterfinal July 11 2026 actual match status kickoff lineup result completed`
5. `MLB 2026 All-Star Game roster replacements July 11 Schwarber Yordan Alvarez Ohtani Bobby Witt MVP Philadelphia not Home Run Derby`
6. `"Argentina" "Switzerland" "semifinal" Messi goals "July 11, 2026" result 2-1 3-1 1-0`
7. `"England" "Norway" "2-1" full-time extra time Bellingham July 11 2026 semifinal result`
8. `Tour de France July 11 2026 stage 8 result Tim Merlier back to back sprint stage 11 Vichy Nevers`
9. `Carlos Alcaraz July 11 2026 wrist Cincinnati Open US Open Montreal withdrawal practice return availability hard court`
10. `Argentina beats Switzerland to reach World Cup semifinal Atlanta Messi Alvarez final score AP Reuters July 11 2026 Kansas City`
11. `World Cup 2026 Golden Boot standings after England Norway July 11 Bellingham six goals Mbappe 8 Messi 8 Haaland 7 Kane 6 Dembele`
12. `India Zimbabwe T20I series July 23 2026 squad Abhishek Tilak Varma Sooryavanshi Ishan Kishan Shreyas Iyer latest July 11`
13. `Argentina Switzerland 2026 quarterfinal full-time final whistle goals Messi Lautaro Alvarez score reaches semifinals AP News`
14. `Switzerland Argentina July 11 2026 World Cup match report final result scorers 1-0 2-0 2-1 3-1 semifinal`

- Five Argentina-specific calls (3, 6, 10, 13, 14), plus overlapping bracket contexts, returned previews, lineups, incomplete/live score states or timestamp-ineligible pages; they did **not** yield a valid completed score/scorers. Al Jazeera showed pre-match and a 01:00 GMT Sunday kickoff; Indian Express metadata was July 11 but visibly updated **July 12 03:29 IST**; ABC was visibly **July 12**. These and the visibly July 12 ESPN Wimbledon preview were excluded.
- Local future-dated reports including “Confident Zverev…” and “Back-to-back sprint wins for Tim Merlier…” were excluded. Merlier's completed stage-8 result instead relies on timestamp-valid July 11 official Tour/AP/L'Équipe reports above.
- The four coordinator-added tennis assessments used eligible local reporting and the already exhausted search evidence; no extra search calls were made and no parent/near files were changed.
- No eligibly reported new own-event result was found for the retained golf, F1, athletics, cricket, trade or referee questions. Their inactivity is a no-op decision, not an assertion that nothing can occur later.

## Post-call lineage reconciliation

- `/agent/workspace/predictions/2026-07-11.json` existed with **3 other-desk records** before sports writes and was re-read after them. At the sports close it contains **15 records / 15 unique qids**: the original other-desk q329053, q981188, q617889 plus exactly the 12 sports records above.
- Sports file check: **12/12 unique, 12/12 exact literal-payload matches, 0 rejected, 0 duplicates**. The historical July 10 `q742225` prefix rejection was not repeated; all July 11 calls used bare active qids.
- Recomputed chronological latest-per-qid across **18 dated prediction files** through July 11: **37/37 scoped qids covered, 0 missing, 0 non-open**, and every accepted qid's latest distribution matches the daily record. The other 25 match the exact retained table above.
- Validation over all 37 latest values passed: 1–5 real answers, finite nonnegative probabilities, sum <=1, no invalid qid prefixes or synthetic no-event labels. Genuine open-field/conditional residuals were preserved except for the actually exhaustive Atlanta and four-team title fields.
- July 10 had 13 unique accepted daily qids, including 8 sports updates. July 11's sports close is **12 accepted +25 retained across 37**, additive only at the API; no stored file or manifest was manually edited. Resolved exclusions remained excluded and no `next_day` call was made by this reviewer.
