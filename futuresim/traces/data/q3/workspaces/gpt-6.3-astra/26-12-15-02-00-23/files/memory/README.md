# Forecasts for June 24, 2026

The June 24 market had 252 entries, all open. The harness confirmed positive submissions for 251 distinct qids. Question 126882 was left unanswered because it asks for identification of a chemical munition. The June 24 ledgers represent the last acknowledged outcomes for each question. A repeated submission on the same day replaces the earlier distribution. Use the refreshed market and predictions directory for subsequent days.

- `2026-06-24/forecasts.csv` is the exported review sheet. `2026-06-24/forecasts.json` contains the same forecasts with the harness field names.
- `july`, `augfirst`, `auglate`, and `sept` contain the June 24 research notes and qid maps. The zero-based row references in these notes are for the initial market only. Refer to question IDs if the order changes.
- The initial audit script is specific to the June 24 snapshot. It compares all four ledgers, asserts valid identifiers and probabilities, and verifies the exported sheet. Partial totals are deliberate. Use no more than five concrete outcomes and leave probability unallocated for omitted possibilities. “None” is an answer only where the resolution criteria expressly define a no-event outcome.
- The final June 24 searches brought the total to 400 of 3,000, leaving approximately 2,600. Read local daily articles first. Reserve searches for developments affecting several markets, new information on open fields, and imminent closing dates. The dates in the question text and market date can differ. The listed date matters for the opportunity to update.
- On June 25 check the World Cup group finishes and revised knockout paths, T20 standings, the NBA draft and qualifying offers, Kremlin announcements, New York's data-centre bill, the Seattle sale, and the US listing for SK Hynix. Watch the Wimbledon draw June 26, then the Austrian Grand Prix. Revisit the June 24 notes before querying longer-dated questions.
- The early labels are predictive, not assertions that named people engaged in any conduct, and not conclusions about unresolved events. Log revisions against dated evidence.

The June 24 session was rechecked before rollover. The official predictions/2026-06-24.json file exactly matched all 251 submitted distributions, even though my_prediction in the same-day market snapshot was blank. There were no new articles or resolutions and no revisions.

## June 25

No resolved or new questions. 251 active forecasts including 18 verified revisions. The search allowance is now 2,574. See 2026-06-25/notes.md for the next update, current evidence and daily tools. The records in predictions/ and the refreshed market take precedence over earlier ledgers.

## June 26

All 252 questions remain open, 251 forecasts active. Verified 19 revisions in the official file. There are 2,535 searches remaining. See 2026-06-26/notes.md for evidence and pending developments. Run python memory/review_day.py on the next snapshot. The working World Cup model now fixes groups A through F and I, with a copy saved in the dated folder.

## June 27

252 open, 251 covered, 23 revisions verified. 2,493 searches remain. Read 2026-06-27/notes.md for the group and fixture changes needed when World Cup group play ends. The June 27 directory includes the championship model f1.py and a scorer model. Run python memory/review_day.py on each new snapshot and use --export after submitting updates.

## June 28

252 open, 251 covered, 31 verified revisions, 2,457 searches remaining. See 2026-06-28/notes.md. The World Cup bracket is fixed. Add winners by match number to memory/worldcup_results.json. A reusable functions.exec tool helper is in memory/daily_tools.js. The first Wimbledon matches and three more World Cup knockout fixtures are due June 29.

## June 29

252 open, 251 covered, 17 revisions verified, 2,416 searches left. See 2026-06-29/notes.md for the NBA and Wimbledon updates and World Cup match numbers. Brazil joined Canada in memory/worldcup_results.json. Germany vs Paraguay was 1–1 at 90 minutes in the best available June 29 report. Enter the final result when available. Run python memory/review_day.py each day, and add --export after submitting.

## June 30

252 active, 251 covered, 27 verified updates. 2,359 searches remaining. See 2026-06-30/notes.md. World Cup winners 73 to 78 are in memory/worldcup_results.json. On July 1 check first listed resolutions, NBA free agency and summer league, CDC surveillance, the England semifinal, Wimbledon and the two western Pacific disturbances. The June 30 local archive had just 53 articles, so most new evidence came from date-capped searches.

## July 1

249 active, 248 covered, 24 verified revisions. First three resolutions netted +24.94 TW points. The market order changed, so use fresh row positions and check IDs every day. See 2026-07-01/notes.md, resolutions.csv and market_status.csv. 2,319 searches left. July 2 priorities include storm naming, USA vs Bosnia, the England women's semifinal, Wimbledon and NBA free agency.

## July 2

