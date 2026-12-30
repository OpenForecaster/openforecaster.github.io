# July 13 sports desk ledger

Evidence cutoff **2026-07-13 inclusive**. Used only MCP `search_news`/`submit_forecasts` and the local archive; no native web, age-only refresh, `next_day`, manual market/prediction edit, or cross-desk write. In particular, **no submission to q988210 or q163032**.

## Scope and result

- Read the July 13 plan, July 12 sports ledger, all exact `market.csv` criteria/statuses, and merged prediction lineage before researching.
- Literal scope reconciliation: July 12's 36-qid table contains forbidden q988210 and does not contain q981188/q617889. Removing q988210 and adding the two explicitly assigned questions gives **37 base questions**; adding q45561, q449245, q970163, q26225, q450664 and q875467 gives the **43-question initial scope**. The coordinator's late explicit assignment of q108618, q160265 and q770763 expands this to **46 active scoped qids**. All 46 were reviewed and remain active with blank ground truth.
- Exact criteria govern despite the earlier mistaken description: **q449245 is the men's javelin final and q970163 is men's javelin qualification**, not women's gymnastics. Whitlock's withdrawal bears only on q45561.
- Result: **12 material updates accepted, 34 forecasts deliberately retained, 17 targeted MCP searches, 12 accepted API calls, 0 failed calls, 0 duplicate sports writes, conflicts=none**.
- Manifest: `/agent/workspace/memory/accepted-2026-07-13-sports.json` contains only the 12 successful unique writes recorded here.

## New evidence and exact accepted updates

