# Sports forecast review — 2026-06-28

## Scope, cutoff and audit

Reviewed only **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 747581, 985440, 742225, 846335, 258607, 799550, 131869, 556116, 897546, 259947**. Read the latest `market.csv`, June 27 sports note, and `predictions/2026-06-27.json`; checked each assigned question's full title, background and resolution criteria. Evidence used is publication-dated no later than **2026-06-28**. A search result dated June 29 was excluded rather than allowed through an apparent index-date mismatch.

**Submitted and accepted today (15): 199448, 457239, 935518, 439898, 201629, 241292, 581542, 562262, 131869, 258607, 799550, 747581, 556116, 897546, 259947.** The API returned each distribution verbatim. No unchanged forecast was resubmitted. Every submission has at most five real named outcomes and a total at most 1; where the sum is below 1, the remainder is deliberately unassigned to other live candidates rather than a synthetic answer. The champion and binary series questions sum to 1 only because their complete live outcome sets are known.

**Failures: none.** No `next_day` call and no edits to prediction files or `market.csv`.

## Accepted revisions and rationale

### Football venue, title and awards

#### 199448 — Boston quarterfinal winner, sum 0.895

```json
{"France":0.427,"Germany":0.18,"Netherlands":0.193,"Morocco":0.06,"Canada":0.035}
```

- Fixed knockout mapping makes Boston match 97 = winner match 89 v winner match 90. Match 89 is Germany/Paraguay v France/Sweden; match 90 is South Africa/Canada v Netherlands/Morocco.
- France and Netherlands receive the fresh Opta model's directly applicable **42.7% and 19.3% semifinal probabilities**, respectively. Germany falls from 0.25 to 0.18 on its harder route and lower 4.4% title rating; no exact German semifinal percentage was reported, so 0.18 is my allocation, not a fabricated Opta statistic.
- Canada enters explicitly as the host-side possibility on the South Africa/Canada branch. Morocco remains real despite its first knockout game being against favored Netherlands. France was not normalized above the model merely because it is the strongest listed team.

#### 457239 — Kansas City quarterfinal winner, sum 0.885

```json
{"Argentina":0.496,"Colombia":0.179,"Switzerland":0.105,"Australia":0.06,"Ghana":0.045}
```

- Kansas City match 100 = winner match 95 v winner match 96. Match 95 is Argentina/Cape Verde v Australia/Egypt; match 96 is Switzerland/Algeria v Colombia/Ghana.
- Portugal's 0.12 is removed: Portugal finished Group K second and its match-83 path goes to Los Angeles/Dallas, not Kansas City. This is a definite branch elimination, not a weak form downgrade.
- Argentina 49.6% and Colombia 17.9% use the fresh model's applicable semifinal probabilities. Switzerland, Australia and Ghana occupy the remaining live branches; Algeria, Egypt and Cape Verde are retained in unlisted mass.

#### 935518 — first semifinal winner, sum 0.720

```json
{"France":0.28,"Spain":0.21,"Germany":0.06,"Netherlands":0.1,"Portugal":0.07}
```

- The first/Dallas semifinal joins Boston match 97 and Los Angeles match 98. Los Angeles match 98 joins winner match 93 (Portugal/Croatia v Spain/Austria) and winner match 94 (USA/Bosnia-Herzegovina v Belgium/Senegal).
- France 0.28 and Netherlands 0.10 are close
 to their reported final-reaching rates of 28.4% and 10.1%. Spain remains a leading contender despite a likely difficult Portugal route. Portugal **remains live here at 0.07** precisely because its confirmed runner-up route feeds this semifinal; it was not incorrectly zeroed everywhere.
- Germany is reduced alongside the Boston/title reassessment. This is a final-reaching forecast, not a copy of the title or semifinal-qualification distributions.

#### 439898 — Atlanta semifinal winner, sum 0.725

```json
{"Argentina":0.3,"England":0.18,"Brazil":0.125,"Colombia":0.08,"Norway":0.04}
```

- Atlanta joins Miami match 99 and Kansas City match 100. Miami match 99 joins winner match 91 (Brazil/Japan v Ivory Coast/Norway) and winner match 92 (Mexico/Ecuador v England/DR Congo).
- Portugal's prior 0.06 is removed because it cannot reach this semifinal. Argentina rises to its fresh 30.0% final-reaching rate and Colombia to its reported 8.0%. England and Brazil were not mechanically changed without fresh stage values. Norway replaces Portugal as the best additional named candidate from the other quarterfinal branch.