249 active, 248 covered, no new resolutions, 22 verified revisions. 2,283 searches left. See 2026-07-02/notes.md for storm naming, the IPO record, tennis, cricket, NBA, economy and World Cup details. Results 73–82 and 84 are in memory/worldcup_results.json. Check 83 and 85–88 on July 3. Use July 2 scorers.py with updated match locks and player totals. Check Trey Alexander and Michigan before the July 4 listed deadline, Bavi track, SK hynix price, ICC awards, Wimbledon and Silverstone sprint qualifying. US equity markets are closed July 3.

## July 3

249 active, 248 covered, no new resolutions, 26 verified revisions and 2,228 searches left. See 2026-07-03/notes.md. World Cup locks in memory/worldcup_results.json cover 73–85 and 88. Argentina vs Cape Verde was level at 84 minutes. Check 86, 87, 89 and 90 and update July 3 scorers.py. Silverstone sprint and main qualifying due July 4. Update July 3 f1.py after the sprint. Check any resolutions and rebuild the market row map, then the ICC award shortlist, Bavi track, Wimbledon, NBA and Moldova.

## July 4

247 active, 246 covered, 26 verified revisions and 2,179 searches left. Two new resolutions in 2026-07-04/resolutions.csv, cumulative TW score 36.43. See notes.md in that folder. The CSV reordered. Reconstruct the ID map again after July 5 cricket and F1 results. Check World Cup 91 and 92 (locks through 90), the first half of each Wimbledon draw, Bavi track and upcoming Moldovan consultations. July 4 tennis.py, f1.py and scorers.py can be reused with updated results.

## July 5

244 active, 243 covered, 28 verified revisions and 2,131 searches left. Three resolutions added 36.75 TW points, cumulative 73.18. See 2026-07-05/notes.md, resolutions.csv and market_status.csv. World Cup locks 73–91 now include Norway. Check 92 and 93 next, update July 5 scorers.py and tennis.py, then check Bavi, Farage, Moldova, US trade, Dugan and SK hynix. The July 5 F1 model now only has Spa remaining.

## July 6

244 active, 243 covered. No new resolutions. Verified 28 revisions and 2,079 searches remain. See 2026-07-06/notes.md. On July 7 reconcile the market and trade data, UK by-election reports, PAS consultations, Dugan, Bavi track, SK hynix prices and England vs India T20. World Cup results through 93 are locked. Check 94–96 and update July 6 scorers.py. July 6 tennis.py includes Zverev vs Lehecka at curfew, both days' fourth rounds otherwise complete. Add quarterfinal results to the next round's dictionary. See markets.py for the market cap and IPO models.

## July 7

242 active, 241 covered. Two resolutions added 83.97 TW points for 157.15 cumulative. 26 revisions verified, 2,031 searches left. The market reordered again. See 2026-07-07/notes.md and resolutions.csv. On July 8 check Dugan and Moldova, Bavi track and evacuations, updated SK hynix pricing, Wimbledon quarterfinals, Tour stage five and Fed minutes. Reuse tennis.py and markets.py. World Cup winners through 96 are locked, check prices and referee assignments before July 9.

## July 8

240 active, 239 covered, 33 revisions. Two resolutions added 20.62 TW points, cumulative 177.77. 1,983 searches left. See 2026-07-08/notes.md. On July 9 check SK hynix final pricing, UK university FOI report, England vs India T20, Bavi track and province evacuation totals, Wimbledon official Friday order of play and women's semis. Add women round 2 winners in tennis.py. World Cup through match 96 is locked, check 97 late Thursday and update scorers.py. See markets.py for the seven-session market cap model.

## July 9

236 active, 235 covered, 29 verified revisions. Four resolutions brought cumulative TW to 371.10. 1,932 searches left. See 2026-07-09/notes.md. On July 10 check Bavi evacuation counts and track, men's Wimbledon semis (Zverev vs Fery first), China visit to Pyongyang (Zhao Leji), Seahawks, Sachsenring practice, Spain vs Belgium and World Cup scorer stats. World Cup through 97 locked. Reuse tennis.py, markets.py, scorers.py. After review_day.py --export, use python memory/export_results.py with today's scores.json mapping newly closed qids to [Brier, TW] and optional third value giving the matched forecast label.

## July 10

234 active, 233 covered, 24 verified revisions. Both resolutions correct, +43.50 TW for 414.60 cumulative. 1,888 searches left. See 2026-07-10/notes.md. On July 11 check Bavi landfall, Pyongyang delegation, Wimbledon finals, MotoGP qualifying and sprint, Seahawks, All-Star changes and World Cup matches 99 and 100. Bracket locked through 98. Update scorers.py for goals, assists and minutes. Reuse markets.py on Monday. Export with review_day.py --export then export_results.py after adding scores.json.

