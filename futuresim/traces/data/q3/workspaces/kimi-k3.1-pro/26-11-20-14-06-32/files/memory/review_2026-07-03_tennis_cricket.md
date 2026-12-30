# Tennis/cricket review — simulated 2026-07-03

Scope exactly **985440, 846335, 742225, 258607, 799550, 562262, 131869**. Read the daily protocol and July 3 brief, all seven exact titles/background/criteria/current predictions in `/agent/workspace/market.csv`, and `/agent/workspace/memory/review_2026-07-02_tennis_cricket.md` (plus July 1 context for schedule/selection precedent). All seven records were checked as `is_resolved=False`. Used **10/10 shared news searches**, every call explicitly capped `to_date=2026-07-03`; supplemental screening of the local dated JSONL corpus was free and no post-July-3 evidence was used. No scheduled match was treated as completed. No `next_day`, no unassigned-qid action, and no edits to `market.csv` or prediction exports.

## Accepted submissions and unchanged records

**CHANGED, ACCEPTED exactly once each: 985440, 742225, 258607, 799550.**  
**UNCHANGED, NO CALL: 846335, 562262, 131869.**  
No duplicate, same-value or unassigned submissions. Every submitted distribution has concrete allowable answers only, at most five outcomes, probabilities in [0,1], and listed mass <=1. No submission/search tool errors occurred.

### 985440 — first men's Wimbledon finalist: ACCEPTED

- Old: `{"Jannik Sinner":0.56,"Novak Djokovic":0.20,"Felix Auger-Aliassime":0.06,"Daniil Medvedev":0.025,"Alexander Zverev":0.045}`; sum **0.890**, residual **0.110**.
- New exact payload:
```json
{"Jannik Sinner":0.58,"Novak Djokovic":0.2,"Felix Auger-Aliassime":0.06,"Alexander Zverev":0.045}
```
- New listed sum **0.885**, residual **0.115**.
- Tool response: `Prediction recorded for question 985440: {'Jannik Sinner': 0.58, 'Novak Djokovic': 0.2, 'Felix Auger-Aliassime': 0.06, 'Alexander Zverev': 0.045}`
- Medvedev's explicit 0.025 is removed after his completed third-round loss. Sinner gains only 0.02 for the substantially easier route, rather than receiving a routine-win cosmetic increase. Djokovic, Auger-Aliassime and Zverev are not repriced merely for expected advancement. Exact criterion remains **winner of the first men's singles semifinal completed**, not eventual champion.

### 742225 — men's Wimbledon champion: ACCEPTED

- Old: `{"Jannik Sinner":0.55,"Novak Djokovic":0.13,"Alexander Zverev":0.12,"Taylor Fritz":0.09}`; sum **0.890**, residual **0.110**.
- New exact payload:
```json
{"Jannik Sinner":0.57,"Novak Djokovic":0.13,"Alexander Zverev":0.12,"Taylor Fritz":0.09}
```
- New listed sum **0.910**, residual **0.090**.
- Tool response: `Prediction recorded for question 742225: {'Jannik Sinner': 0.57, 'Novak Djokovic': 0.13, 'Alexander Zverev': 0.12, 'Taylor Fritz': 0.09}`
- The two-point Sinner increase is specifically for Medvedev's exit from his quarter plus his verified last-16 opponent being world No.151 qualifier Mochizuki. Other contenders retain their prior championship shares. Unplayed Zverev/Fritz fixtures are not advancement evidence.

### 258607 — ICC Women's T20 World Cup champion: ACCEPTED

- Old: `{"Australia":0.58,"England":0.42}`; sum **1.000**.
- New exact payload:
```json
{"Australia":0.6,"England":0.4}
```
- Tool response: `Prediction recorded for question 258607: {'Australia': 0.6, 'England': 0.4}`
- Both teams remain unbeaten finalists; the July 5 final has not been played. Australia receives only a measured two-point recovery after Perry actually completed running drills and a lengthy net on July 3. She did not join fielding practice and a readiness decision remains scheduled after Saturday training, so this is not a return to certainty or a claim of confirmed selection.

### 799550 — ICC Player of the Tournament: ACCEPTED