#### 241292 — World Cup champion, sum 0.647

```json
{"France":0.187,"Argentina":0.163,"Spain":0.135,"England":0.097,"Brazil":0.065}
```

- This follows the newly published 25,000-simulation post-group Opta title table: France 18.7%, Argentina 16.3%, Spain 13.5%, England 9.7%, Brazil 6.5%.
- Brazil replaces Portugal in the named top five. Portugal has fallen from 6.71% before Colombia to 4.7%; Netherlands 5.1%, Germany 4.4%, Colombia 3.2% and Norway 3.0% remain in the deliberately large field mass.

#### 201629 — Golden Boot, sum 0.925

```json
{"Lionel Messi":0.45,"Kylian Mbappe":0.18,"Ousmane Dembele":0.13,"Erling Haaland":0.08,"Vinicius Junior":0.085}
```

- Completed group-stage table: **Messi 6; Mbappe, Dembele, Vinicius Junior and Haaland 4 each**. Kane and several others have 3; Ronaldo has 2; Lamine Yamal has 1.
- Messi scored an 80th-minute free kick after entering against Jordan around the hour, moving two goals clear. He rises materially, but France's longer/stronger title profile and the possibility of elimination-affecting matches prevent certainty. Mbappe and Dembele also share France's scoring opportunities.

#### 581542 — Golden Ball, sum 0.805

```json
{"Lionel Messi":0.36,"Kylian Mbappe":0.17,"Lamine Yamal":0.075,"Ousmane Dembele":0.135,"Vinicius Junior":0.065}
```

- This is the overall tournament-performance award, not a duplicate Golden Boot forecast. Messi gains for scoring in every Argentina group appearance and Argentina's favorable path.
- Detailed France–Norway/FotMob and FIFA accounts confirm **Mbappe assisted two Dembele goals** and Tchouameni assisted the third. Mbappe therefore had four goals and two assists at that stage; Dembele's hat-trick lifts his all-round tournament candidacy. One older live table listing Mbappe with zero assists conflicts with the detailed scoring accounts and was not used.
- Yamal falls after a one-goal group stage and Spain's decline from pre-tournament favorite to third in the fresh model. No assist total was invented for players whose complete current totals could not be verified.

### India men's T20 questions

#### 562262 — England–India July series winner, sum 1.000

```json
{"India":0.47,"England":0.53}
```

- Ireland won the second T20I **154/8 to 153/9, by one run**, sweeping the series 2–0. It was Ireland's first bilateral series win over India and ended India's run of 16 unbeaten T20I series.
- India XI: Abhishek Sharma, Sanju Samson, Ishan Kishan, Shreyas Iyer, Tilak Varma, Shivam Dube, Suryansh Shedge, Axar Patel, Harshit Rana, Arshdeep Singh, Prince Yadav. Prasidh Krishna and Washington Sundar were dropped; Shedge and Prince debuted, while Vaibhav Sooryavanshi stayed on the bench.
- Abhishek and Samson made first-ball ducks and India fell to 39/4. Tilak resisted with 55 off 46. Ireland's Jai Moondra took 3/32 and Matthew Hollard 3/26; Harry Tector made 53 and Ben Calitz 37.
- The downgrade is tempered by the narrow margin and experimental bowling positives: Prince took 3/22 on debut, Harshit Rana 1/17, Arshdeep 2/35 and Dube 2/25. England now has a modest home-series edge, not an overwhelming one.

#### 131869 — India's first fifty against Zimbabwe, sum 0.930

```json
{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}
```

- This remains a **separate July Zimbabwe-series** question; Ireland results did not resolve it. No Zimbabwe-series squad announcement was found.
- Tilak rises sharply following his 55 and strong career T20I average reported after the match. Samson drops after another failure, his eighth T20I duck; Shreyas and Kishan also failed to control the collapse.
- Abhishek retains a narrow lead over Tilak because his 20-ball first-Ireland fifty demonstrates the opening/rapid-scoring route to being first, even though his duck and six T20I ducks in 2026 justify a reduction. Unlisted mass preserves other-selection uncertainty, including players not selected in this Ireland XI.