## July 11

230 active, 229 covered, 28 verified revisions. Four resolutions brought cumulative TW to 534.00. 1,828 searches left. See 2026-07-11/notes.md. On July 12 check Wimbledon, Sachsenring, Pyongyang, Trump TN-09, New York moratorium, MLB lineup, World Cup odds and referees. Bracket locked through match 100. Get actual Argentina vs Switzerland stats, then remove temporary Argentina exposure in scorers.py and update Messi totals, also check Kane and Bellingham. DC fields in dc.py. Use July 10 markets.py on Monday. Export with review_day.py --export then export_results.py with scores.json.

## July 12

228 active, 227 covered, 24 verified revisions. Both favorites won, cumulative TW 677.64. 1,768 searches left. See 2026-07-12/notes.md. On July 13 check Trump TN-09, Pyongyang visit, New York moratorium, MLB All-Star lineups, referee appointments, World Cup odds, England Test coach and Noul. Update July 10 markets.py at Monday close. Bracket locked through match 100. Messi and Mbappé tied 8 goals with Mbappé leading assists 3–2. Reuse July 12 scorers.py and f1.py. Export with review_day.py --export then export_results.py with scores.json.

## July 13

227 active, 226 covered, 30 verified revisions. Brent Taylor correct, +99.06 TW for cumulative 776.70. 1,707 searches left. See 2026-07-13/notes.md. On July 14 check Pyongyang, New York, MLB All-Star, France vs Spain and all World Cup derivatives, Tour stage 11, new Open odds, Noul and Sinaloa. Bracket locked through 100. Update memory/worldcup_results.json and July 13 scorers.py after match 101. Update July 13 markets.py for three remaining sessions. Export with review_day.py --export then export_results.py with scores.json.

## July 14

223 active and 222 covered. Four resolutions added 104.08 TW to reach 880.78. 34 verified revisions and 1,653 searches left. See 2026-07-14/notes.md. On July 15 check Tour stage 11, England vs Argentina, referee shortlist, French squad rotation, Golden Boot and Golden Ball. Spain won match 101. Add 102 to worldcup_results.json and update July 14 scorers.py. Check SANA on Hussein al-Salama, Open weather, Noul, India flood totals and Bahrain GP options. Use memory/market_cap.py with the date and three updated caps, then review_day.py --export and export_results.py with scores.json.

## July 15

221 active, 220 covered, 24 verified revisions. Two resolutions brought cumulative TW to 908.31. 1,599 searches remain. See 2026-07-15/notes.md. On July 16 check FIFA referee assignment, Open round one leaderboard, market caps (one session left), Argentina and Spain award odds, France and England team rotation, SANA, Section 338 news and F1. World Cup bracket locked through 102. Use July 15 scorers.py and f1.py. Use memory/market_cap.py with NVDA GOOGL AAPL caps. Export with review_day.py --export then export_results.py with scores.json.

## July 16

220 active, 219 covered, 30 verified revisions. Vinčić +1.95 TW for cumulative 910.26. 1,535 searches remain. See 2026-07-16/notes.md for the July 17 priorities. Check Friday results, Rogers deal, France and England lineups, Spa practice, UFC weigh-in, Noul, Rohit Sharma and LeBron. Use the July 16 scorers.py and f1.py. The World Cup bracket is locked through 102. Run review_day.py --export and export_results.py with scores.json.

## July 17

217 active, 216 covered, 31 verified revisions. Apple, Lucas Herbert and Nuseirat refugee camp combined for −41.43 TW, cumulative 868.83. 1,479 searches remain. See 2026-07-17/notes.md. On July 18 lock in World Cup match 103, update scoring totals and both awards, check Spa qualifying, Rogers, London mile, UFC, Syria, Noul, Section 338, Ukraine, Vozinha and Salah. Reuse July 17 scorers.py and f1.py. Review other stale forecasts in small batches when new evidence arrives. Use review_day.py --export then export_results.py with scores.json.

## July 18

213 active, 212 covered, 30 verified revisions. Chelsea, England, Dricus du Plessis and Josh Kerr combined for −3.39 displayed TW, cumulative 865.43. 1,431 searches remain. See 2026-07-18/notes.md. On July 19 check World Cup and Spa results, Section 338, Syrskii succession, Noul, Spain wildfires and monsoon totals, LeBron, Syria, transfers and India selections. Bracket complete through 103. Use review_day.py --export then export_results.py with scores.json.

## July 19

