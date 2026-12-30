# Tennis/cricket review — simulated 2026-06-28

Scope: exactly **258607, 799550, 985440, 846335, 742225, 562262, 131869**. Read current `market.csv`, including each resolution criterion and current prediction, before acting. Used **16/16 news searches**, all date-capped through June 28. No evidence later than June 28 was used, no day was advanced, and neither `market.csv` nor `predictions/` was modified.

## Submission outcome

- **Exact accepted qids: 258607, 799550, 562262, 131869**, one successful `submit_forecasts` call each.
- **Unchanged/no call: 985440, 846335, 742225.**
- No tool errors. Every new distribution has at most five concrete outcomes and sum <=1.0.

## Women's T20 World Cup: completed group stage, remaining teams and performers

- South Africa beat Bangladesh by **four wickets** at Lord's: Bangladesh 117-5, South Africa 118-6 in 19.2 overs. Dercksen made 45; Mlaba took 2-22. BBC described a nervous, unconvincing chase but confirmed that South Africa would qualify if Australia subsequently beat India. https://www.bbc.co.uk/sport/cricket/articles/cq81d89zdk8o
- Australia then beat India by **six wickets**, reaching 172-4 in 19 overs after Perry (56) and Gardner (53 not out) added 100. Harmanpreet made 56 off 27, Mandhana 38 and Shafali 34; Sree/Shree Charani took 2-32. Australia finished **5-0, 10 points, first in Group A**; India were eliminated and South Africa qualified second. Mumbai Indians' report and the ICC/SuperSport report confirm the elimination and semifinal qualification. https://www.mumbaiindians.com/news/indvaus-t20-world-cup-report-australia-end-indias-t20-world-cup-dream ; https://supersport.com/cricket/news/06822f4b-23e5-4103-9d1b-7f2cf1fea3cf/australia-power-past-india-confirm-semi-final-spot
- Source-detail caveat: Mumbai Indians lists India 170-4 and ICC/SuperSport 170-6. Both agree on the 170-run total, Australia's 172-4, the six-wicket result, and the individual performances relevant here; no probability depends on reconciling the innings-wicket discrepancy.
- The four remaining teams are therefore **Australia, South Africa, England and West Indies**. Yesterday's completed Group B results still stand: England first and West Indies second, New Zealand eliminated. The published bracket matrix is Group A winner v Group B runner-up and Group B winner v Group A runner-up, at The Oval on June 30 and July 2 respectively. Thus the reported paths are **Australia v West Indies** on June 30 and **England v South Africa** on July 2. BBC fixture matrix: https://www.bbc.com/sport/cricket/articles/c7942709g43o ; qualification rules: https://www.sportingnews.com/in/cricket/news/womens-t20-world-cup-2026-semi-final-qualification-scenarios-rules-chances-and-points/360bf495989cc252c84f3d02

Updated candidate performance accounting, using the dated match-23 table plus the subsequently verified match reports rather than claiming that a fresh full HTML stats table was returned:

- Danni Wyatt-Hodge remains the clear tournament batting leader on **282**, after her June 27 89 not out took her from the verified 193 to 282 and broke the single-edition record. England still has knockout matches available.
- Mandhana's **167 + today's 38 = 205**; Shafali's **145 + today's 34 = 179**. These are updated candidate totals derived from the dated table and today's stated scores, not independently published new leaderboard figures.
- Charani's **12 + today's two wickets = 14**, extending her already-established wickets lead, but India has no remaining matches. Her continued leading statistical case is why she was not assigned zero or sharply reduced.
- Perry's match-winning 56 and Player of the Match performance, with Australia still alive, strengthens an Australian all-round candidate. Brits' existing century-led case remains intact; no unverified Bangladesh innings score was attributed to her in this review.
- Baseline table: https://khelnow.com/cricket/points-table-most-runs-wickets-match-23-womens-t20-world-cup-202606 ; today's performance sources above.

### 258607 — Women's T20 winner: CHANGED, ACCEPTED

Old: `{"Australia":0.55,"England":0.25,"South Africa":0.10,"India":0.09,"West Indies":0.01}` (sum 1.00).

New: `{"Australia":0.61,"England":0.27,"South Africa":0.11,"West Indies":0.01}` (sum 1.00).