### Women's T20 World Cup

#### 258607 — champion, sum 1.000

```json
{"Australia":0.44,"England":0.39,"South Africa":0.11,"West Indies":0.06}
```

- Australia beat India by six wickets after South Africa had beaten Bangladesh by four wickets. India is eliminated and its explicit 0.07 is removed. The four actual semifinalists are Australia, England, South Africa and West Indies, so these four exhaustive live outcomes sum to 1.
- Australia finished 5–0, top of its group, and plays West Indies on June 30. Unbeaten host England plays South Africa on July 2; both semifinals are listed at The Oval.
- Australia remains favorite, with unbeaten England close behind. South Africa's qualification is real but its 118-run chase was unconvincing; West Indies keeps a smaller but nonzero chance.

#### 799550 — Player of the Tournament, sum 0.865

```json
{"Danni Wyatt-Hodge":0.35,"Ellyse Perry":0.23,"Shree Charani":0.11,"Shafali Verma":0.1,"Ashleigh Gardner":0.075}
```

- Detailed Australia–India scoring: Perry **56 off 38**, Gardner **53 not out**, a 100-run stand, and Perry player of the match. Harmanpreet Kaur made 56 off 27 and Shafali Verma 34; Shree Charani had 2/32 in the detailed brief score.
- Perry had already made 71 off 48 with two wickets against Pakistan. Before India, she was averaging 42.33 at a 138.04 strike rate with four wickets at 5.75 in this edition. She therefore becomes a much closer challenger to Wyatt-Hodge, who remains favorite after setting the single-edition scoring record for unbeaten England.
- Gardner now has both a 58 against Netherlands and 53* against India, plus her all-round role. She replaces Tazmin Brits in the named top five; Brits and other England/Australia/West Indies candidates remain in field mass.
- Shafali and Charani are downgraded because India has no knockout matches left, **not zeroed**: Shafali had 145 runs before adding 34 and reached the 100-runs/five-wickets single-edition milestone; Charani entered with a tournament-leading 12 wickets and the detailed final-group report credits two more.
- South Africa's chase was 118/6 in 19.2 overs after Bangladesh 117/5. Annerie Dercksen made 45 and Wolvaardt fell first ball, reinforcing the decision not to inflate South Africa's individual candidates merely because the team advanced.
- Accessible reports disagree whether India was **170/4** (detailed Mumbai Indians score report) or 170/6 (ICC-syndicated recap). All agree Australia reached 172/4 in 19 overs and won by six wickets in a record women's T20 World Cup chase. No disputed wicket total was used as an award statistic.

### Formula One

#### 747581 — British GP winner, sum 0.945

```json
{"Andrea Kimi Antonelli":0.42,"Lewis Hamilton":0.1,"George Russell":0.27,"Lando Norris":0.035,"Max Verstappen":0.12}
```

- This revision uses the **actual Austrian race**, not Friday practice. Russell converted pole to victory by about 1.6 seconds; Verstappen finished second, roughly 0.3 ahead of Antonelli, and the top three finished within about two seconds.
- Verstappen gains because the upgraded Red Bull delivered a season-best second. Russell becomes the principal challenger to Antonelli after winning; Antonelli still takes substantial probability as the season's five-time winner and Austrian podium finisher.
- Hamilton drops after fading to fifth amid strategy/pit-stop and temperature issues. Leclerc fell from front-row qualifying to eighth with severe tyre problems. McLaren's Piastri finished fourth and Norris seventh; Piastri remains important in unlisted mass.

#### 556116 — second in standings immediately after Belgium, sum 0.975

```json
{"Lewis Hamilton":0.22,"George Russell":0.62,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}
```

- Russell is now confirmed **second**, Hamilton third, and Antonelli's lead over Russell is 40 points. This materially strengthens Russell for Belgium but does not resolve a future standings question.
- Russell is favored to remain second, while Hamilton retains 0.22 and Antonelli retains the possibility of falling exactly one place if a challenger passes him in the title table. Verstappen and other drivers remain in unlisted mass.
- A complete official points table was not located in eligible coverage. The note therefore asserts only the independently reported ranking and 40-point Antonelli–Russell gap, not an unverified inferred Hamilton gap or exact total.

### MotoGP