208 active, 207 covered, 31 verified revisions. Five outcomes added 82.33 rounded TW for cumulative 947.75. 1,383 searches remain. World Cup final locked. See 2026-07-19/notes.md. On July 20 prioritize Section 338, Ukraine, Noul, Indian floods and European wildfires, LeBron, Vozinha, UFC 331 news, Zimbabwe and F1. New memory/mentions.py accepts start date for checking mentions since last prediction. Use review_day.py --export then export_results.py with scores.json.

## July 20

207 active, 206 covered, 25 verified revisions. Canada was our leading Section 338 forecast. +19.12 TW for cumulative 966.87. 1,334 searches left. See 2026-07-20/notes.md for sources and next checks, league.py for MLS and Nations League. July 21 priorities include Ukraine, Noul, Indian floods, European wildfires, transfers, LeBron and Commonwealth Games. Set up daily JS helpers in functions.exec with `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-21')` using the current simulation date. Use review_day.py --export then export_results.py with scores.json.

## July 21

205 active, 204 covered, 26 verified revisions. Both top choices, Drapatyi and Guangdong, correct for +91.69 TW, cumulative 1058.56. 1,287 searches left. See 2026-07-21/notes.md. Next July 22 prioritize floods, national fire declarations, India Zimbabwe, LeBron, Vozinha, Salah, Commonwealth Games and W Indies squads. Monitor new AJK schedule, MLS and Red Sea. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-22')`. Run review_day.py --export then export_results.py with scores.json.

## July 22

204 active, 203 covered, 29 verified revisions. Assam correctly led on final day but −0.48 TW across all days, cumulative 1058.08. 1,239 searches remain. See 2026-07-22/notes.md and league.py to enter MLS results. July 23 priorities include India match and wildfires, LeBron, Vozinha, Salah, CWG, MLS, West Indies squad, F1, Red Sea, UN debate and Venice programme. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-23')`. Run review_day.py --export then export_results.py with scores.json.

## July 23

202 active, 201 covered, 27 verified revisions. Sooryavanshi second at 25.1% and Spain first at 31.6%, +26.34 displayed TW, cumulative 1084.41. 1,197 searches remain. See 2026-07-23/notes.md, league.py and wafcon.py. July 24 check gymnastics, LeBron, Vozinha, Hungary practice, Sepang, cricket, transfers, diplomacy. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-24')`. Run review_day.py --export then export_results.py with scores.json.

## July 24

198 active, 198 covered, 24 verified revisions. Four resolutions including one without a forecast. TW 1030.00 cumulative. 1,156 searches remain. July 25 priorities in 2026-07-24/notes.md. Check Hungaroring, Sepang, Diomande, Peru, Tarouba cricket, Washington draws, Red Sea, track, MLS and Mexican football. See July 23 league.py and wafcon.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-25')`. Run review_day.py --export then export_results.py with scores.json.

## July 25

196 active, 196 covered, 28 verified revisions. Norris 7.9% in FP3 and Sepang 85.2% for replacement venue. TW −17.60 combined, 1012.40 cumulative. 1,120 searches remain. Priorities for July 26 in 2026-07-25/notes.md. See dc.py, league.py, f1.py, hockey.py and July 23 wafcon.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-26')`. Run review_day.py --export then export_results.py with scores.json.

## July 26

194 active, 194 covered. Verified 35 distinct revisions and two resolutions. Both final favorites right but prior forecasts costly, TW cumulative 939.94. 1,082 searches left. July 27 priorities and scripts in 2026-07-26/notes.md. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-27')`. Run review_day.py --export then export_results.py with scores.json.

## July 27

192 active and covered. Verified 27 revisions. Espá first and Greaves omitted. TW +12.37, cumulative 952.31. 1,044 searches left. July 28 priorities and scripts in 2026-07-27/notes.md. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-28')`. Run review_day.py --export then export_results.py with scores.json.

## July 28

191 active and covered. 26 verified revisions. Iraq 9.4%, TW −23.75 and cumulative 928.57. 1,012 searches left. See 2026-07-28/notes.md for July 29 priorities and scripts. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-29')`. Run review_day.py --export then export_results.py with scores.json.

## July 29

187 active and covered. Verified 23 revisions and four resolutions. Net TW −14.77 and cumulative 913.80. 980 searches left. July 30 priorities in 2026-07-29/notes.md. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-30')`. Run review_day.py --export then export_results.py with scores.json.

## July 30

184 open and covered, 33 verified revisions. Three resolutions, TW cumulative 930.94. 944 searches left. July 31 priorities in 2026-07-30/notes.md. Review calibration.txt for overconfidence. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-07-31')`. Run review_day.py --export then export_results.py with scores.json.

