# Sports cluster review — simulated 2026-06-25

Scope: only qids 258607, 799550, 985440, 846335, 742225, 747581, 897546, 131869. Reviewed exact `market.csv` criteria and prior `my_prediction`; rechecked the four changed criteria immediately before submission. Eight date-capped news searches were used (limit 20). No post-June 25 evidence or later Wimbledon draw/result was used. No date advance; no change to `market.csv` or `predictions/`.

## Decisions and distributions

| qid | Question | Decision | Evidence through June 25 |
|---|---|---|---|
| 258607 | ICC Women's T20 World Cup winner | **Changed: India 0.07 -> 0.09.** Australia 0.55, England 0.23, South Africa 0.10 and New Zealand 0.03 unchanged; new total 1.00. | June 25 AP/ICC: India beat Bangladesh by five wickets and now must beat four-win unbeaten Australia on June 28. Sky: India is second on six points with NRR 2.268; South Africa also has six after an 88-run win but faces Bangladesh next. India stays alive, but qualification risk caps the increase. New Zealand remained barely alive after its June 23 win. |
| 799550 | Women's T20 Player of the Tournament | **Changed.** New: Sree Charani 0.20 (0.13), Danni Wyatt-Hodge 0.15 (0.17), Shafali Verma 0.12 (previously unlisted), Tazmin Brits 0.10 (previously unlisted), Smriti Mandhana 0.07 (0.11); total 0.64. Remaining 0.36 includes Ellyse Perry, Marizanne Kapp and all other eligible players; omission is only the five-outcome cap, not elimination. | June 25 ICC/AP: Shafali's 53 off 34 earned player of the match (not the tournament award), while Mandhana made 8. ICC: Charani's 2/21 took her to a tournament-leading 12 wickets and an Indian single-edition record; contemporaneous reporting gives 12 wickets at 7.08, economy 5.31. Sky/Al Jazeera: Brits hit a tournament-high 114 not out off 69 in South Africa's 88-run win. These new performances materially reshuffle the leading resumes. |
| 985440 | First men's Wimbledon finalist | **Changed: Jannik Sinner 0.35 -> 0.37.** Zverev 0.16, Djokovic 0.14, Fritz 0.05 and Shelton 0.045 unchanged; new total 0.765. | June 25 Reuters: Sinner said he had completed long practice sessions and was very happy with his shape and mental state. He skipped grass warm-ups after his physically compromised Paris loss; positive training/fitness evidence is modest, not clearance to assume match sharpness. No draw after June 25 was considered. Resolves to the winner of the first completed semifinal, not necessarily the top seed. |
| 846335 | Wimbledon women's champion | **Unchanged:** Sabalenka 0.23, Rybakina 0.19, Swiatek 0.15, Andreeva 0.11, Gauff 0.08. | June 24 Reuters contender review was already available to the prior forecast: Rybakina had poor grass results and withdrew from Bad Homburg with a hip injury; Sabalenka was in a slump; Andreeva arrived as French Open champion; Gauff lost early in Berlin. No comparably material new June 25 form or eligibility evidence found. |
| 742225 | Wimbledon men's champion | **Changed: Sinner 0.62 -> 0.64.** Djokovic 0.14, Zverev 0.10, Fritz 0.05 and Shelton 0.03 unchanged; new total 0.96. | Same new June 25 fitness/training report as qid 985440. Sinner remains defending champion, world No. 1 and five-time Masters winner in 2026 with Alcaraz absent, but no grass tune-up plus the Paris physical episode argues against a larger increase. Fritz's Stuttgart/Halle finals, Shelton's Stuttgart title and Zverev's Halle semifinal were already known and did not independently move the forecast. |
| 747581 | British Grand Prix, July 5 main race | **Unchanged:** Antonelli 0.42, Hamilton 0.23, Russell 0.18, Leclerc 0.05, Norris 0.04. | June 25 F1/AFP reports reaffirm Hamilton's Barcelona win and recent P2s, Antonelli's five-win streak, Mercedes updates and Ferrari's engine step. These are pre-Austria assessments, not a new race/session result; the latest established form was already in the June 24 forecast. Sprint results remain irrelevant under the criteria. |
| 897546 | German MotoGP, July 12 main race | **Unchanged:** Marc Marquez 0.58, Bezzecchi 0.13, Acosta 0.07, Bagnaia 0.06, Jorge Martin 0.06. | June 24 official MotoGP preview confirms Marquez's Brno win and Ducati's four straight wins; Bagnaia has four straight Sunday P3s. Aprilia's recent misfortune included Bezzecchi's Brno Sunday ban and Martin penalties; Assen still precedes Germany. June 25 Bagnaia/Aprilia news is for 2027 and does not change this 2026 race. |
| 131869 | India's first fifty in July Zimbabwe T20Is | **Unchanged:** Sooryavanshi 0.29, Abhishek Sharma 0.27, Ishan Kishan 0.16, Shreyas Iyer 0.09, Sanju Samson 0.06. | A squad check found the June 6 BCCI squad for the immediately preceding Ireland/England T20Is containing all five named forecast candidates, but no new Zimbabwe-specific selection or match information warranting movement. India still has Ireland fixtures on June 26/28 and then England before Zimbabwe; this distant conditional batting-order/fifty question should be revisited after actual selection and matches. |