Rationale: India's explicit 0.09 is removed after confirmed elimination. Australia's undefeated group campaign, highest-successful-chase win over India and semifinal against West Indies support most of the reallocation; unbeaten England gains a modest amount, South Africa remains behind the two group winners after its nervous chase, and West Indies remains a long shot.

Accepted exactly: `258607`: `{"Australia":0.61,"England":0.27,"South Africa":0.11,"West Indies":0.01}`.

### 799550 — Women's T20 Player of the Tournament: CHANGED, ACCEPTED

Old: `{"Danni Wyatt-Hodge":0.25,"Sree Charani":0.20,"Shafali Verma":0.12,"Tazmin Brits":0.10,"Smriti Mandhana":0.07}` (sum 0.74).

New: `{"Danni Wyatt-Hodge":0.30,"Sree Charani":0.20,"Ellyse Perry":0.10,"Shafali Verma":0.09,"Tazmin Brits":0.10}` (sum 0.79).

Rationale: Wyatt-Hodge's record 282 and England's remaining knockout opportunities strengthen the leading case. Charani's 14 wickets balance India's elimination, so her share is deliberately retained rather than zeroed. Shafali is reduced but retains a concrete share for a substantial all-round tournament. Perry enters the five named outcomes after her decisive 56 with Australia advancing; Mandhana and other candidates remain represented in residual probability, not declared impossible. This is a tournament-wide award forecast, not resolution based on Perry's individual match award.

Accepted exactly: `799550`: `{"Danni Wyatt-Hodge":0.3,"Sree Charani":0.2,"Ellyse Perry":0.1,"Shafali Verma":0.09,"Tazmin Brits":0.1}`.

## Men's bilateral series evidence — kept separate from the World Cup

The women's World Cup result has **no bearing** on qids 562262 or 131869. Those concern, respectively, the **July men's England–India series** and the **July men's Zimbabwe series**. Today's relevant evidence is India's completed second men's T20I against Ireland, not a World Cup match and not a result in either resolution window.

- India's XI retained Abhishek, Samson, Ishan and Shreyas; Suryansh Shedge and Prince Yadav debuted for Washington Sundar and Prasidh Krishna. Sooryavanshi was omitted again. https://ianslive.in/2nd-t20i-shedge-prince-handed-debut-caps-as-india-elect-to-bowl-against-unchanged-ireland--20260628174521
- Ireland defended 154-8, winning by **one run** after India reached 153-9. Ireland thus swept the series 2-0 and ended India's run of 16 unbeaten T20I series. Samson and Abhishek both made first-ball ducks; Tilak Varma made 55 off 46. https://www.newsbytesapp.com/news/sports/ire-vs-ind-2nd-t20i-match-summary-and-stats/story ; golden-duck corroboration: https://timesofindia.indiatimes.com/sports/cricket/india-vs-ireland/golden-duck-horror-sanju-samson-abhishek-sharma-register-unwanted-t20i-record-vs-ireland/articleshow/132053957.cms
- Times Now confirms that Abhishek and Samson opened in **both** Ireland games, Sooryavanshi spent the entire series on the bench, and the established World Cup opening pair are expected to receive a long rope. This is selection evidence, not proof that he will miss every England or Zimbabwe match. https://www.timesnownews.com/sports/cricket/sanjay-manjrekar-slams-management-for-keeping-vaibhav-sooryavanshi-on-bench-vs-ireland-article-154786947
- The known England-series absences and squad composition from June 27 remain unchanged. No new England squad withdrawal was found today.

### 562262 — England–India July series winner: CHANGED, ACCEPTED

Old: `{"India":0.51,"England":0.46}` (sum 0.97).

New: `{"India":0.45,"England":0.52}` (sum 0.97).

Rationale: after the first loss already moved India from 0.54 to 0.51, today's second defeat and first bilateral-series loss to Ireland justify a further measured adjustment and flip England to narrow favorite. India twice failed to chase moderate totals in away seam conditions, with repeated senior-top-order failures and previously known absences. The second match was only one run and Tilak resisted, so this is not a collapse to a very low India share. The July series has not begun and is not treated as resolved.

Accepted exactly: `562262`: `{"India":0.45,"England":0.52}`.

### 131869 — India's first fifty in July Zimbabwe T20I series: CHANGED, ACCEPTED