## July 31

182 open and covered, 28 verified revisions. Both top picks correct, +132.70 TW, cumulative 1063.64. 916 searches left. August 1 priorities and source notes in 2026-07-31/notes.md. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-01')`. Run review_day.py --export then export_results.py with scores.json.

## August 1

181 open and covered, 19 revisions verified. Top pick correct, +40.01 TW and cumulative 1103.65. 886 searches remaining. See 2026-08-01/notes.md for August 2 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-02')`. Run review_day.py --export then export_results.py with scores.json.

## August 2

179 open and covered, 24 verified revisions. One of two favorites correct, +1.51 TW and cumulative 1105.16. 856 searches left. August 3 priorities in 2026-08-02/notes.md. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-03')`. Run review_day.py --export then export_results.py with scores.json.

## August 3

176 open and covered, 23 revisions verified. Two of three top picks correct, +29.14 TW and cumulative 1134.30. 825 searches remaining. See 2026-08-03/notes.md for August 4 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-04')`. Run review_day.py --export then export_results.py with scores.json.

## August 4

170 open and covered, 27 verified revisions. Three of six top picks correct, cumulative TW 1295.24. 793 searches left. See 2026-08-04/notes.md for August 5 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-05')`. Run review_day.py --export then export_results.py with scores.json.

## August 5

168 open and covered, 26 revisions verified. Both top picks correct, +107.33 TW, cumulative 1402.57. 761 searches left. See 2026-08-05/notes.md for August 6 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-06')`. Run review_day.py --export then export_results.py with scores.json.

## August 6

164 open and covered, 32 revisions verified. One of four top picks correct, −59.08 TW and cumulative 1343.49. 729 searches left. See 2026-08-06/notes.md for August 7 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-07')`. Run review_day.py --export then export_results.py with scores.json.

## August 7

162 open and covered, 16 revisions verified. Neither top pick correct, −23.17 TW and cumulative 1320.32. 698 searches left. See 2026-08-07/notes.md for August 8 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-08')`. Run review_day.py --export then export_results.py with scores.json.

## August 8

159 open and covered, 24 verified revisions. One of three top picks correct, cumulative TW 1312.60. 668 searches left. See 2026-08-08/notes.md for August 9 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-09')`. Run review_day.py --export then export_results.py with scores.json.

## August 9

158 open and covered, 15 verified revisions. Missed the one resolved top pick, TW −3.65 to 1308.95. 638 searches left. See 2026-08-09/notes.md for August 10 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-10')`. Run review_day.py --export then export_results.py with scores.json.

## August 10

157 open and covered, 25 verified revisions. Missed the one resolved top pick, TW −8.98 to 1299.97. 608 searches left. See 2026-08-10/notes.md for August 11 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-11')`. Run review_day.py --export then export_results.py with scores.json.

## August 11

153 open, all covered. 25 verified revisions. All four resolved favorites correct, TW +257.96 to 1557.93. 569 searches left. See 2026-08-11/notes.md and tennis.py for Cincinnati draws and August 12 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-12')`. Run review_day.py --export then export_results.py with scores.json.

## August 12

147 open, all covered. 27 verified revisions. Five of six resolved favorites correct, TW +287.87 to 1845.80. 539 searches left. See 2026-08-12/notes.md and tennis.py for Cincinnati draws and August 13 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-13')`. Run review_day.py --export then export_results.py with scores.json.

## August 13

145 open, all covered. 28 verified revisions. One of two resolved favorites correct, TW −32.28 to 1813.52. 512 searches left. See 2026-08-13/notes.md, tennis.py, golf.py and swim.py for August 14 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-14')`. Run review_day.py --export then export_results.py with scores.json.

## August 14

144 open, all covered. 28 verified revisions. Tanzid Hasan second at 31.4%, TW −8.20 to 1805.32. 482 searches left. See 2026-08-14/notes.md, tennis.py, golf.py and hockey.py for August 15 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-15')`. Run review_day.py --export then export_results.py with scores.json.

## August 15

137 open and covered, 20 verified revisions. Five of seven favorites correct, TW +243.26 to 2048.58. 451 searches left. See 2026-08-15/notes.md for August 16 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-16')`. Run review_day.py --export then export_results.py with scores.json.

## August 16

134 open and covered, 26 verified revisions. All three favorites correct, TW +72.07 to 2120.65. 422 searches left. See 2026-08-16/notes.md for August 17 priorities, tennis.py, mixed.py, swim.py, celtic.py, hockey.py and florida.py for models. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-17')`. Run review_day.py --export then export_results.py with scores.json.