- Old: `{"Danni Wyatt-Hodge":0.30,"Sree Charani":0.20,"Nat Sciver-Brunt":0.08,"Ellyse Perry":0.07,"Tazmin Brits":0.10}`; sum **0.750**, residual **0.250**.
- New exact payload:
```json
{"Danni Wyatt-Hodge":0.3,"Sree Charani":0.2,"Nat Sciver-Brunt":0.08,"Ellyse Perry":0.09,"Tazmin Brits":0.1}
```
- New listed sum **0.770**, residual **0.230**.
- Tool response: `Prediction recorded for question 799550: {'Danni Wyatt-Hodge': 0.3, 'Sree Charani': 0.2, 'Nat Sciver-Brunt': 0.08, 'Ellyse Perry': 0.09, 'Tazmin Brits': 0.1}`
- Perry regains only two of the three points removed July 2: the running/net session is positive, but fielding was omitted and final availability remains undecided. The official tournament-wide award has not been announced. Wyatt-Hodge retains her leading-scorer case, Charani her 14-wicket case, and Sciver-Brunt/Brits retain their supported shares. The residual covers Gardner, Mooney and all other eligible recipients, including any complete-shortlist uncertainty.

### Exact unchanged records — no tool calls

- **846335 — women's Wimbledon champion:** `{"Aryna Sabalenka":0.23,"Elena Rybakina":0.19,"Iga Swiatek":0.15,"Coco Gauff":0.08}`; sum **0.650**, residual **0.350**. Sabalenka and Gauff advanced, but Swiatek and Rybakina do not play until July 4. No named contender was eliminated, no new relevant injury was reported in the checked match coverage, and another day of advancement does not justify a cosmetic whole-title redistribution. Sabalenka next faces Osaka and Gauff next faces Bencic, both live obstacles.
- **562262 — July England–India T20I series winner:** `{"England":0.38,"India":0.33}`; sum **0.710**, residual **0.290**. Series remains 0-0 after the Durham abandonment; no second-match result exists yet. England's official XI confirms Archer and Tongue replacing Wood and Mahmood, but their July 4 return/availability was already documented in the June 30 forecast context. It confirms planned rotation rather than creating a material fresh series-strength surprise. India's XI remains unconfirmed. Residual still covers no series winner, including a possible 2-2 finish.
- **131869 — India's first fifty in the separate July Zimbabwe T20I series:** `{"Abhishek Sharma":0.40,"Ishan Kishan":0.14,"Vaibhav Sooryavanshi":0.10,"Shreyas Iyer":0.10,"Sanju Samson":0.05}`; sum **0.790**, residual **0.210**. The dedicated July-3-capped Zimbabwe search returned no articles. Durham innings and possible England-series selection changes are neither Zimbabwe results nor a confirmed Zimbabwe XI. No first fifty is inferred.

## Wimbledon evidence completed by July 3

### Men's third round and actual next opponents

- **Jannik Sinner beat Jenson Brooksby 6-4, 6-3, 6-4** and reaches the last 16. He next plays **Shintaro Mochizuki**, who beat Rafael Jodar 1-6, 7-6(5), 6-4, 6-4. BBC match report/results: https://www.bbc.com/sport/tennis/articles/cevlkr4jxy4o ; ATP opponent report: https://www.atptour.com/en/news/jodar-mochizuki-wimbledon-2026-friday
- **Novak Djokovic beat Arthur Rinderknech 7-5, 6-4, 1-6, 7-6(4)**, his 105th Wimbledon singles win. He next plays **Roman Safiullin**, who beat Joao Fonseca 6-3, 6-3, 6-3. Same BBC report: https://www.bbc.com/sport/tennis/articles/cevlkr4jxy4o
- **Felix Auger-Aliassime beat Michael Zheng 7-6(1), 6-2, 6-1** and next plays **Alejandro Davidovich Fokina**. Reuters report in The Hindu (July 4 IST timestamp covering Friday July 3 in London): https://www.thehindu.com/sport/tennis/wimbledon-2026-sinner-eases-past-brooksby-sabalenka-wins-power-battle-against-ostapenko/article71180585.ece ; independent match detail: https://www.nj.com/sports/2026/07/njs-michael-zheng-falls-to-world-no-4-caps-career-changing-wimbledon-run.html
- **Jan-Lennard Struff beat Daniil Medvedev 7-6(4), 7-6(5), 7-5**. Medvedev led in every set but is eliminated; Struff next plays **Hubert Hurkacz**, who beat Tommy Paul 4-6, 7-6, 7-5, 6-2. https://www.tennismajors.com/wimbledon-news/medvedev-squanders-a-lead-in-every-set-as-struff-completes-a-stunning-turnaround-855009.html ; full relevant men's results: https://www.eurosport.it/tennis/wimbledon/2026/wimbledon-2026-venerdi-3-luglio-i-risultati-del-tabellone-maschile-jodar-medvedev-struff-mochizuki-paul-hurkacz-davidovich-fucsovics_sto23315901/story.shtml
- **Saturday July 4 fixtures, not results:** Alexander Zverev–Marcos Giron and Taylor Fritz–Lorenzo Sonego remain scheduled; their shares are not boosted as though they had advanced. The Saturday/remaining-round schedule context is corroborated by the day-five results/schedule table: https://www.tennismajors.com/wimbledon-news/safiullin-halts-fonseca-in-straight-sets-and-dissolves-into-tears-on-his-return-854986.html