#### 897546 — German GP main-race winner, sum 0.815

```json
{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.075,"Fabio Di Giannantonio":0.05}
```

- Marc remains favorite for Sachsenring because the official report explicitly identifies it as his territory, but his Assen sprint sixth/main-race seventh and Aprilia's speed reduce the prior 0.53.
- Jorge Martin was Assen pole-sitter and finished third, taking the championship lead. Ai Ogura won and had narrowly missed victory at Brno, so his rise is not based on one isolated finish. Fabio Di Giannantonio finished fourth and is third in points.
- Bezzecchi has now had three scoreless Sundays and was sent for cervical-pain investigations; he nevertheless remains a named candidate pending actual medical clearance/absence. Raul Fernandez, Bagnaia and others remain in field mass.

#### 259947 — British GP main-race winner, sum 0.790

```json
{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.15,"Ai Ogura":0.11,"Raul Fernandez":0.07}
```

- This longer-horizon question explicitly includes both Trackhouse threats: Ogura after his maiden main-race win and Raul Fernandez after winning the sprint and finishing second in the main race.
- Martin leads the championship with 193 points, seven ahead of Bezzecchi (186). Di Giannantonio has 177, Ogura 168, Marc Marquez 153, and Raul is 55 behind. Marc is reduced but remains a major race-win candidate; Bezzecchi retains meaningful probability because no final injury diagnosis was available.
- Bagnaia's retirement was a technical/brake issue, not an injury. Acosta lost feeling in his right hand due to carpal tunnel syndrome and has Tuesday surgery planned. Both leave the named top five rather than receiving unsupported zero probabilities; Fabio Di Giannantonio and other riders also remain in field mass.

## Verified result and bracket ledger

### World Cup group conclusions

- **Argentina 3–1 Jordan:** Lo Celso direct free kick (19), Lautaro Martinez penalty, Mousa Al-Taamari for Jordan, Messi free kick (80) after entering around minute 59/60. Argentina made nine changes, won all three group games and plays Cape Verde.
- **Colombia 0–0 Portugal:** FIFA reported 36 attempts and no goals. Davinson Sanchez's stoppage-time header was disallowed for offside; Diogo Costa was player of the match. Colombia wins Group K with seven points, Portugal is second with five. Ronaldo played 90 minutes and remains on two tournament goals.
- **DR Congo 3–1 Uzbekistan:** DR Congo is Group K's third-place qualifier.
- **England 2–0 Panama:** Bellingham scored in the 62nd after Saka's corner and assisted Kane's header. Kane has three tournament goals and an England-record 11 World Cup goals. England plays DR Congo.
- **Croatia 2–1 Ghana:** Petar Sucic opened, Derrick Luckassen equalized, and Nikola Vlasic headed the late winner from Luka Modric's delivery. Croatia is runner-up; Ghana advances third and plays Colombia. Portugal plays Croatia.
- **Austria 3–3 Algeria:** Arnautovic, Sabitzer and stoppage-time Kalajdzic for Austria; Belghali and two Mahrez goals for Algeria. Austria is second and plays Spain; Algeria advances third and plays Switzerland. Iran was eliminated.
- Confirmed round-of-32 list: **73 South Africa–Canada; 74 Germany–Paraguay; 75 Netherlands–Morocco; 76 Brazil–Japan; 77 France–Sweden; 78 Ivory Coast–Norway; 79 Mexico–Ecuador; 80 England–DR Congo; 81 USA–Bosnia-Herzegovina; 82 Belgium–Senegal; 83 Portugal–Croatia; 84 Spain–Austria; 85 Switzerland–Algeria; 86 Argentina–Cape Verde; 87 Colombia–Ghana; 88 Australia–Egypt.** Stale provisional third-place maps were discarded.

### Fresh Opta model — exact reported values only