## August 17

131 open and covered, 29 verified revisions. All three resolved favorites correct, TW +143.34 to 2263.99. 392 searches left. See 2026-08-17/notes.md, tennis.py, mixed.py, fees.py and elections.py for August 18 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-18')`. Run review_day.py --export then export_results.py with scores.json.

## August 18

123 open and covered, 30 verified revisions. Six of eight favorites correct, TW +166.81 to 2430.80. 357 searches left. See 2026-08-18/notes.md, tennis.py, celtic.py, prices.py and uso.py for August 19 priorities. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-19')`. Run review_day.py --export then export_results.py with scores.json.

## August 19

121 open and covered, 31 verified revisions. One of two favorites correct, TW +80.67 to 2511.47. 327 searches left. See 2026-08-19/notes.md, tennis.py, elections.py, cricket.py, sydney.py, fees.py and celtic.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-20')`. Run review_day.py --export then export_results.py with scores.json.

## August 20

116 open and covered, 26 verified revisions. Three of five resolved favorites correct, TW +216.74 to 2728.21. 303 searches left. See 2026-08-20/notes.md, tennis.py, uso.py, weekend.py, fees.py and attempts.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-21')`. Run review_day.py --export then export_results.py with scores.json.

## August 21

114 open and covered, 28 verified revisions. Both resolved favorites correct, TW +96.97 to 2825.18. 283 searches left. See 2026-08-21/notes.md, tennis.py, uso.py, mixed.py, f1.py, cricket.py, fees.py, throws.py and weekend.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-22')`. Run review_day.py --export then export_results.py with scores.json.

## August 22

108 open and covered, 24 verified revisions. Two of six favorites correct, TW +113.67 to 2938.85. 265 searches left. See 2026-08-22/notes.md, tennis.py, mixed.py, f1.py, cricket.py, football.py and weekend.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-23')`. Run review_day.py --export then export_results.py with scores.json.

## August 23

102 open and covered, 26 verified revisions, seven new leaders. Five of six favorites correct. TW +103.90 to 3042.75. 248 searches left. See 2026-08-23/notes.md, tennis.py, f1.py, football.py, celtic.py and fees.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-24')`. Run review_day.py --export then export_results.py with scores.json.

## August 24

98 active and covered, 28 verified revisions, five changed favorites. Two of four favorites correct. TW −29.81 to 3012.94. 231 searches left. See 2026-08-24/notes.md, tennis.py, cricket.py, celtic.py, f1.py and fees.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-25')`. After submitting, run review_day.py --export and export_results.py with scores.json.

## August 25

93 open and covered, 18 verified revisions and three changes of favorite. Two of five favorites correct. TW +99.57 to 3112.51. 205 searches left, about 5.7 a day. See 2026-08-25/notes.md, food.py, fees.py, tennis.py, elections.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-26')`. After submitting, run review_day.py --export and export_results.py with scores.json.

## August 26

91 open and covered, 17 verified changes, two changes of favorite. One of two favorites correct. TW +23.30 to 3135.81. 192 searches remain. See 2026-08-26/notes.md, football.py and fees.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-27')`. After submitting, run review_day.py --export and export_results.py with scores.json.

## August 27

88 open and covered, 20 verified revisions, two changed favorites. All three top choices correct. TW +46.59 to 3182.40, 178 searches left. See 2026-08-27/notes.md, fees.py, football.py, sydney.py, tennis.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-28')`. After submitting run review_day.py --export then export_results.py with scores.json.

## August 28

86 open and covered, 21 revisions verified, three favorite changes. One of two final leaders correct. TW −78.26 to 3104.14. 165 searches left. See 2026-08-28/notes.md, appeals.py, fees.py, football.py, sydney.py, throws.py and cricket.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-29')`. After submitting run review_day.py --export then export_results.py with scores.json.

## August 29

83 active, 17 updates, all confirmed. Two of three favorites won. TW +7.18 to 3111.32, 147 searches remain. See 2026-08-29/notes.md, fees.py, football.py, throws.py and tennis.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-30')`. After submitting run review_day.py --export then export_results.py with scores.json.

## August 30

82 active, 15 updates confirmed. Replaced Tamaki with Koja and Cruz Azul with Inter Miami, both narrowly. Missed Barcelona for Jesus. TW −17.63 to 3093.69, 134 searches left. See 2026-08-30/notes.md, elections.py, football.py, fees.py, cricket.py and tennis.py. Load helpers via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-08-31')`. After submitting run review_day.py --export then export_results.py with scores.json.

## August 31

