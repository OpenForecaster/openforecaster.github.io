# Sports research delta — 2026-07-06

## Scope, method and forecast convention

- **Evidence cutoff: 2026-07-06.** Parent validation corrected the evidence-corpus accounting: the initial raw count of 32,937 included **901 future-published or undated metadata records**, leaving **32,036 eligible articles** dated on or before July 6. Every local query used `search_articles.py` with explicit July 6 `--from-date` and `--to-date` bounds; MCP news searches were capped at July 6 as well. Visible article publication/update dates were checked rather than accepting an index date blindly: July 7-visible syndicated Wimbledon pages and later live updates were not used to manufacture a July 6 result. No future-dated content was used for this delta. The search tool now defaults to the current feed-date ceiling and rejects later bounds. No native web access was used.
- **Research only.** No forecast was submitted, `next_day` was not called, `market.csv` and the submission registry were not edited, no registry was merged, and no older research file was changed.
- **Baseline:** `memory/submissions_2026-07-06.json`, cross-checked against the active rows and literal criteria in `market.csv`: **244 active questions overall** and **138 active original sports questions**. Eight overall resolved qids, including q258607 (Australia), q799550 (unlisted Beth Mooney) and q747581 (Charles Leclerc), are excluded from this delta without retroactive changes.
- Probabilities are **absolute**, not automatically normalized across an arbitrary top five. A displayed set is called exhaustive only when every eligible answer is named. Residual probability is assigned only to legitimate live candidates (or a draw/no-transfer path where the criteria permit), never to an eliminated player or team.
- Completed reports and official decisions were distinguished from previews, team news, odds, live pages and interrupted matches. The five-name cap does not itself eliminate an omitted candidate. Search shortfalls were not treated as proof that an event or announcement does not exist.

## Material updates

### q241292 — Men's World Cup champion

| Outcome | July 6 baseline | Update |
|---|---:|---:|
| France | 0.300 | **0.270** |
| Argentina | 0.180 | **0.180** |
| Spain | 0.165 | **0.200** |
| England | 0.110 | **0.150** |
| Norway | residual | **0.075** |
| Portugal | 0.095 | **eliminated** |