| Team | Champion | Final | Semifinal | Quarterfinal | Round-of-32 progression |
|---|---:|---:|---:|---:|---:|
| France | 18.7% | 28.4% | 42.7% | 58.3% | not asserted here |
| Argentina | 16.3% | 30.0% | 49.6% | 70.5% | 89.2% |
| Spain | 13.5% | not obtained | not obtained | 54.4% | 85.2% |
| England | 9.7% | not obtained | not obtained | not obtained | not obtained |
| Brazil | 6.5% | not obtained | not obtained | not obtained | not obtained |
| Netherlands | 5.1% | 10.1% | 19.3% | 43.4% | not obtained |
| Portugal | 4.7% | not obtained | not obtained | 30.8% | 67.4% |
| Germany | 4.4% | not obtained | not obtained | not obtained | not obtained |
| Colombia | 3.2% | 8.0% | 17.9% | 41.8% | 71.9% |
| Norway | 3.0% | not obtained | not obtained | not obtained | not obtained |
| Morocco | 1.6% | not obtained | not obtained | not obtained | not obtained |
| USA / Mexico / Canada | 2.5% / 1.8% / 0.5% | not obtained | not obtained | not obtained | not obtained |
| Cape Verde | near zero | 0.2% | not obtained | not obtained | 10.8% |

### Austrian GP classification

Full points classification retained from the Total Motorsport table: **1 George Russell, 2 Max Verstappen, 3 Kimi Antonelli, 4 Oscar Piastri, 5 Lewis Hamilton, 6 Isack Hadjar, 7 Lando Norris, 8 Charles Leclerc, 9 Arvid Lindblad, 10 Liam Lawson**. One other syndicated table reverses Lindblad/Lawson in ninth/tenth; no assigned candidate depends on that swap. Russell beat Verstappen by about 1.6 seconds, with Antonelli third. Reliable reporting confirms Russell retook second in the championship and trails Antonelli by 40 points; no exact total or Russell–Hamilton gap is inferred without an official standings table.

### Dutch MotoGP classification and medical checks

Main race top ten: **1 Ai Ogura, 2 Raul Fernandez, 3 Jorge Martin, 4 Fabio Di Giannantonio, 5 Alex Marquez, 6 Enea Bastianini, 7 Marc Marquez, 8 Fabio Quartararo, 9 Brad Binder, 10 Alex Rins**. Marc crossed sixth but was demoted one place for exceeding track limits on the final lap. Ogura earned his maiden MotoGP win and Japan's first premier-class victory since 2004; Trackhouse achieved a main-race 1–2 and Fernandez also won the sprint.

Bezzecchi crashed heavily at Turn 15 on lap two. Aprilia's statement said he was conscious, had normal movement in all four limbs and significant cervical pain, and was transferred to Groningen University Hospital for complete diagnostic scans. No all-clear, fracture finding or confirmed German GP absence is assumed. Bagnaia retired with a technical/brake problem. Acosta's issue was physical: three fingers lost feeling because of carpal tunnel syndrome, with surgery scheduled Tuesday and his own hope of returning at Sachsenring.

## Reviewed no-ops — exact retained distributions, not resubmitted

| qid | Exact retained distribution | Why today requires no revision |
|---|---|---|
| 592683 | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | No semifinalists, semifinal losers or third-place playoff participants exist yet. Portugal can still finish third despite its venue-path correction; no blind title/semifinal propagation. |
| 985440 | `{"Jannik Sinner":0.62,"Novak Djokovic":0.155,"Félix Auger-Aliassime":0.055,"Daniil Medvedev":0.045,"Alexander Zverev":0.015}` | No Wimbledon main-draw match has started and no confirmed draw-path withdrawal. Still the winner of the **first completed men's semifinal**, not generic finalist or champion odds. |
| 742225 | `{"Jannik Sinner":0.59,"Novak Djokovic":0.11,"Alexander Zverev":0.1,"Taylor Fritz":0.05,"Ben Shelton":0.035}` | Opening-day order and practice reports do not add a match result or material new draw elimination. |
| 846335 | `{"Aryna Sabalenka":0.21,"Elena Rybakina":0.19,"Mirra Andreeva":0.145,"Iga Swiatek":0.14,"Coco Gauff":0.09}` | Raducanu completed an hour of Sunday practice, easing immediate withdrawal fears though strapping/limited loading remained. She is still scheduled to play Antonia Ruzic Monday; no official withdrawal or new material contender event. |

Monday Centre Court order remains Sinner–Kecmanovic, Sabalenka–Kostovic and Wu–Djokovic. No semifinal order can be inferred from first-round scheduling.

## Sources — publication dates <= 2026-06-28