Old: `{"Abhishek Sharma":0.37,"Ishan Kishan":0.16,"Vaibhav Sooryavanshi":0.19,"Shreyas Iyer":0.09,"Sanju Samson":0.06}` (sum 0.87).

New: `{"Abhishek Sharma":0.37,"Ishan Kishan":0.16,"Vaibhav Sooryavanshi":0.14,"Shreyas Iyer":0.09,"Sanju Samson":0.05}` (sum 0.81).

Rationale: a second consecutive benching and explicit backing for the incumbent opening pair further reduce Sooryavanshi's near-term opportunity; Samson receives a small reduction after today's golden duck. Abhishek retains his share because theduck is balanced against his dominant first-Ireland-match contribution and secured opening role. The larger residual now better covers Tilak Varma, whose 55 was India's only substantial innings today, and other possible Zimbabwe selections. Tilak's Ireland fifty is outside July's Zimbabwe series and **cannot resolve this question**.

Accepted exactly: `131869`: `{"Abhishek Sharma":0.37,"Ishan Kishan":0.16,"Vaibhav Sooryavanshi":0.14,"Shreyas Iyer":0.09,"Sanju Samson":0.05}`.

## Wimbledon: June 28 schedule/fitness/withdrawal checks only

The June 26 draw, seed paths and existing forecasts remain operative. No match results or semifinalists were assumed before Monday's start.

- Reuters' June 28 opening-day order confirms **Monday June 29** Centre Court: Sinner v Kecmanovic, Sabalenka v Kostovic, Wu v Djokovic. Court One includes Raducanu v Ruzic, Medvedev v Cilic and Andreeva v Linette; Court Two includes Auger-Aliassime v Shevchenko and Korpatsch v Gauff. These are first-round fixtures, not semifinals or results. https://740thefan.com/2026/06/28/tennis-sinner-begins-wimbledon-defence-sabalenka-seeks-first-major-title-of-2026/
- No searched June 28 source supplied the official order of the two July 10 men's semifinals. Existing schedule uncertainty for the first-completed semifinal therefore remains.
- Sinner again said tests were good and he felt well prepared, while acknowledging match conditions cannot be simulated. Djokovic said he was better prepared than at Roland Garros after his shoulder layoff, although he still lacks tour-level grass matches. These comments are mildly reassuring but do not materially change already-high probabilities. https://www.thenationalnews.com/sport/tennis/2026/06/28/wimbledon-talking-points-sinner-on-a-mission-spotlight-on-serena-and-battle-for-wta-top-spot/ ; https://www.tennis365.com/wimbledon/novak-djokovic-gives-wimbledon-fitness-update-as-he-makes-planning-to-peak-statement
- Sabalenka said her game felt good after Berlin; Swiatek discussed low grass-court expectations rather than an injury. Raducanu completed an hour's practice Sunday after Saturday's shortened leg/shin-affected session but still did not seriously test movement. She remained scheduled Monday. This modest potential path news does not materially reprice the whole women's title market. No leading-contender withdrawal was found in today's checks. https://www.espn.com/tennis/story/_/id/49206347/emma-raducanu-eases-wimbledon-injury-fears-completing-practice-session

### 985440 — first men's finalist: UNCHANGED, NO CALL

`{"Jannik Sinner":0.59,"Novak Djokovic":0.18,"Felix Auger-Aliassime":0.055,"Daniil Medvedev":0.025,"Alexander Zverev":0.04}` (sum 0.89).

No new official semifinal order, material draw change or withdrawal. Opening-round scheduling and fitness comments do not warrant moving the existing draw/schedule distribution.

### 846335 — women's champion: UNCHANGED, NO CALL

`{"Aryna Sabalenka":0.23,"Elena Rybakina":0.19,"Iga Swiatek":0.15,"Mirra Andreeva":0.11,"Coco Gauff":0.08}` (sum 0.76).

No new leading-contender withdrawal or competitive result. Raducanu's more positive practice only slightly reduces a previously identified path concern and is not material to the five named contenders.

### 742225 — men's champion: UNCHANGED, NO CALL

`{"Jannik Sinner":0.58,"Alexander Zverev":0.12,"Novak Djokovic":0.11,"Taylor Fritz":0.06,"Ben Shelton":0.04}` (sum 0.91).

Sinner's and Djokovic's reassuring self-reports largely preserve the prior balance rather than resolve match-durability concerns. No new result, withdrawal or draw change warranted another adjustment.