### Women's completed results and remaining fixtures

- **Aryna Sabalenka beat Jelena Ostapenko 6-4, 6-4**, striking 19 winners to six unforced errors, and next plays **Naomi Osaka**. Osaka beat Daria Kasatkina 6-1, 6-3. WTA: https://www.wtatennis.com/news/4530372/sabalenka-passes-ostapenko-test-at-wimbledon-sets-osaka-meeting-next
- **Coco Gauff beat Claire Liu 6-3, 6-7(5), 6-2** after losing three second-set match points; she next plays **Belinda Bencic**, who beat Anna Kalinskaya 6-4, 4-6, 7-6(6). https://www.tennismajors.com/wimbledon-news/gauff-completes-the-top-half-line-up-as-the-leading-names-march-into-the-second-week-855030.html ; Sky corroboration: https://www.skysports.com/tennis/news/12040/13560155/wimbledon-aryna-sabalenka-sets-up-naomi-osaka-showdown-as-novak-djokovic-and-jannik-sinner-advance
- Other completed top-half matches explicitly verified in that full table: Pegula beat Bouzas Maneiro 6-1, 6-3; Krejcikova beat Bartunkova 6-3, 7-5; Muchova beat Sawangkaew 6-2, 7-6(1); Jovic beat Alexandrova 6-3, 3-6, 6-4. These remain covered by q846335's residual; no new name is promoted solely for expected third-round advancement.
- **Saturday July 4, unplayed:** Iga Swiatek–Alexandra Eala and Elena Rybakina–Elise Mertens. The same Tennis Majors table labels both Saturday, plus Anisimova–Keys, Paolini–Sakkari and other remaining third-round matches. No result is invented for either named title contender.

### First men's semifinal order remains unknown

Two of today's capped searches addressed ordering. AP gives only the generic round schedule—men's semifinals Friday July 10—with no top/bottom-to-first/second-match mapping: https://apnews.com/article/wimbledon-tennis-guide-9a029e3751badaa72ba221c6ed179e1a . A dedicated `site:wimbledon.com` query for 2026 draw/SF1/SF2/order-of-play mapping returned **no articles found**. Therefore no official first-semifinal ordering is asserted. The last verified draw half information is not promoted into an official order, and residual probability continues to accommodate that uncertainty. This follows the exact winner-of-first-completed-semifinal criterion.

## Women's T20 World Cup final statistics and July 3 fitness evidence