1. **FIFA, June 27/28**, Colombia 0–0 Portugal, disallowed Sanchez goal and match facts: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/colombia-portugal-match-report-highlights
2. **Opta Analyst, June 28**, Jordan 1–3 Argentina, exact Messi timing/tournament tally: https://theanalyst.com/articles/jordan-vs-argentina-stats-world-cup-2026
3. **AP, June 28**, Argentina 3–1 Jordan, scorers and group sweep: https://apnews.com/article/argentina-jordan-score-world-cup-messi-44612278b0a4f294a7df950a92ffbca4
4. **Opta Analyst**, Panama 0–2 England, Bellingham/Kane scoring and assist facts: https://theanalyst.com/articles/panama-vs-england-stats-world-cup-2026-live
5. **Al Jazeera/AFP, June 28**, Group J/L conclusions and knockout opponents: https://www.aljazeera.com/sports/2026/6/28/messi-argentina-fifa-world-cup-2026-england-dr-congo-portugal-iran
6. **Sporting News**, completed round-of-32 fixture list and updated bracket: https://www.sportingnews.com/ca/soccer/news/world-cup-round-32-bracket-updated-schedule-results-2026-fifa-knockout-round/279e79b45b091b98b01c0b41
7. **Sporting News, June 26**, exact match-number mapping for matches 89–100 and both semifinal branches: https://www.sportingnews.com/us/soccer/news/world-cup-2026-printable-bracket-chart/8e7db66eae8ea4a64fee002e
8. **El Tiempo, June 28**, 25,000-run Opta model, France/Argentina/Colombia and title table: https://www.eltiempo.com/deportes/futbol-internacional/la-supercomputadora-de-opta-ya-proyecta-los-octavos-de-final-del-mundial-2026-estas-son-las-probabilidades-de-la-seleccion-colombia-3567659
9. **VoetbalPrimeur, June 28**, Netherlands 5.1/10.1/19.3/43.4 and Morocco 1.6: https://www.voetbalprimeur.nl/nieuws/2106008/opta-maakt-wk-kansen-oranje-bekend.html
10. **Enterprise Relevance, June 28**, Portugal 67.4/30.8/4.7, Spain 85.2/54.4, Argentina progression rates: https://enterpriserelevance.com/supercomputador-aponta-portugal-como-um-dos-favoritos-da-copa
11. **Sports Illustrated, June 28**, independent post-group betting market and bracket-route assessment: https://www.si.com/betting/world-cup-odds-heading-into-knockout-stage-france-favored-after-group-stage-01kw5ybckgtm
12. **World Soccer Talk, June 28**, final group-stage Golden Boot table: https://worldsoccertalk.com/world-cup/world-cup-2026-golden-boot-table-lionel-messi-leads-top-scorers-standings-after-group-stage/
13. **FotMob, June 26**, France–Norway detailed assists and Mbappe/Dembele goal involvements: https://www.fotmob.com/en-GB/news/hkkt6w37yclh11z8omus8ivz3-norway-1-4-france-dominant-dembele-scores-second-earliest-world-cup-hat-trick
14. **FIFA, June 26**, Norway 1–4 France and Dembele hat-trick: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/norway-france-match-highlights-report
15. **NewsBytes, June 28**, Ireland 154/8, India 153/9, full match summary and player career context: https://www.newsbytesapp.com/news/sports/ire-vs-ind-2nd-t20i-match-summary-and-stats/story
16. **InsideSport, June 28**, confirmed second-T20 XIs and bowling scoring details (live text used only where corroborated by completed match report): https://www.insidesport.in/cricket/live-blog/ind-vs-ire-live-score-2nd-t20i-india-vs-ireland-live-vaibhav-sooryavanshi-shreyas-iyer-belfast-june-28/
17. **Mumbai Indians, June 28**, detailed Australia–India score and Perry/Gardner/Shafali/Charani performances: https://www.mumbaiindians.com/news/indvaus-t20-world-cup-report-australia-end-indias-t20-world-cup-dream
18. **ICC via SuperSport, June 28**, group-stage conclusion, Australia 5–0, India eliminated and South Africa through: https://supersport.com/cricket/news/06822f4b-23e5-4103-9d1b-7f2cf1fea3cf/australia-power-past-india-confirm-semi-final-spot
19. **BBC, June 28**, South Africa 118/6 beating Bangladesh 117/5, Dercksen/Wolvaardt details: https://www.bbc.co.uk/sport/cricket/articles/cq81d89zdk8o
20. **BskySports, June 28**, semifinal pairings/dates at The Oval: https://bskysports.org/t20-world-cup-semi-finals-at-the-oval-australia-face-wi-sa-come-up-against-england/
21. **Khel Now, June 26**, pre-finale run/wicket tables: https://khelnow.com/cricket/points-table-most-runs-wickets-match-23-womens-t20-world-cup-202606
22. **cricket.com.au, June 24**, Perry's Pakistan 71/two wickets and pre-India tournament rates: https://www.cricket.com.au/news/4525774/ellyse-perry-australia-pakistan-womens-t20-world-cup-headingley-leeds-voll
23. **cricket.com.au, June 20**, Gardner's 58 against Netherlands and recovery: https://www.cricket.com.au/news/4522966/ashleigh-gardner-australia-netherlands-t20-world-cup-ankle-injury-recovery-form-batting-bowling-pakistan
24. **Sportstar/Reuters, June 28**, Austrian race, classification leaders, Russell second and 40-point gap: https://sportstar.thehindu.com/motorsport/f1/austrian-grand-prix-2026-george-russell-wins-redbull-ring-verstappen-hamilton-podium-results/article71158366.ece
25. **PlanetF1, June 28**, detailed Austrian race and Ferrari/Verstappen/Antonelli strategy narrative: https://www.planetf1.com/news/2026-austrian-grand-prix-report
26. **Total Motorsport, June 28**, Austrian top-ten race classification: https://www.totalmotorsport.com/who-won-austrian-gp-2026/
27. **MotoGP official, June 28**, Ogura win, Trackhouse 1–2, main-race details and Sachsenring context: https://www.motogp.com/pt/news/2026/06/28/golden-ai-ogura-clinches-maiden-motogp-victory-as-bezzecchi-crashes/1074988
28. **Europa Press/Ultima Hora, June 28**, exact post-Assen rider points: https://www.ultimahora.es/deportes/motor/2026/06/28/2659659/jorge-martin-asalta-el-liderato-del-mundial-en-el-triunfo-de-ogura-assen.html
29. **Aprilia statement via Il Corriere di Bologna, June 28**, Bezzecchi consciousness, limb movement, cervical pain and hospital scans: https://ilcorrieredibologna.it/motogp-assen-brutta-caduta-per-bezzecchi-portato-in-ospedale/
30. **Crash.net, June 28**, Acosta carpal tunnel diagnosis and Tuesday surgery: https://www.crash.net/motogp/news/1099844/1/pedro-acosta-undergo-surgery-after-assen-motogp-retirement
31. **ESPN, June 28**, Raducanu's completed Sunday practice and continued Wimbledon intention: https://www.espn.com/tennis/story/_/id/49206347/emma-raducanu-eases-wimbledon-injury-fears-completing-practice-session