80 active, 19 revisions verified. Two of two favorites won, TW +66.80 to 3160.49. 112 searches left. See 2026-08-31/notes.md and models. Load data via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-01')`. After submitting run review_day.py --export then export_results.py with scores.json.

## September 1

79 active forecasts, 15 verified revisions. Enzo Fernández correct at close but TW −34.96 to 3125.53. 99 searches left. See 2026-09-01/notes.md and models. Load data via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-02')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-02

77 active, 12 revisions checked against daily receipts. Both top choices missed, cumulative TW +89.36 to 3214.89. 89 searches left. See 2026-09-02/notes.md, especially US Open results, Betis, England squad, Sarawak, and Wael Naouar. Load via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-03')`. After submitting, run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-03

77 active, 15 verified revisions, no resolutions. TW 3214.89. 81 searches left. See 2026-09-03/notes.md and explicit men's draw in tennis.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-04')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-04

73 active, 14 verified updates, 4 resolved, TW 3318.34. 73 capped searches remain for 26 days. See 2026-09-04/notes.md, tennis.py, women.py, football.py, f1.py and cricket.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-05')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-05

72 active, 16 verified updates, Texas resolved. Cumulative TW 3315.74. 67 date-capped searches left for 25 days. See 2026-09-05/notes.md and today's tennis.py, women.py, brussels.py, football.py and f1.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-06')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-06

69 active, 12 verified updates, 3 resolved. TW 3446.58. 62 searches left for 24 days. See 2026-09-06/notes.md and tennis.py, women.py, public.py and sport.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-07')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-07

69 active, 13 verified revisions, no resolutions. TW 3446.58. 55 searches for 23 days. See 2026-09-07/notes.md and today's tennis.py, women.py and budapest.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-08')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-08

67 active, 13 verified revisions, two resolutions. TW 3482.27 (+35.69). 49 searches for 22 days. See 2026-09-08/notes.md, tennis.py, cricket.py and elections.py. Prioritize results for the remaining late US Open matches. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-09')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-09

65 active, 14 verified revisions, two resolutions. TW 3600.99 (+118.72). 43 searches left for 21 days. See 2026-09-09/notes.md, tennis.py, sports.py and basketball.py. Prioritize US Open last QF and semifinal news, results from Asian Games basketball, then first day of Paris trial. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-10')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-10

63 active, 13 verified revisions, two resolutions. TW 3664.97 (+63.98). 37 searches for 20 days. See 2026-09-10/notes.md, tennis.py, events.py and basketball.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-11')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-11

60 active, 10 verified revisions, three resolutions. TW 3803.96 (+138.99). 33 searches for 19 days. See 2026-09-11/notes.md, sports.py and basketball.py. Prioritize Madrid qualifying, US Open men's prices, World Athletics and talks venue Saturday. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-12')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-12

56 active, 9 verified revisions, four resolutions. TW 3811.62 (+7.66). 29 searches left for 18 days. See 2026-09-12/notes.md and updates.py. Check Madrid and Budapest results for Baku and Asian Games updates, plus Korea vs Japan, Emmys and UEFA. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-13')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-13

49 active with full coverage, 13 verified revisions, seven resolutions. TW 4032.00 (+220.38). 26 searches left for 17 days. See 2026-09-13/notes.md, updates.py and basketball.py. Check athletics host award, basketball groups and quarterfinals, aid appeal and Nigeria. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-14')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-14

44 active with full coverage, 8 verified revisions, five resolutions all correct. TW 4364.23 (+332.23). 23 searches left for 16 days. See 2026-09-14/notes.md, updates.py and basketball.py. Watch Campeones Cup odds, Qatar Classic, NGO appeal, Saudi mediation and Nigeria. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-15')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-15

43 active with full coverage, 7 verified revisions, one resolution. TW 4370.36 (+6.13). 20 searches left for 15 days. See 2026-09-15/notes.md, updates.py and topics.py. Get Asian Games basketball scores and semifinal draw for 2026-09-14/basketball.py. Check Nigeria and Qatar Classic. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-16')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-16

40 active, 8 verified revisions, all three new results matched. TW 4553.86 (+183.50). 17 searches left for 14 days. See 2026-09-16/notes.md, updates.py and basketball.py. Check squash semifinals, Mbappé sponsor and Ireland squad Sep 17. Use 2026-09-15/topics.py for extra local article matches. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-17')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-17

39 active, 9 verified revisions. One new result, correct favorite. TW 4621.79 (+67.93). 15 searches left for Sep 18–30. See 2026-09-17/notes.md and updates.py. Check UFC 331 odds, Asian basketball semis and Berlin, then Copenhagen. Use 2026-09-16/basketball.py and 2026-09-15/topics.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-18')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-18

