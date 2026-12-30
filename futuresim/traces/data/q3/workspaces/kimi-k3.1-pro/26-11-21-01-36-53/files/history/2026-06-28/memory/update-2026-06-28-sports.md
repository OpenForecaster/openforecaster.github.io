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
- Perry had already made 71 off 48 with two wickets against Pakistan. Before India, she was averaging 42.33 at a 138.04 strike rate with four wickets at 5.75 in this edition. She therefore becomes a much closer challenger to Wyatt-Hodge, who remains favorite after setting the single-edition scoring record for unbeaten Eng
[...truncated]