- Final is **Australia–England at Lord's on Sunday July 5**, not yet played. Both teams have won all six matches. Australia seeks a seventh title; England reached the final by beating South Africa by 40 runs. ICC July 3 England report: https://www.icc-cricket.com/tournaments/womens-t20-worldcup-2026/news/sciver-brunt-turns-attention-to-lord-s-after-oval-masterclass ; AFP July 3 final preview/injury report: https://www.france24.com/en/live-news/20260703-australia-upbeat-about-ultimate-professional-perry-s-fitness-for-world-cup-final
- **Perry's supported tournament batting statistics:** 185 runs at 46.25, strike rate 135.03, plus four wickets; her 38-ball 56 helped eliminate India. She retired hurt after seven deliveries in the semifinal with quad awareness. Cricket Australia July 3 training/statistics report: https://www.cricket.com.au/news/4530234/ellyse-perry-injury-fit-australia-t20-world-cup-final-lords-training-batting-running-nets-wellness-litchfield
- **New July 3 fitness detail:** Perry completed sprint/running drills and a lengthy net, looked solid/moved well, but did **not** join fielding practice. She is expected to train Saturday before the readiness call. Litchfield called her preparation professional and said she was moving well; this improves the outlook without confirming availability. Same Cricket Australia and AFP sources above.
- Phoebe Litchfield said her own earlier quad injury had healed and she feels good; this is not confused with Perry's unresolved status: https://www.cricket.com.au/news/4530236/phoebe-litchfield-australia-t20-world-cup-2026-women-quad-injury-wimbledon-fitness-lords-england-final
- **Award statistics/context:** ICC called Danni Wyatt-Hodge the tournament's leading run-scorer when she made 12 in the second semifinal; with her previously verified 282 base, supported arithmetic is **294**, not a newly invented official-table total. Charani retains **14 wickets** and Perry **185**. Sciver-Brunt made **75 off 47** on return from calf injury and was Player of the Match, not Player of the Tournament. Brits made **51** in South Africa's elimination. ICC official second-semifinal score/report: https://www.icc-cricket.com/media-releases/sciver-brunt-s-spectacular-return-from-injury-guides-england-past-south-africa-and-into-final
- Cricket Australia says Perry is **one of four nominees**, but today's capped evidence did not establish the other three names or a fresh comprehensive leaderboard. No nominee eligibility is inferred for other candidates and no official winner is assumed. Searches that returned no comprehensive shortlist/table are treated as absence of new evidence, not factual disconfirmation.

## Men's England–India schedule/selection and separate Zimbabwe tour

- Official ECB July 3 XI for the **second T20I on Saturday July 4 at Emirates Old Trafford**: Salt, Buttler, Brook (captain), Bethell, Banton, Curran, Jacks, Dawson, Archer, Rashid, Tongue. **Archer and Tongue replace Mahmood and Wood; Tongue is set for his T20I debut.** https://www.ecb.co.uk/news/4530232/england-men-name-xi-for-2nd-vitality-it20-against-india
- The second match starts 2:30pm UK time July 4; it has not been played. India has not announced its XI, and Sooryavanshi's possible debut remains speculation. Schedule corroboration/preview: https://www.racingpost.com/sport/cricket-tips/england-vs-india-second-t20-predictions-betting-tips-and-odds-aK64M9J5bmkx/ ; India selection-preview caution: https://sportstar.thehindu.com/cricket/india-tour-of-england-series-eng-vs-ind-second-t20i-manchester-saturday-preview-lineups-venue-toss-time/article71179488.ece
- Full published series schedule after the July 1 abandonment: second July 4 Manchester, third July 7 Nottingham, fourth July 9 Bristol, fifth July 11 Southampton. https://www.insidesport.in/cricket/jofra-archer-vs-sanju-samson-again-as-england-make-two-changes-for-2nd-t20i-in-manchester/ . No future result or unassailable lead is assumed.

## Search ledger (exactly 10 shared capped calls)

1. July 2–3 men's Wimbledon results/next opponents: 6 chunks; BBC, Sky, ATP/Reuters, used above.
2. July 2–3 women's Wimbledon results/next opponents: 7 chunks; WTA/Tennis Majors/Sky used.
3. June 20–July 3 men's semifinal order: AP generic schedule only, no mapping.
4. July 2–3 Australia–England final statistics/Perry/award context: 6 chunks; Cricket Australia, AFP, ICC used.
5. July 1–3 official award nominees/statistics: 2 chunks; ICC semifinal details, no fresh full shortlist/table.
6. July 2–3 England–India second-T20 schedule/selection: 8 chunks; ECB official XI and previews used.
7. June 25–July 3 India–Zimbabwe squad/schedule/selection: **no articles found**.
8. July 3 men's Wimbledon Auger-Aliassime/Medvedev/other results and opponent/injury check: 5 chunks; completed results verified, no new named-contender injury report surfaced.
9. June 20–July 3 exact four-nominee/runs-wickets query: 1 chunk; Perry statistics/four-nominee statement only.
10. June 20–July 3 `site:wimbledon.com` SF1/SF2/order-of-play mapping: **no articles found**.

Negative findings are reported as no found evidence, not proof of absence. The completed-match and official-team records above, not scheduled fixtures or speculative XIs, drive the forecasts. Final accepted/unchanged status: **985440 accepted, 846335 unchanged, 742225 accepted, 258607 accepted, 799550 accepted, 562262 unchanged, 131869 unchanged**.