## Submissions

All four succeeded once each; no tool errors:

- `258607`: `{"Australia":0.55,"England":0.23,"South Africa":0.10,"India":0.09,"New Zealand":0.03}` (sum 1.00).
- `799550`: `{"Sree Charani":0.20,"Danni Wyatt-Hodge":0.15,"Shafali Verma":0.12,"Tazmin Brits":0.10,"Smriti Mandhana":0.07}` (sum 0.64).
- `985440`: `{"Jannik Sinner":0.37,"Alexander Zverev":0.16,"Novak Djokovic":0.14,"Taylor Fritz":0.05,"Ben Shelton":0.045}` (sum 0.765).
- `742225`: `{"Jannik Sinner":0.64,"Novak Djokovic":0.14,"Alexander Zverev":0.10,"Taylor Fritz":0.05,"Ben Shelton":0.03}` (sum 0.96).

## Main dated sources

- ICC, June 25, India/Bangladesh and South Africa/Netherlands live report: https://www.icc-cricket.com/tournaments/womens-t20-worldcup-2026/news/live-india-bangladesh-and-south-africa-look-to-stay-in-semi-final-hunt
- AP, June 25, India sets up must-win Australia match: https://apnews.com/article/women-t20-world-cup-india-southafrica-454c1239cc5d6bb9545828110d69c65e
- Sky Sports, June 25, scores, NRR and qualification scenarios: https://www.skysports.com/cricket/news/12040/13557727/womens-t20-world-cup-india-and-south-africa-win-to-maintain-push-for-semi-final-spots-from-group-2
- Reuters/Straits Times, June 25, Sinner fitness and training: https://www.straitstimes.com/sport/tennis/sinners-body-and-mind-in-focus-for-wimbledon-title-defence
- Reuters/Straits Times, June 25, men's warm-up/form review: https://www.straitstimes.com/sport/tennis/who-are-the-mens-contenders-to-look-out-for-at-wimbledon
- Reuters/Straits Times, June 24, women's form/injury review: https://www.straitstimes.com/sport/tennis/who-are-the-womens-contenders-to-look-out-for-at-wimbledon
- F1, June 25, Hamilton/Ferrari and Antonelli/Mercedes assessments: https://www.formula1.com/en/latest/article/russell-concedes-hamilton-and-ferrari-are-big-threat-to-championship-bid.29vuXUs9E89goVn7oBGx62
- MotoGP, June 24, established pre-Assen form: https://www.motogp.com/en/news/2026/06/24/hot-headlines-history-up-for-the-making-as-motogp-heads-for-assen/1074757

Next watch dates: India-Australia and South Africa-Bangladesh on June 28; Wimbledon begins June 29 (await only draw information actually published by then); Austria F1 June 28 and Assen MotoGP June 28; India's Ireland T20Is June 26/28 for form, while retaining the July Zimbabwe-specific criterion.
