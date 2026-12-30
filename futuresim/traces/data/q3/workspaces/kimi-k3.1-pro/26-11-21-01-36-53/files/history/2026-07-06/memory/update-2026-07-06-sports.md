# Sports update — evidence cutoff 2026-07-06

## Scope and result

- Reviewed the 29 assigned active qids only. Rechecked `market.csv`, the latest per-qid prediction records across the dated files, and `update-2026-07-05-sports.md`. Market/prediction files were not edited.
- **10 material revisions accepted; 19 distributions retained; 0 failed submissions.** Each submission was a separate one-qid call. All accepted payloads have 4–5 real named outcomes, finite nonnegative values, totals no greater than 1, and positive live-field residual.
- Used **6/10** targeted `search_news` calls, all capped `to_date=2026-07-06`; no `next_day`, Git, or native web calls. `news-priority-2026-07-06.json` was used as triage only, with publication times and facts checked against the articles.
- Retained forecasts were not refreshed merely because a day elapsed.

## Local July 6 archive audit

Read `/agent/workspace/articles/2026/07/06/articles.jsonl` null-safely with `python -I`, testing `date_publish` before using article content and excluding `date_publish[:10] > 2026-07-06`.

| Check | Count |
|---|---:|
| Total rows | 2,971 |
| Eligible through July 6 | 2,731 |
| Future-date excluded | 240 |
| Null publication dates | 0 |
| Invalid rows | 0 |

Eligible publication-date counts: July 1 = 10; July 2 = 11; July 3 = 54; July 4 = 14; July 5 = 282; July 6 = 2,360. Visible publication times were checked separately from archive metadata.

## Completed evidence used

### World Cup

- England defeated Mexico **3–2**. Bellingham scored at 36 and 38 minutes; Kane converted a 60th-minute penalty and also assisted Bellingham. Mexico scored through Quiñones and Jiménez. England next plays Norway in **Miami on July 11**; England is live, Mexico is out.
  - FIFA, July 6: https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights
  - ESPN, July 6: https://www.espn.com/soccer/story/_/id/49280180/mexico-england-world-cup-2026-result-score-recap-jude-bellingham-harry-kane-jarell-quansah
- Spain defeated Portugal **1–0**, completed July 6, with Merino scoring at **90+1**. AP confirms the late goal and full-time result; Ferran Torres supplied the winner's service in Sofascore's completed-match report. Portugal is eliminated. Yamal did not score or assist that winner and Oyarzabal remained on four goals.
  - AP, July 6: https://apnews.com/article/world-cup-portugal-spain-score-38ab465c7d5734bb504d3e44292d5a6a
  - Sofascore, July 6: https://www.sofascore.com/news/spain-1-0-portugal-merino-seals-world-cup-win-in-stoppage-time
- Golden Boot table after the completed matches: Mbappé 7 goals/2 assists; Messi 7/0; Haaland 7/0; Kane 6/1; Dembélé 4/2; Oyarzabal 4/1. Tie-break is assists, then minutes. Kane was increased, but not made favorite over the three players on seven.
  - Al Jazeera, July 6: https://www.aljazeera.com/sports/2026/7/6/who-is-leading-the-race-for-the-fifa-world-cup-2026-golden-boot-award
- **USA–Belgium was pregame, not a result.** USA Today's timestamp-valid page was updated July 6 at 5:29 p.m. ET for an 8 p.m. ET kickoff; Sporting News likewise showed pregame updates. Both possible winners remain unnamed-field/live candidates in q935518, rather than an asserted quarterfinalist.
  - https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/06/usa-belgium-world-cup-live-score-usmnt-lineups-watch-highlights/90817355007/
  - https://www.sportingnews.com/us/soccer/news/usa-vs-belgium-world-cup-live-score-result-highlights/025e4e52bfdf8bb1180f0950
- Bellingham's completed two-goal R16 performance was considered separately for the tournament Golden Ball (q581542); this was not treated as proof he will win either the match or tournament award, nor as a Golden Boot leaderboard move.

### Wimbledon — completed Monday fourth-round matches

- Women: Paolini beat Eala 6–4, 4–6, 6–3; Kostyuk beat Krueger 6–4, 6–4; Mertens beat Bouzkova 6–4, 6–4; Noskova beat Keys 6–4, 7–6(2). The lower-quarterfinal pairs are **Paolini–Kostyuk** and **Noskova–Mertens**, joining **Osaka–Muchova** and **Pegula–Gauff**. Keys is out; Noskova and Kostyuk are not merely future generic-field candidates.
- Men: Cobolli beat De Minaur 7–5, 7–6(4), 6–3; Fery beat Dimitrov 7–5, 3–6, 4–6, 6–4, 7–6(10–7); Fritz beat Bublik 7–6(1), 6–4, 6–4. Cobolli–Fery is a quarterfinal. Fritz has 23 aces/47 winners in his 1h39 win and a reported 10–5 head-to-head against Zverev.
- **Zverev–Lehecka was suspended unfinished**, with Zverev leading 6–4, 7–5, 3–3. It was not treated as a Zverev quarterfinal advancement or a retirement.
  - AP results, July 6: https://wtop.com/sports/2026/07/wimbledon-results-8/
  - Reuters via CNA, July 6: https://www.channelnewsasia.com/sport/cobolli-and-paolini-keep-bubbling-wimbledon-quarter-finals-britains-fery-stays-afloat-6236241
  - Reuters via Khaleej Times, July 6: https://www.khaleejtimes.com/sports/tennis/cobolli-and-paolini-keep-bubbling-into-wimbledon-quarterfinals
  - AFP/France24 on Fritz, July 6: https://www.france24.com/en/live-news/20260706-fritz-powers-past-bublik-into-wimbledon-last-eight-again
  - AFP/O Globo on the curfew suspension, visibly July 6, 20:15: https://oglobo.globo.com/esportes/noticia/2026/07/06/jogo-de-zverev-pelas-oitavas-de-wimbledon-e-interrompido-por-toque-de-recolher-entenda.ghtml
  - Sport.de, July 6, 23:56, independently confirms the same 6–4, 7–5, 3–3 suspension: https://www.sport.de/news/ne16951663/wimbledon--bis-zur-sperrstunde-zverev-gegen-lehecka-voll-auf-kurs/