| qid | Accepted outcomes | Sum / residual | Timestamp-valid material finding |
|---|---|---:|---|
| **607314** | `{"Kyle Schwarber":0.2,"Yordan Alvarez":0.18,"Bobby Witt Jr.":0.095,"Mike Trout":0.09,"Juan Soto":0.1}` | .665 / .335 | July 13 [MLB](https://www.mlb.com/press-release/press-release-starting-lineups-pitchers-announced-for-2026-all-star-game-presented-by-mastercard), [CBS](https://www.cbssports.com/mlb/news/2026-mlb-all-star-game-starting-lineups/) and [AP](https://apnews.com/article/allstar-lineups-schwarber-74a7587e0816f04d4a1542d243318383) announced actual batting orders: Schwarber/Soto/Freeman 1–3 NL; Trout/Alvarez/Langeliers/Caminero/Witt 1–5 AL. Ohtani, Guerrero, Kurtz, Judge and Buxton remain out. July 13 [FantasyAlarm](https://www.fantasyalarm.com/articles/mlb/Predictions/2026-mlb-all-star-game-predictions-odds-rosters/192800) identifies Soto, Alvarez and Trout as ASG-MVP candidates and prices the NL around -135; Trout and Soto are therefore added without treating season-MVP odds as ASG-MVP odds. |
| **524604** | `{"Szymon Marciniak":0.2,"Slavko Vincic":0.065,"Espen Eskas":0.05,"Wilton Sampaio":0.045,"Danny Makkelie":0.03}` | .39 / .61 | July 13 [L'Equipe](https://www.lequipe.fr/Football/Actualites/Coupe-du-monde-terminee-pour-francois-letexier-et-clement-turpin-jerome-brisard-reste-disponible-au-var/1704012) says Turpin/Letexier and officials of the four surviving national teams can no longer officiate on-field and lists the retained pool; this removes Oliver/Turpin/Letexier from the named field. July 13 [Punch/FIFA appointment report](https://punchng.com/world-cup-fifa-appoints-match-officials-for-france-spain-semi-final/) confirms **Ivan Barton for France–Spain, not the final**. [The VAR Verdict](https://thevarverdict.com/fifa-world-cup-final-referee-pool/) gives a partially different unofficial pool including Makkelie, so Makkelie is retained at lower weight and the broad residual covers him, Kovacs, Mariani and other live officials. **No FIFA final appointment has occurred.** |
| **32938** | `{"Rory McIlroy":0.12,"Matt Fitzpatrick":0.075,"Scottie Scheffler":0.065,"Tommy Fleetwood":0.045,"Jon Rahm":0.04}` | .345 / .655 | July 13 [PGA Tour odds](https://www.pgatour.com/article/news/betting-dfs/2026/07/13/odds-outlook-the-british-open-2026-royal-birkdale-odds-betting-fantasy-picks-bets-advice) lists Scheffler +750 after a Scottish Open missed cut, McIlroy +800, Fitzpatrick +1500, Fleetwood +1800 and Rahm +2200. July 13 [CBS](https://www.cbssports.com/golf/news/who-will-win-2026-open-scottie-scheffler-rory-mcilroy-england/) notes McIlroy shared the Scottish lead after both 18 and 36 holes; this is directly relevant to the R2 gate. [BBC tee times](https://www.bbc.com/sport/golf/articles/cy73r483knvo) and [PGA weather](https://www.pgatour.com/article/news/latest/2026/07/13/2026-british-open-championship-weather-forecast-outlook-royal-birkdale-england-wind-rain) show the actual waves and generally moderate conditions. Fitzpatrick enters; Tom Kim remains live in residual. Outright odds were not copied as R2 probabilities. |
| **981188** | `{"Cleveland Cavaliers":0.46,"Miami Heat":0.19,"Philadelphia 76ers":0.095,"Golden State Warriors":0.205,"Minnesota Timberwolves":0.03}` | .98 / .02 | July 13 [Delaware News Journal](https://www.delawareonline.com/story/sports/nba/76ers/2026/07/13/where-is-lebron-james-going-to-play-next-year-lebron-james-next-team-odds-76ers-lebron-james-rumors/90899254007/) recorded Kalshi Cleveland/GSW/Miami/Philly/Minnesota 46/21/20/8/4 and Polymarket 46/20/18/11/2. July 13 [Shams report via Bleacher Report](https://bleacherreport.com/articles/25454630-latest-lebron-james-rumors-decision-timeline-leading-suitors-more-amid-nba-free-agency) says the information is largely in and a decision is near; [ESPN/Slater report](https://heavy.com/sports/nba/philadelphia-76ers/76ers-bad-news-lebron-james-race/) says Warriors decision-makers view Cleveland as most likely. This materially raises GSW from the stale .075 but is not an accomplished choice. |
| **26225** | `{"Arsenal":0.59,"Chelsea":0.12,"Manchester United":0.085,"Bayern Munich":0.075,"Paris Saint-Germain":0.03}` | .90 / .10 | July 13 [Romano report](https://www.football365.com/news/arsenal-aston-villa-morgan-rogers-transfer-fee-fabrizio-romano-update) says Arsenal's contract/salary/personal-terms work with Rogers is advanced, while Villa wants £130m and club-to-club negotiation remains. [Standard Sport](https://www.standard.co.uk/sport/football/man-utd-transfer-news-tielemans-rogers-arsenal-b1289788.html) says Arsenal's first bid is still expected. This strengthens Arsenal conditionally but is **not a completed transfer**. |
| **875467** | `{"Elliot Anderson":0.9,"Morgan Rogers":0.055,"Julián Álvarez":0.018,"Sandro Tonali":0.008,"Jeremy Jacquet":0.004}` | .985 / .015 | Anderson remains the strong leader based on the documented completed £116m City move. Rogers is added only at small probability for a possible later £130m-scale arsenal transaction: current reports contain a valuation and advanced player terms, not an accepted fee or signing. July 13 [BBC](https://www.bbc.com/sport/football/articles/cn07dpgkj4eo) confirms Andrey Santos at £48m, below Anderson, and Tielemans only in advanced talks; neither displaces Anderson. |
| **45561** | `{"England":0.55,"Canada":0.27,"Australia":0.1,"Scotland":0.045,"Cyprus":0.02}` | .985 / .015 | July 13 [BBC](https://www.bbc.com/sport/gymnastics/articles/cm2jljwnz1lo), Reuters and PA confirm Max Whitlock withdrew with a training hand injury and cannot recover for Glasgow. He explicitly intended to contribute to Team England, so England is reduced while remaining favorite. July 3 [Gymnastics Canada](https://gymcan.org/gymnastics-canada-team-named-for-2026-commonwealth-games-10-athletes-chosen-to-represent-canada/) names the Dolci/Cournoyer team that won 2026 Pan American team gold, supporting Canada as the main beneficiary. No replacement or result was invented. |
| **449245** | `{"Rumesh Tharanga Pathirage":0.31,"Arshad Nadeem":0.23,"Neeraj Chopra":0.21,"Anderson Peters":0.15,"Keshorn Walcott":0.08}` | .98 / .02 | July 13 [India Today/PTI](https://www.indiatoday.in/sports/athletics/story/neeraj-chopra-vs-arshad-nadeem-commonwealth-games-2026-glasgow-javelin-final-2947112-2026-07-13) confirms Nadeem's participation and title-defense preparations. July 13 [Shillong Times/PTI](https://theshillongtimes.com/2026/07/13/neeraj-gears-up-for-cwg-in-switzerland/) says Chopra trains in Switzerland, likely goes directly to Glasgow, and has said he is not yet back to his prior body condition. Pathirage's 92.62m Rome/88.68m Doha form keeps him first. Applies to the **men's final**, with a genuine open-field residual. |
| **970163** | `{"Rumesh Tharanga Pathirage":0.31,"Arshad Nadeem":0.23,"Neeraj Chopra":0.21,"Anderson Peters":0.15,"Keshorn Walcott":0.08}` | .98 / .02 | Same participation/fitness evidence applies to the distinct **July 30 men's qualification** gate. No qualification throw has occurred and no final result is assumed. |

### Initial nine literal accepted API responses, in submission order

```json
{"result":"Prediction recorded for question 607314: {'Kyle Schwarber': 0.2, 'Yordan Alvarez': 0.18, 'Bobby Witt Jr.': 0.095, 'Mike Trout': 0.09, 'Juan Soto': 0.1}"}
{"result":"Prediction recorded for question 524604: {'Szymon Marciniak': 0.2, 'Slavko Vincic': 0.065, 'Espen Eskas': 0.05, 'Wilton Sampaio': 0.045, 'Danny Makkelie': 0.03}"}
{"result":"Prediction recorded for question 32938: {'Rory McIlroy': 0.12, 'Matt Fitzpatrick': 0.075, 'Scottie Scheffler': 0.065, 'Tommy Fleetwood': 0.045, 'Jon Rahm': 0.04}"}
{"result":"Prediction recorded for question 981188: {'Cleveland Cavaliers': 0.46, 'Miami Heat': 0.19, 'Philadelphia 76ers': 0.095, 'Golden State Warriors': 0.205, 'Minnesota Timberwolves': 0.03}"}
{"result":"Prediction recorded for question 26225: {'Arsenal': 0.59, 'Chelsea': 0.12, 'Manchester United': 0.085, 'Bayern Munich': 0.075, 'Paris Saint-Germain': 0.03}"}
{"result":"Prediction recorded for question 875467: {'Elliot Anderson': 0.9, 'Morgan Rogers': 0.055, 'Julián Álvarez': 0.018, 'Sandro Tonali': 0.008, 'Jeremy Jacquet': 0.004}"}
{"result":"Prediction recorded for question 45561: {'England': 0.55, 'Canada': 0.27, 'Australia': 0.1, 'Scotland': 0.045, 'Cyprus': 0.02}"}
{"result":"Prediction recorded for question 449245: {'Rumesh Tharanga Pathirage': 0.31, 'Arshad Nadeem': 0.23, 'Neeraj Chopra': 0.21, 'Anderson Peters': 0.15, 'Keshorn Walcott': 0.08}"}
{"result":"Prediction recorded for question 970163: {'Rumesh Tharanga Pathirage': 0.31, 'Arshad Nadeem': 0.23, 'Neeraj Chopra': 0.21, 'Anderson Peters': 0.15, 'Keshorn Walcott': 0.08}"}
```

Failed submission responses: **none**.

## Late-scope transfer review: q108618, q160265, q770763

The coordinator explicitly added these three after the initial close. They were **not** in the original 43-qid scope. Exact criteria/titles are respectively Bruno Guimarães's permanent destination, Ollie Watkins's completed destination, and Ezri Konsa's permanent destination. The completed Andrey Santos signing and advanced Youri Tielemans negotiations are transfer-market context only: they do **not** complete any of these players' moves. All three late-scope questions were checked against `market.csv` and latest lineage before these new material updates. None was treated as an accomplished signing. There are **zero late-scope no-ops**.

| qid | Accepted outcomes | Sum / residual | Timestamp-valid material finding |
|---|---|---:|---|
| **108618** | `{"Arsenal":0.25,"Manchester City":0.22,"Manchester United":0.14,"Paris Saint-Germain":0.14,"Real Madrid":0.1}` | .85 / .15 | July 13 [FootballTransfers](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/arsenal-transfer-news-bruno-guimaraes-amanda-staveley-newcastle) and [Football365/Telegraph reporting](https://www.football365.com/news/arsenal-newcastle-united-bruno-guimaraes-transfer-latest) say Arsenal has had no direct club-to-club contact and was misled over a roughly £50m price; Newcastle wants around £90m–£100m and calls the captain not for sale. [Chronicle Live](https://www.chroniclelive.co.uk/sport/football/transfer-news/newcastle-slam-nonsense-talk-bruno-34281991) likewise says there has been no approach. Guimarães wants Arsenal and has reportedly aligned personal terms, so Arsenal remains first, but the .40 prior falls materially to .25. This is a stalled negotiated move, not a completed transfer. |
| **160265** | `{"Fenerbahce":0.16,"Manchester United":0.26,"Newcastle United":0.21,"AC Milan":0.19,"Arsenal":0.07}` | .89 / .11 | July 8 [TeamTalk/Sabah reporting](https://www.teamtalk.com/aston-villa/aston-villa-star-agreement-join-euro-giants-77m-double-deal-nears) reports a three-year player agreement with Fenerbahçe but a club-fee gap: Villa wants €35m versus Fenerbahçe's €25m preference. July 9 [Inside Futbol/Sercan Hamzaoğlu](https://insidefutbol.com/2026/07/09/huge-amount-of-money-clubs-move-for-aston-villa-star-isnt-progressing/719415/) says the move is not progressing, Villa is reluctant to lose a difficult-to-replace striker, and salary is another obstacle. July 13 [Give Me Sport/Sky Sports](https://www.givemesport.com/aston-villa-enquiry-quinones-transfer-watkins-replacement/) describes only a prospective Watkins replacement inquiry and any exit after the World Cup. Fenerbahçe therefore enters at a moderate .16 rather than being treated as a completed or inevitable move; Chelsea moves into the open-field residual. |
| **770763** | `{"Manchester City":0.34,"Liverpool":0.28,"Arsenal":0.1,"Chelsea":0.075,"Tottenham Hotspur":0.075}` | .87 / .13 | July 3 [ESPN/Daily Mail reporting](https://www.espn.in/football/story/_/id/49255968/transfer-rumors-news-arsenal-eye-double-villa-deal-rogers-konsa) identifies Arsenal as a new suitor at a hoped-for £35m, explicitly with no talks yet and a higher Villa valuation. July 10 [FootballTransfers](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/arsenal-transfer-news-ezri-konsa-morgan-rogers-aston-villa-england-world-cup-summer-2026) puts Villa's valuation near €70m and says Arsenal's competing Rogers/Guimarães/Barcola ambitions make a deal unlikely without a Ben White sale. Arsenal consequently enters at only .10, while Manchester United moves into the broader residual; no accepted fee or completed Konsa transfer is claimed. |

### Three additional literal accepted API responses, in submission order

```json
{"result":"Prediction recorded for question 108618: {'Arsenal': 0.25, 'Manchester City': 0.22, 'Manchester United': 0.14, 'Paris Saint-Germain': 0.14, 'Real Madrid': 0.1}"}
{"result":"Prediction recorded for question 160265: {'Fenerbahce': 0.16, 'Manchester United': 0.26, 'Newcastle United': 0.21, 'AC Milan': 0.19, 'Arsenal': 0.07}"}
{"result":"Prediction recorded for question 770763: {'Manchester City': 0.34, 'Liverpool': 0.28, 'Arsenal': 0.1, 'Chelsea': 0.075, 'Tottenham Hotspur': 0.075}"}
```

Late-scope failed responses: **none**. The original nine were not resubmitted.

## Exact retained distributions (34 deliberate no-ops)

| qid | Retained latest outcomes | Material review / why unchanged |
|---|---|---|
| **935518** | `{"France":0.58,"Spain":0.42}` | July 13 [Football365](https://www.football365.com/match-preview/france-v-spain-prediction-preview) To Qualify prices 7/10 and 7/5 normalize to about 58.5/41.5. Kone/Tchouameni/Saliba/Upamecano reports vary between doubtful and expected available; [Al Jazeera](https://www.aljazeera.com/sports/2026/7/13/france-spain-world-cup-semifinal-mbappe-yamal-predictions-kickoff) gives predicted XIs, not confirmed lineups. No final XI or played result; current price already fits. |
| **439898** | `{"Argentina":0.475,"England":0.525}` | July 13 [Opta](https://theanalyst.com/articles/england-vs-argentina-prediction-world-cup-2026-match-preview) gives England 52.9%/Argentina 47.1% to advance, essentially the current values. Rice/Henderson/right-back questions are already reflected; no actual semifinal occurred. |
| **241292** | `{"France":0.36,"Spain":0.22,"Argentina":0.2,"England":0.22}` | Exhaustive surviving-team title field remains coherent with retained semifinal probabilities; no new played match. |
| **592683** | `{"Spain":0.29,"Argentina":0.26,"England":0.24,"France":0.21}` | Coherent semifinal-loss and balanced-playoff approximation: Spain .58/2, Argentina .525/2, England .475/2, France .42/2, lightly rounded. No semifinal losers are yet known. |
| **201629** | `{"Kylian Mbappe":0.545,"Lionel Messi":0.35,"Harry Kane":0.045,"Jude Bellingham":0.035,"Ousmane Dembele":0.015}` | Eight-goal leaderboard and assists tiebreak were not changed by previews; no new match/goal. Residual .01. |
| **581542** | `{"Kylian Mbappe":0.32,"Lionel Messi":0.32,"Ousmane Dembele":0.115,"Erling Haaland":0.02,"Jude Bellingham":0.12}` | July 13 commentary/power rankings add no new tournament performance. Residual .105. |
| **24813** | `{"Tim Merlier":0.325,"Olav Kooij":0.195,"Biniam Girmay":0.1,"Jasper Philipsen":0.13,"Mads Pedersen":0.075}` | July 13 was the first rest day, not stage 11. [Cyclist](https://www.cyclist.co.uk/in-depth/winners-losers-first-week-tour-de-france-2026) recaps known Merlier/Kooij/Philipsen form without a new target-stage event or material sprinter withdrawal. Residual .175. |
| **617889** | `{"Inter Miami":0.57,"Avaí":0.075,"Ceará":0.065,"Atlético Goianiense":0.05,"Sport Recife":0.025}` | July 12 [MLS Multiplex](https://mlsmultiplex.com/how-inter-miami-could-line-up-if-vozinha-completes-surprise-mls-move-this-summer-01kxc287vtc7) says virtually complete/final details only; no official signing. Criteria expressly exclude negotiations, so no accomplished move or stronger update. Residual .215. |
| **450664** | `{"Juventus":0.82,"Inter Milan":0.07,"Manchester United":0.05,"Atletico Madrid":0.03}` | July 12 [Tuttomercatoweb](https://www.tuttomercatoweb.com/serie-a/fiorentina-oulai-traore-genoa-bellingham-top-news-13-2252876) supports existing Juventus-first status: draft three-year personal agreement but Villa fee unresolved. BBC's July 3 account also says no agreement. Not a completed permanent transfer. Residual .03. |
| **653425** | `{"Noah Lyles":0.35,"Letsile Tebogo":0.31,"Kenneth Bednarek":0.215,"Bryan Levell":0.09}` | No official target 200m result/selection/withdrawal. Residual .035. |
| **891014** | `{"Alexander Zverev":0.09,"Ben Shelton":0.04,"Carlos Alcaraz":0.23,"Jannik Sinner":0.555,"Novak Djokovic":0.04}` | No US Open result/draw or new clearance. Zverev completed Wimbledon despite describing a knee overextension; no prognosis or hard-court withdrawal. Residual .045. |
| **277746** | `{"Alexander Zverev":0.12,"Ben Shelton":0.07,"Carlos Alcaraz":0.05,"Jannik Sinner":0.22,"João Fonseca":0.09}` | No Cincinnati draw or Djokovic completed-match loss; conditional void case not synthesized. Residual .45. |
| **372528** | `{"Jannik Sinner":0.565,"Carlos Alcaraz":0.12,"Alexander Zverev":0.195,"Novak Djokovic":0.045}` | No Cincinnati draw/result; July 12/13 Zverev interview is not a Cincinnati availability change. Residual .075. |
| **418046** | `{"Jannik Sinner":0.25,"Carlos Alcaraz":0.11,"Alexander Zverev":0.14,"Taylor Fritz":0.095,"Ben Shelton":0.065}` | No Medvedev completed Cincinnati loss/draw; walkover would not qualify. Residual .34. |
| **354508** | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No official Silesia women's 100m result/field change. Residual .04. |
| **805635** | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}` | No completed Skubal trade/acquiring club; conditional no-trade remains void. Residual .07. |
| **920782** | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No completed target second Test. Unrelated India–England women's Test reporting ignored. |
| **179451** | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | No first West Indies five-for in the exact Tarouba Test. |
| **971366** | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No completed Pakistan first innings in the target third Test. Residual .055. |
| **556116** | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | No Belgian GP/post-race standings yet. Residual .005. |
| **668636** | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No Italian GP own-event trigger. |
| **447470** | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No Azerbaijan GP own-event trigger. |
| **594916** | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No Hungarian main-race trigger. |
| **48458** | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No Spanish GP own-event trigger. Residual .05. |
| **475441** | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungarian FP3 has not happened; other sessions cannot settle it. |
| **669987** | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No Dutch GP main-race trigger. Residual .05. |
| **674079** | `{"Dricus du Plessis":0.75,"Kamaru Usman":0.25}` | No July 18 official middleweight main-event result. |
| **906651** | `{"Hicham El Guerrouj":0.88,"Josh Kerr":0.07,"Jakob Ingebrigtsen":0.02,"Yared Nuguse":0.01,"Cole Hocker":0.01}` | No London target-mile result; unrelated athletics mentions ignored. Residual .01. |
| **131869** | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | Zimbabwe series begins July 23; current India–England reports are not the first series fifty. Residual .07. |
| **443143** | `{"Marta Kostyuk":0.29,"Leylah Fernandez":0.18,"Victoria Mboko":0.14,"Emma Raducanu":0.13,"Iva Jovic":0.12}` | No DC draw/result or new player availability evidence. Residual .14. |
| **608158** | `{"Aryna Sabalenka":0.3,"Elena Rybakina":0.2,"Mirra Andreeva":0.17,"Iga Swiatek":0.16,"Linda Noskova":0.1}` | Wimbledon recaps do not create a new hard-court result; July 11 Noskova update already incorporated. Residual .07. |
| **260735** | `{"Aryna Sabalenka":0.3,"Elena Rybakina":0.25,"Mirra Andreeva":0.16,"Iga Swiatek":0.14,"Linda Noskova":0.09}` | Separate Cincinnati weighting remains; no draw or completed own-event match. Residual .06. |
| **855662** | `{"Cincinnati Open":0.65,"US Open":0.18,"Mubadala Citi DC Open":0.01,"Mifel Tennis Open, Los Cabos":0.005}` | No new Alcaraz public comeback-plan confirmation; Zverev articles do not change it. Residual .155. |
| **259947** | `{"Marc Marquez":0.275,"Jorge Martin":0.2,"Marco Bezzecchi":0.14,"Ai Ogura":0.15,"Raul Fernandez":0.08}` | No new British GP own-event result or Bezzecchi prognosis beyond July 12. Residual .155. |

## Search ledger

Exactly **17 targeted MCP searches**, all `max_results=10`, all `to_date=2026-07-13`:

1. Actual MLB ASG lineups/rosters/injury replacements/MVP context.
2. France–Spain team news, predicted XIs and odds.
3. FIFA final-referee appointment and retained referee pool.
4. Tour rest-day/stage-11 sprinter status.
5. Whitlock withdrawal and England/Canada gymnastics implications.
6. Rogers/Martinez/Tielemans Aston Villa transfer cluster.
7. LeBron decision and current suitors.
8. Vozinha negotiations versus signing.
9. Direct MLB ASG-MVP candidate/odds check (zero-volume/nonsensical Polymarket prices not used).
10. Argentina–England lineups/injuries and advancement prices.
11. Commonwealth men's javelin entries, form and fitness.
12. Open tee waves, weather, R1/R2 form and current golf prices.
13. Direct Emiliano Martinez/Juventus negotiation check.
14. Late-scope Santos/Tielemans context combined with Guimarães, Watkins and Konsa.
15. Direct July 13 Guimarães–Arsenal/Newcastle contact and price check.
16. Direct Watkins/Konsa suitors, negotiations and Villa replacement reports.
17. Direct Watkins–Fenerbahçe agreement, competing suitors and stalled-progress check.

Local archive use was supplementary and is not included in the MCP count. The July 13 archive parse had **2,719 valid rows**, **2,647 eligible** through today and 72 future-metadata exclusions. No forced empty-evidence write was made.

## Close verification

- Re-read `market.csv`: **46/46 scoped qids active**, blank ground truth.
- `/agent/predictions/2026-07-13.json` was generated by the tools and contains **12/12 exact sports manifest matches**, one current write per qid. The original nine were not resubmitted; each of q108618, q160265 and q770763 has exactly one accepted write matching its literal response above. No q988210/q163032 record appears in this sports manifest.
- Every submission has exactly one active numeric qid, 1–5 genuine outcomes, finite nonnegative values and sum <=1. Open fields retain explicit residual probability.
- Actual generated prediction files and `market.csv` were not manually edited. Cross-desk **conflicts=none**.