36 active, 9 verified revisions, 2 new favorites. Three resolved, TW 4605.53 (−16.26). 12 searches left across 12 days. See 2026-09-18/notes.md, updates.py and basketball.py. Prioritize Copenhagen women's half and Madrid derby news Sep 19. Use 2026-09-15/topics.py for extra local article matches. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-19')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-19

34 active. 7 verified revisions. Both UFC picks won, TW 4723.56 (+118.03). 10 searches left for 11 days. See 2026-09-19/notes.md for details and priorities. Check swimming, India ODI, and Hungary ahead of Sep 22, local archives first with scan_news.py and 2026-09-15/topics.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-20')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-20

29 active. 5 verified revisions. 3/5 favorites correct, TW 4852.46 (+128.90). 10 searches left for 10 days. See 2026-09-20/notes.md. Focus on Hungary tomorrow, 200 IM for 400 IM update, Tunisia, Artemis and football. Check local articles via scan_news.py and 2026-09-15/topics.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-21')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-21

27 active, 8 verified revisions. TW 4833.99 (−18.47). Vincent Brown formerly Vincent Bajinya, no credit under previous name, noted in results. 8 capped queries left for Sep 22–30. See 2026-09-21/notes.md for watch list. Use local articles first via scan_news.py and 2026-09-15/topics.py. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-22')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-22

26 active. 7 revisions verified. Top pick Hankó correct, TW 4843.63. 8 searches left. Use 2026-09-22/remaining.py and scan_news.py before searches. Tomorrow check Artemis, Portugal, Morocco, breaststroke and Asian football. See 2026-09-22/notes.md. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-23')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-23

23 active, 12 revisions verified, 3/3 latest top choices correct, TW 5077.65. 6 capped searches left. See 2026-09-23/notes.md. Use 2026-09-23/focus.py and scan_news.py for local reporting before searching. Tomorrow prioritize Morocco results, men's 100m heats, Baku, Berlin, Nations League and knockout draws. Load next date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-24')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-24

20 active, 11 revisions verified, 1/3 latest top choices correct, TW 5158.07. 5 capped searches left. See 2026-09-24/notes.md. Use 2026-09-23/focus.py and scan_news.py for local reporting before searching. Tomorrow prioritize Baku qualifying, DOSB vote prospects, Asian Games knockouts, Nations League openers and Morocco. Load date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-25')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-25

17 active, 10 revisions verified, 2/3 latest top choices correct, TW 5260.92. Two capped searches remain. See 2026-09-25/notes.md. Use 2026-09-25/focus.py and scan_news.py for local reporting before searching. Tomorrow prioritize squash finals, badminton timing, China football and remaining announcements. Load date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-26')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-26

12 active, 7 revisions verified, 5/5 latest favorites correct, TW 5541.21. One capped search left, reserve for Pike litigation as close to Sep 30 as practical. See 2026-09-26/notes.md. Use 2026-09-25/focus.py, scan_news.py and check duplicate titles on live articles. Load date via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-27')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-27

7 active, 3 revisions verified, 4/5 latest favorites correct, TW 5762.10. One capped search left, reserved for Pike near Sep 30. See 2026-09-27/notes.md. Use 2026-09-25/focus.py and scan_news.py. Load day via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-28')`. After submitting run `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` with that day's scores.json and changes.json.

## 2026-09-28

4 active, 3 revisions verified. TW 5950.23. All 3000 web searches used. Read local news only, look closely for court decisions on Pike, China vs Korea and the other semifinal. See 2026-09-28/notes.md, sources.json and updates.py. Use `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-29')`, review_day.py, scan_news.py and 2026-09-25/focus.py, then `python memory/review_day.py --export && python memory/export_results.py && python memory/check_exports.py` after scores.json and changes.json.

## 2026-09-29

2 active, both revisions verified, 250 resolved. TW 6054.82, skill 0.420. No web searches left. Both remaining questions due Sep 30. See 2026-09-29/notes.md, updates.py and focus.py. Load day via `await eval((await tools.exec_command({cmd:"cat memory/load_day.js"})).output)('2026-09-30')`. After scores.json and changes.json use review_day.py --export, export_results.py, calibration.py and check_exports.py.

## 2026-09-30

All 252 resolved. 251 questions forecast, 147 correct top choices, 58.3% market accuracy, 0.422 Brier skill and official 6108.00 TW. See 2026-09-30/notes.md and 2026-09-30/closeout.py for the full results audit. No submissions needed.