- Cobolli's recent French Open runner-up finish and return to a second successive Wimbledon quarterfinal were source-confirmed; they justify naming him in q742225 without doing so in q985440, whose target is the first semifinal actually completed.
  - Reuters via Straits Times, July 6: https://www.straitstimes.com/sport/tennis/cobolli-dismantles-de-minaur-for-return-to-wimbledon-quarter-finals

### India–Zimbabwe squad

- ICC's official July 6 squad of 15 is: Shreyas Iyer (captain), Tilak Varma, Vaibhav Sooryavanshi, Abhishek Sharma, Ishan Kishan, Shivam Dube, Suryansh Shedge, Rinku Singh, Harsh Dubey, Varun Chakaravarthy, Prince Yadav, Yash Thakur, Ashok Sharma, Mayank Yadav and Prabhsimran Singh.
- **Sanju Samson is not selected** and was removed from q131869. Vaibhav Sooryavanshi is selected; Indian Express reports him as a possible first-choice opener beside Abhishek. Prabhsimran is a maiden call-up/alternative top-order option, while Ishan remains a primary wicketkeeper option. Playing XIs are not known and no series fifty has occurred. Matches are July 23/25/26 in Harare.
  - ICC, July 6: https://www.icc-cricket.com/news/india-hand-multiple-maiden-t20i-call-ups-for-zimbabwe-tour
  - Indian Express, July 6: https://indianexpress.com/article/sports/cricket/india-zimbabwe-tour-t20-series-squad-sanju-samson-dropped-10774227/

### German MotoGP — preview only

- Official MotoGP describes Marc Márquez as favorite at his strongest venue, seeking a tenth German GP win. Ogura arrives after his Assen main-race win; Raul Fernandez won the Assen sprint and was second in its GP, making him a material live-field candidate. Bezzecchi will race but is battered after the Assen crash. Martin leads Bezzecchi by seven points.
- Fermín Aldeguer remains out and unreplaced; Álex Márquez is recovering. Crutchlow continues replacing Zarco. These are entry/form facts, **not a German qualifying, sprint or main-race result**.
  - Official form preview, July 6: https://www.motogp.com/en/news/2026/07/06/hot-headlines-motogps-unpredictable-title-fight-hits-halfway-mark-in-germany/1075934
  - Official Aldeguer entry update, July 6: https://www.motogp.com/en/news/2026/07/06/no-replacement-for-aldeguer-in-germany/1076527
  - Official schedule, July 6: https://www.motogp.com/en/news/2026/07/06/time-schedule-liqui-moly-grand-prix-of-germany/1075564
- Only German main-race q897546 was revised. This venue-specific form was not automatically transferred to British main-race q259947.

## Exact accepted revisions and literal API returns

### q935518 — winner of the first World Cup semifinal

- Prior: `{"France":0.4,"Spain":0.25,"Portugal":0.09,"Morocco":0.08}`
- Accepted: `{"France":0.41,"Spain":0.30,"Morocco":0.08,"USA":0.06,"Belgium":0.04}`
- Reason: Spain advanced; Portugal is out. France/Morocco are not declared Boston winner. USA and Belgium denote the genuine pregame alternatives, not a fabricated result. Positive residual = 0.11.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 935518: {'France': 0.41, 'Spain': 0.3, 'Morocco': 0.08, 'USA': 0.06, 'Belgium': 0.04}"}
  ```

### q439898 — Atlanta semifinal winner

- Prior: `{"Argentina":0.31,"England":0.185,"Norway":0.15,"Colombia":0.08,"Switzerland":0.06}`
- Accepted: `{"Argentina":0.31,"England":0.22,"Norway":0.14,"Colombia":0.08,"Switzerland":0.06}`
- Reason: England is confirmed through to face Norway in Miami, the feeder for Atlanta; no Atlanta semifinalist or winner is asserted. Positive residual = 0.19.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 439898: {'Argentina': 0.31, 'England': 0.22, 'Norway': 0.14, 'Colombia': 0.08, 'Switzerland': 0.06}"}
  ```

### q592683 — World Cup third-place playoff winner

- Prior: `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}`
- Accepted: `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055}`
- Reason: eliminated Portugal removed; neither semifinal nor its losers has been played, so no third-place participant is invented. Positive residual = 0.705.
- Literal API return:
  ```json
  {"result":"Prediction recorded for question 592683: {'Argentina': 0.09, 'France': 0.08, 'Spain': 0.07, 'England': 0.055}"}
  ```

### q201629 — official Golden Boot winner

- Prior: `{"Kylian Mbappe":0.38,"Lionel Messi":0.29,"Erling Haaland":0.19,"Harry Kane":0.065,"Mikel Oyarzabal":0.03}`
- Accepted: `{"Kylian Mbappe":0.38,"Lionel Messi":0.29,"Erling Haaland
[...truncated]