[FIFA's completed match report, July 6](https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/mexico-england-match-report-highlights) records England's 3-2 win over Mexico, Bellingham's brace, Kane's penalty and England's quarterfinal against Norway. [AP, July 6](https://apnews.com/article/world-cup-portugal-spain-score-38ab465c7d5734bb504d3e44292d5a6a) records Mikel Merino's 90+1 winner in Spain's 1-0 defeat of Portugal. Mexico and Portugal are therefore eliminated rather than hidden in residual probability.

Argentina is unchanged because [Argentina–Egypt is explicitly scheduled for Tuesday July 7 at 16:00 GMT](https://www.aljazeera.com/news/2026/7/6/argentina-vs-egypt-fifa-world-cup-last-16-messi-salah-prediction-kickoff-news). Spain gains after reaching the quarterfinal; England gains but retains a difficult Norway fixture and squad absences. France is reduced as part of the joint-semifinal repair below, not because France played a new match.

The displayed sum is **0.875**. The **0.125 residual contains only Morocco, USA, Belgium, Switzerland, Colombia and Egypt**. Together with the five named countries, those are the full set of 11 live champion candidates. Portugal, Mexico, Brazil and earlier eliminated teams have no residual share.

### q935518 — First World Cup semifinal winner (Dallas, July 14)

| Outcome | Baseline | Update |
|---|---:|---:|
| France | 0.230 | **0.370** |
| Spain | 0.195 | **0.350** |
| Morocco | 0.090 | **0.125** |
| United States | 0.045 | **0.070** |
| Belgium | residual | **0.085** |
| Portugal | 0.065 | **eliminated** |

Spain's completed result makes the first-semifinal feeder structure exactly:

- Boston quarterfinal: **France–Morocco**.
- Los Angeles quarterfinal: **Spain versus USA or Belgium**.

[Infobae's July 6 bracket report](https://www.infobae.com/deportes/2026/07/06/tras-el-triunfo-de-espana-sobre-portugal-asi-quedo-el-cuadro-de-cuartos-de-final-del-mundial-la-agenda-completa/) lays out those pairings after Spain's win. Thus **France, Morocco, Spain, USA and Belgium are the only five teams able to win the Dallas semifinal**, so this update is exhaustive and sums exactly to **1.000**.

USA–Belgium is not treated as completed. [USA Today's July 6 quarterfinal guide](https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/06/usa-belgium-winner-world-cup-quarterfinal/90798938007/) still describes the match as upcoming, and live/lineup coverage establishes only Balogun's availability, not a winner. Both countries remain legitimate outcomes.

### q439898 — Atlanta World Cup semifinal winner

| Outcome | Baseline | Update |
|---|---:|---:|
| Argentina | 0.170 | **0.270** |
| England | 0.160 | **0.270** |
| Norway | 0.180 | **0.190** |
| Switzerland | 0.100 | **0.110** |
| Colombia | 0.090 | **0.120** |
| Egypt | residual | **0.040 residual** |

FIFA's England result establishes **England–Norway in Miami**; its winner plays the Kansas City winner in Atlanta. [UPI, July 6](https://www.upi.com/Sports_News/Soccer/2026/07/06/mexico-Jordan-Henderson-injures-wrist-World-Cup/3371783336758/) confirms Quansah's suspension, Henderson's injury and the Atlanta route. Argentina–Egypt remains a July 7 fixture, and Switzerland–Colombia has not been converted into a result here.

The five displayed probabilities sum to **0.960**; the exact **0.040 residual is Egypt**. The Kansas City bounds below ensure that none of these semifinal-win probabilities exceeds its country's probability of even reaching the semifinal.

### Required World Cup joint-coherence audit

The previous values contained three explicit inconsistencies: France champion **0.30 > 0.23** for winning its applicable semifinal, Portugal champion **0.095 > 0.065**, and Argentina champion **0.18 > 0.17** for Atlanta. Eliminating Portugal alone does not repair France or Argentina. The revised q241292/q935518/q439898 sets above address all three.

The champion-to-semifinal constraints are now:

| Live champion candidate | Applicable semifinal | Champion probability | Semifinal-win probability | Pass |
|---|---|---:|---:|---|
| France | Dallas | 0.270 | 0.370 | yes |
| Spain | Dallas | 0.200 | 0.350 | yes |
| Morocco | Dallas | 0.040 residual allocation | at most 0.125 | yes |
| USA | Dallas | 0.015 residual allocation | at most 0.070 | yes |
| Belgium | Dallas | 0.025 residual allocation | at most 0.085 | yes |
| Argentina | Atlanta | 0.180 | 0.270 | yes |
| England | Atlanta | 0.150 | 0.270 | yes |
| Norway | Atlanta | 0.075 | 0.190 | yes |
| Switzerland | Atlanta | 0.015 residual allocation | at most 0.110 | yes |
| Colombia | Atlanta | 0.022 residual allocation | at most 0.120 | yes |
| Egypt | Atlanta | 0.008 residual allocation | at most 0.040 | yes |

For this audit only, the q241292 residual is internally split into **Morocco 0.040, USA 0.015, Belgium 0.025, Switzerland 0.015, Colombia 0.022 and Egypt 0.008**. Those six allocations sum exactly to **0.125** and keep every omitted champion below its semifinal ceiling. They document the open-ended residual; they are not extra JSON outcomes or nonexistent match probabilities.

The established quarterfinal conditions also bound semifinal winners:

| Route | Relevant QF-winner forecast | Semifinal-winner forecast | Pass |
|---|---:|---:|---|
| France via Boston (q199448) | 0.610 | 0.370 | yes |
| Morocco via Boston (q199448) | 0.390 | 0.125 | yes |
| Argentina via Kansas City (q457239) | 0.480 | 0.270 | yes |
| Switzerland via Kansas City (q457239) | 0.200 | 0.110 | yes |
| Colombia via Kansas City (q457239) | 0.240 | 0.120 | yes |
| Egypt via Kansas City (q457239) | 0.080 | 0.040 | yes |

These are absolute unconditional probabilities. They avoid both forms of impossible bracket accounting: champion probability cannot exceed semifinal-win probability, and semifinal-win probability cannot exceed the probability of winning the required quarterfinal.

### q592683 — World Cup third-place playoff winner

| Outcome | Baseline | Update |
|---|---:|---:|
| France | 0.050 | **0.075** |
| Argentina | 0.055 | **0.055** |
| Spain | 0.050 | **0.070** |
| England | 0.045 | **0.075** |
| Norway | residual | **0.065** |

The completed England and Spain results change their routes to a possible semifinal loss followed by the third-place match, so their probabilities rise modestly; Norway enters on the confirmed Miami route. Argentina is unchanged because its next match is unplayed.

**No semifinal loser or third-place participant is known.** This is a modest route update, not a fabricated matchup. The displayed sum is **0.340**, with the **0.660 residual restricted to Morocco, USA, Belgium, Switzerland, Colombia and Egypt**. Portugal, Mexico and Brazil cannot win this match.

### q201629 — World Cup Golden Boot

| Outcome | Baseline | Update |
|---|---:|---:|
| Kylian Mbappe | 0.285 | **0.260** |
| Lionel Messi | 0.280 | **0.265** |
| Harry Kane | 0.110 | **0.180** |
| Erling Haaland | 0.260 | **0.240** |
| Mikel Oyarzabal | 0.050 | **0.035** |

[Al Jazeera's July 6 scoring table](https://www.aljazeera.com/sports/2026/7/6/who-is-leading-the-race-for-the-fifa-world-cup-2026-golden-boot-award) lists **Mbappe, Messi and Haaland on seven goals**, with Mbappe leading the tiebreak through two assists, and **Kane on six**. FIFA's England report confirms Kane's penalty was his sixth and Bellingham's brace took him to four. Spain's winner came from Merino, leaving Oyarzabal on four despite his team's advancement.

Kane therefore gains materially; the three leaders compress modestly because the gap behind them narrowed. Oyarzabal declines but remains live. The **0.020 residual** belongs to other live scorers including Dembele and Bellingham, not to eliminated Portugal/Mexico/Brazil players. No award winner or final tiebreak is assumed.

### q581542 — World Cup Golden Ball

| Outcome | Baseline | Update |
|---|---:|---:|
| Kylian Mbappe | 0.255 | **0.280** |
| Lionel Messi | 0.225 | **0.220** |
| Jude Bellingham | residual | **0.100** |
| Harry Kane | 0.125 | **0.120** |
| Erling Haaland | 0.115 | **0.110** |
| Michael Olise | 0.125 | omitted, **still live** |

FIFA names Bellingham player of the match after his two goals in 98 seconds and England's advancement. [Oddschecker, July 6](https://www.oddschecker.com/insight/football/20260706-world-cup-2026-jude-bellingham-golden-ball-odds-slashed) reports his Golden Ball price shortened from 30/1 to 10/1, with Mbappe still favourite and Messi next. That supports adding Bellingham as a meaningful tournament-wide candidate without treating one match as the award result.

Olise is omitted solely under the five-name cap after Bellingham's rise; he remains live with France. Yamal and other eligible live players also remain. The **0.170 residual** includes Olise, Yamal and other live candidates, but no eliminated Portugal, Mexico or Brazil player.

### q846335 — Wimbledon women's champion

| Outcome | Baseline | Update |
|---|---:|---:|
| Naomi Osaka | 0.130 | **0.260** |
| Jessica Pegula | 0.105 | **0.175** |
| Karolina Muchova | 0.090 | **0.115** |
| Coco Gauff | 0.150 | **0.085** |
| Linda Noskova | 0.080 | **0.095** |
| Madison Keys | omitted, live yesterday | **eliminated** |
| Paolini / Kostyuk / Mertens | residual | **0.270 residual** |

[ESPN's completed-results roundup, July 6](https://www.espn.com/tennis/story/_/id/49287563/2026-wimbledon-day-8-women-results-roundup-monday-july-6) verifies all four remaining fourth-round results:

- Noskova beat Keys **6-4, 7-6(2)**.
- Mertens beat Bouzkova **6-4, 6-4**.
- Paolini beat Eala **6-4, 4-6, 6-3**.
- Kostyuk beat Krueger **6-4, 6-4**.

The quarterfinals are Gauff–Pegula, Osaka–Muchova, Noskova–Mertens and Paolini–Kostyuk. Keys, Bouzkova, Eala and Krueger are eliminated; Sabalenka and Krejcikova were already eliminated July 5.

A [July 6 CBS quarterfinal pricing report](https://www.cbssports.com/betting/news/2026-wimbledon-odds-picks-all-usa-womens-quarterfinal-tuesday-with-jessica-pegula-vs-coco-gauff/) lists **Osaka +240, Pegula +400, Muchova +650 and Gauff +1000**. This independently exposes the prior display's incorrect Gauff-over-Osaka/Pegula calibration. The update therefore makes Osaka favourite rather than merely redistributing Keys' old probability. The displayed sum is **0.730**, and the **0.270 residual contains exactly Paolini, Kostyuk and Mertens**. No quarterfinal result is assumed.

### q742225 — Wimbledon men's champion

| Outcome | Baseline | Update |
|---|---:|---:|
| Jannik Sinner | 0.635 | **0.600** |
| Novak Djokovic | 0.160 | **0.155** |
| Alexander Zverev | 0.090 | **0.085** |
| Felix Auger-Aliassime | 0.060 | **0.055** |
| Taylor Fritz | 0.045 | **0.055** |
| Cobolli / Fery / Struff / Lehecka | residual | **0.050 residual** |

Three bottom-half fourth-round results are verified within July 6:

- [CBS, July 6](https://www.cbssports.com/tennis/news/wimbledon-2026-results-taylor-fritz-alexander-bublik-quarterfinals/): Fritz beat Bublik **7-6(1), 6-4, 6-4**, serving 20 aces.
- [BBC, July 6](https://www.bbc.co.uk/sport/tennis/articles/ce37779qdzko): Cobolli beat De Minaur **7-5, 7-6(4), 6-3**.
- [BBC, July 6](https://www.bbc.co.uk/sport/tennis/articles/cly99r28k9no): Fery beat Dimitrov **7-5, 3-6, 4-6, 6-4, 7-6(10-7)** and next plays Cobolli.

Bublik, De Minaur and Dimitrov are eliminated. [La Nacion's July 6 report](https://www.lanacion.com.ar/deportes/tenis/asi-quedo-el-cuadro-de-cuartos-de-final-de-wimbledon-2026-nid06072026/) says Zverev–Lehecka was **interrupted in the third set and will resume July 7**, so neither player is promoted to the quarterfinals.

The old 0.99 displayed total left only 0.01 for all unlisted live players, which became untenable once Cobolli and Fery established an all-unlisted quarterfinal. The modest reductions to Sinner, Djokovic, Zverev and Auger-Aliassime correct that tail omission; they do not represent new losses by those players. Fritz rises after his efficient win. The **0.050 residual is restricted to live Cobolli, Fery, Struff and Lehecka**.

### q985440 — First player to reach the Wimbledon men's final

| Outcome | Baseline | Update |
|---|---:|---:|
| Jannik Sinner | 0.535 | **0.520** |
| Novak Djokovic | 0.210 | **0.210** |
| Felix Auger-Aliassime | 0.080 | **0.080** |
| Taylor Fritz | residual | **0.050** |
| Jan-Lennard Struff | 0.020 | **0.020** |
| Alexander Zverev | 0.025 | omitted, **still live** |

The same Fritz, Cobolli and Fery results matter here, but this is a **semifinal-completion question**, not a copy of the title distribution. Fritz enters after reaching the quarterfinals; Zverev is omitted only under the cap while his fourth-round match remains unfinished. The **0.120 residual is restricted to Zverev, Lehecka, Cobolli and Fery**.

No men's semifinal has been played and nobody is described as a finalist. La Nacion places Sinner–Struff and Auger-Aliassime–Djokovic on Tuesday July 7, with Cobolli–Fery and Fritz versus Zverev/Lehecka on Wednesday; this schedule does not itself declare anyone a semifinal winner.

### q24813 — Tour de France stage 11 winner

| Outcome | Baseline | Update |
|---|---:|---:|
| Jasper Philipsen | 0.240 | **0.265** |
| Tim Merlier | 0.230 | **0.245** |
| Mads Pedersen | 0.175 | **0.190** |
| Biniam Girmay | residual | **0.060** |
| Arnaud De Lie | 0.065 | **eliminated from consideration** |

[Cyclingnews, July 6](https://www.cyclingnews.com/pro-cycling/teams-riders/arnaud-de-lie-out-of-tour-de-france-after-brutal-day-of-suffering/) and [BBC's stage report, July 6](https://www.bbc.com/sport/cycling/articles/c70yyyep3j8o) confirm De Lie abandoned stage 3 after a stomach infection and more than 30 minutes lost. He cannot win stage 11; his probability is removed rather than hidden in residual.

The other established sprinters receive modest increases and Girmay enters the displayed set—the BBC report explicitly contrasts De Lie's illness with the other sprint riders including Girmay. Pogacar won stage 3, but that mountain result is not promoted into a stage-11 sprint forecast. The **0.240 residual** remains with other eligible riders.

### q897546 — German MotoGP Grand Prix winner

| Outcome | Baseline | Update |
|---|---:|---:|
| Marc Marquez | 0.290 | **0.300** |
| Jorge Martin | 0.220 | **0.225** |
| Ai Ogura | 0.120 | **0.120** |
| Fabio Di Giannantonio | 0.120 | **0.125** |
| Marco Bezzecchi | 0.080 | **0.080** |

[Official MotoGP, July 6](https://www.motogp.com/en/news/2026/07/06/no-replacement-for-aldeguer-in-germany/1076527) confirms **no replacement for Aldeguer**; Gresini fields only Alex Marquez while he works toward full fitness. Aldeguer is removed from the unlisted entrant tail, not given a substitute-rider probability.

The [official German preview, July 6](https://www.motogp.com/en/news/2026/07/06/hot-headlines-motogps-unpredictable-title-fight-hits-halfway-mark-in-germany/1075934) calls Marc Marquez favourite for a double at a circuit where he seeks a tenth top-class win. It also confirms Bezzecchi will ride despite being battered and bruised. Marc receives only a small recovery from yesterday's physical downgrade, while Bezzecchi does not gain. **No qualifying, Sprint or main race has been treated as completed.**

### q981188 — LeBron James's 2026–27 team choice

| Outcome | Baseline | Update |
|---|---:|---:|
| Cleveland Cavaliers | 0.380 | **0.530** |
| Golden State Warriors | 0.185 | **0.160** |
| Miami Heat | 0.135 | **0.120** |
| Philadelphia 76ers | 0.125 | **0.065** |
| Minnesota Timberwolves | 0.070 | **0.055** |

[SI's July 6 report](https://www.si.com/prediction-markets/lebron-james-next-team-market-makes-big-move-on-kalshi-01kwvvm28ypb) lists Cleveland **57%**, Golden State **18%** and Miami **10%**, and quotes Stein calling Cleveland the “scenario to beat.” [Bleacher Report's July 6 account](https://bleacherreport.com/articles/25451502-new-lebron-rumors-reveal-teams-dark-cavs-eyed-top-landing-spot-after-lakers-exit) adds Windhorst's reporting that rival teams fear Cleveland while remaining in the dark about James's actual decision.

This is strong enough for a material Cleveland increase but **not an announcement**. [RealGM, July 6](https://basketball.realgm.com/wiretap/286568/Cavaliers-Warriors-Sixers-Heat-Wolves-Nuggets-All-Believe-They-Can-Sign-LeBron-James) explicitly says no decision has been made and lists Denver among the six teams that believe they have a real shot. Denver and other legitimate non-Lakers destinations occupy the **0.070 residual**.

### q696503 — Yan Diomande's destination club

| Outcome | Baseline | Update |
|---|---:|---:|
| Liverpool | 0.510 | **0.340** |
| Paris Saint-Germain | 0.100 | **0.280** |

[Anfield Watch, July 6](https://www.anfieldwatch.co.uk/liverpool-fc/news/liverpool-transfer-news-bradley-barcola-psg-one-step-away-from-sealing-sensational-ps116m-forward-deal/) reports Leipzig rejected Liverpool's €90m-plus-€10m package and calls PSG the likely destination **if** Diomande moves. Importantly, it also says there are no guarantees and Leipzig wants a new contract. [ViPSG, July 5](https://www.vipsg.net/transfer-news/yan-diomande-wants-psg-paris-ready-for-a-major-move-280827/) separately relays a PSG preference while likewise stressing Leipzig's reluctance to sell.

These reports materially weaken Liverpool's earlier reported pole position, but their fan/transfer-rumor provenance does not justify accepting the headline claim that Liverpool has definitively missed out. Liverpool therefore remains narrowly ahead of PSG, with a **0.380 residual for other clubs or no qualifying completed transfer**. Neither source is treated as an official agreement.

### q108618 — Bruno Guimaraes's destination club

| Outcome | Baseline | Update |
|---|---:|---:|
| Manchester United | 0.105 | **0.095** |
| Arsenal | 0.070 | **0.110** |
| Manchester City | 0.055 | **0.050** |

[Football.London, July 6](https://www.football.london/arsenal-fc/transfer-news/arsenal-given-bruno-guimaraes-transfer-34244144) reports early Arsenal discussions, a rejected verbal offer and expected acceleration after Brazil's elimination; [FootballTransfers, July 6](https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/arsenal-transfer-news-today-bruno-guimaraes-aaron-wan-bissaka-tomas-aranda-piero-hincapie) separately describes preliminary talks and a rebuffed unofficial bid. Reports differ on the verbal amount, so no precise bid figure is relied upon.

Arsenal gains only modestly and passes Manchester United. Newcastle's not-for-sale stance and the lack of an official transfer leave a **0.745 residual for other destinations or no completed summer transfer**. Reported interest is not treated as resolution evidence.

### q875467 — Highest incoming Premier League transfer fee

| Outcome | Baseline | Update |
|---|---:|---:|
| Elliot Anderson | 0.780 | **0.850** |
| Yan Diomande | 0.110 | **0.105** |
| Sandro Tonali | 0.035 | **removed: fee too low** |
| Mateus Fernandes | 0.055 | **removed: fee too low** |

[BBC, July 6](https://www.bbc.com/sport/football/articles/cx2jel145g5o) confirms Tonali's completed Tottenham transfer costs **£92.5m initially plus £7.5m in add-ons**, a maximum **£100m**, and notes Mateus Fernandes' Tottenham fee was **£85m**. [AP's July 2 Anderson report](https://apnews.com/article/man-city-anderson-forest-de4521ed78b7a1350ef8df2da4d393a3) supplies the already established **£116m** benchmark.

Even full payment of Tonali's add-ons cannot overtake £116m; Fernandes' lower completed fee cannot either. Both therefore leave the leading set, consistent with Jacquet's earlier removal. Anderson strengthens to 0.85 without becoming certain because a later completed purchase could still exceed his fee. Diomande and the **0.045 residual**, including other possible future deals, retain that uncertainty. Proposed transfers alone do not qualify for final resolution.

## Material no-change and unresolved-event checks

- **q199448 — Boston quarterfinal: unchanged at France 0.61 / Morocco 0.39.** Neither team played July 6. This direct matchup is exhaustive and continues to feed the q935518 bounds above.
- **q457239 — Kansas City quarterfinal: unchanged at Argentina 0.48 / Switzerland 0.20 / Colombia 0.24 / Egypt 0.08.** [Al Jazeera's July 6 schedule](https://www.aljazeera.com/news/2026/7/6/argentina-vs-egypt-fifa-world-cup-last-16-messi-salah-prediction-kickoff-news) puts Argentina–Egypt on July 7 and confirms the winner plays Switzerland or Colombia on July 11. No Argentina advancement is assumed; this exhaustive four-team probability set remains valid.
- **USA–Belgium:** date-safe evidence established the fixture, Spain as its next opponent and Balogun's availability, but not an authoritative final winner. Live pages were not elevated into a result. Both countries remain in q935518 and in the World Cup residual.
- **q524604 — final referee:** the focused July 6 check found no verified FIFA final appointment that materially changes the candidate distribution. This is not a claim that search silence proves nobody has been selected; no update is manufactured.
- **q562262 — England–India T20 series: unchanged at England 0.75 / India 0.085, with 0.165 drawn-series residual.** [BBC, July 6](https://www.bbc.co.uk/sport/cricket/articles/c74yy73x0e3o) reports England leads 1-0 after a washout and a win, names an unchanged England XI for the third T20 on July 7, and lists the remaining fixtures. India possibly adding a seamer is preview information, not a match result.
- **q556116 — championship second after Belgium: unchanged at Russell 0.48 / Hamilton 0.43 / Antonelli 0.075 / Leclerc 0.008 / Norris 0.002.** [Formula 1's official July 5 verdict](https://www.formula1.com/en/latest/article/verdict-in-hamilton-post-race-investigation-announced-after-infringement-during-british-grand-prix.7qXRanMD85S22UNVFHQVna) gave Hamilton only a reprimand and retained P3. [ESPN, July 5](https://www.espn.com/f1/story/_/id/49224487/british-grand-prix-formula-1-silverstone-lewis-hamilton-avoids-penalty-yellow-flag-infringement-keeps-third-place-british-gp) confirms he remains seven points behind Russell. This removes the investigation uncertainty already embedded in yesterday's points calculation; it is not a new Austria/Belgium result requiring another material shift.
- **Other future F1 races, including q259947:** no event-specific completed result warrants importing Britain's outcome wholesale. Similarly, MotoGP's note that Alex Marquez targets Silverstone for full fitness is not a new British GP race outcome or displayed-favourite announcement.
- **q607314 — MLB All-Star MVP: unchanged.** [AP, July 6](https://apnews.com/article/red-sox-suarez-a0c6f5a5c3fc6f9b8e1628e07fcff5fa) says Ranger Suárez left with adductor tightness and **might** miss the All-Star Game. Suárez is a pitcher, not one of the five displayed MVP candidates, and the report is not an official withdrawal/replacement selection. Schwarber, Ohtani, Alvarez, Witt and Caminero remain official roster members; no MVP performance has occurred.
- **q162316 — Bradley Barcola: unchanged.** The July 6 Anfield Watch item describes only a conditional Liverpool path if PSG adds Diomande, while also reporting PSG says he is not for sale and wants a renewal. That is not a completed move or a sufficiently clean directional signal to reweight Arsenal/Liverpool.
- **q810891 — Mohamed Salah: unchanged.** A [Liverpool Echo July 6 report](https://www.liverpoolecho.co.uk/sport/football/football-news/david-moyes-responds-liverpool-legend-34243402) discusses possible destinations without naming a completed choice, while Everton is played down. Salah's immediate focus remains Egypt's World Cup fixture; low-confidence Atlético speculation was not promoted into a signing.
- **q617889 — Vozinha: unchanged.** [Globo, July 6](https://ge.globo.com/sc/futebol/times/avai/noticia/2026/07/06/vozinha-no-avai-diretor-de-futebol-nega-interesse-do-clube.ghtml) reports Avaí denied interest and describes Atlético-GO as only having been offered the player. Neither club was in the displayed set, and no completed transfer exists.
- **Wimbledon unplayed rounds:** women's quarterfinals, all men's quarterfinals and both semifinals remain unplayed in the considered evidence. Zverev–Lehecka is an interrupted fourth-round match, not a completed Zverev win. July 7-visible pages were not mined to supply a final score.
- **World Cup unplayed rounds:** France–Morocco, Spain versus USA/Belgium, England–Norway and the Kansas City quarterfinal all remain unplayed. Semifinalists, semifinal losers, the third-place matchup, the champion and FIFA awards remain unknown.
- **Resolved exclusions:** q258607, q799550 and q747581, along with the other five previously resolved qids, are not in the JSON delta. The England–India and Wimbledon lessons about completed results, full live candidate fields and award shortlists were applied forward rather than revising historical submissions.

## Delta summary and validation intent

This file accompanies **15 unique active-qid updates** in `updates_sports_2026-07-06.json`: q241292, q935518, q439898, q592683, q201629, q581542, q846335, q742225, q985440, q24813, q897546, q981188, q696503, q108618 and q875467.

The JSON is a research delta only. It retains source-date alignment, one to five substantive named outcomes per qid, positive probability sums at most 1, no placeholder outcomes, and explicit residual/elimination treatment. It is not a submission, merged registry or replacement baseline.