## Upcoming decisive evidence

1. **World Cup knockouts:** do not guess South Africa–Canada or any other round-of-32 result from schedules/live pages. Track actual match-89–100 winners and the consequent field contraction. Reassess third place only once semifinal losers exist. Maintain official scorer/assist cards after each game for both awards.
2. **Women's semifinals:** Australia–West Indies June 30 and England–South Africa July 2. Obtain official award-relevant knockout performances and final qualification before further champion/Player-of-the-Tournament changes.
3. **England–India men:** first England match is Wednesday July 1 in current reporting. Use actual XI, home conditions and result rather than extrapolating another full downgrade from Ireland. Separately await the official Zimbabwe-series squad.
4. **British GP July 5:** prioritize actual Silverstone practice/qualifying and reliability; Austria is evidence of form, not the British result. Continue tracking exact FIA/F1 points after each GP before Belgium for q556116.
5. **MotoGP:** Bezzecchi's hospital results and participation status are now the highest-value medical updates. Check Acosta's surgery/recovery and Aprilia/Ducati performance at Sachsenring rather than extrapolating Assen unchanged to Silverstone. Sprints never resolve the main-race questions.
6. **Wimbledon begins June 29:** use completed main-draw results and official lucky-loser/withdrawal substitutions only. q985440 requires the first semifinal's actual scheduling and completion; do not reuse men's champion probabilities.
