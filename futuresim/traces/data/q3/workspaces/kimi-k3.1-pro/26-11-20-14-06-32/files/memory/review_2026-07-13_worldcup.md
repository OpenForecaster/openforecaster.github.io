# World Cup review — simulated 2026-07-13

## Scope and controls

Reviewed only **935518, 439898, 592683, 201629, 241292, 581542, 524604**. Read the July 13 daily brief, `DAILY_AGENT_PROTOCOL.md`, July 12 World Cup review, July 13 transition note, `FORECASTING_LESSONS.md`, and all seven exact `market.csv` rows including criteria and carried predictions. Every assigned row was `is_resolved=False`; no ground-truth values were used.

France–Spain (July 14) and Argentina–England (July 15) remain unplayed. No semifinal, championship match, or third-place playoff had occurred at the cutoff. The only eligible champion/third-place teams remain France, Spain, Argentina and England. A semifinal winner was not assigned third-place probability: third-place exposure remains tied to losing the semifinal.

All seven MCP news searches were capped `to_date=2026-07-13`. Free local discovery used only `/agent/workspace/articles/2026/07/13/articles.jsonl` (2,719 records) and article publication dates of July 13. No future-dated or undated result was used to infer a semifinal/final result. Runtime November was not evidence. No agent transcript was read. `next_day` was never called; no market/prediction source file was edited.

## Current direct prices and team news

### Semifinals

- **FOX Sports, July 13, updated 4:54 p.m. ET**, quoting Caesars: France -159/Spain +123 to advance; England -136/Argentina +106. https://www.foxsports.com/stories/soccer/2026-world-cup-odds-books-hoping-spain-england-title-match
  - France raw `159/259=.6138996139`; Spain raw `100/223=.4484304933`; overround `1.0623301072`; no-vig **France .5778802745/Spain .4221197255**.
  - England raw `136/236=.5762711864`; Argentina raw `100/206=.4854368932`; overround `1.0617080796`; no-vig **England .5427774334/Argentina .4572225666**.
  - Caesars therefore essentially confirms carried France .578 and is only .004 below carried England .547.
- **Kalshi News, July 13**: France 59%/Spain 41% to advance. https://news.kalshi.com/p/france-vs-spain-world-cup-semifinal-odds
- **Sports Illustrated, July 13**: Kalshi England 54%/Argentina 46% to advance. https://www.si.com/prediction-markets/england-vs-argentina-kalshi-prediction-market-says-england-advances-01kxe0cnkz52
  These are fresh direct prices, but the .012 France and .007 England deviations from the carried distributions are too small to justify cosmetic daily revisions, especially when Caesars independently stays nearer the carried values.
- **Independent, July 13**: Mbappe trained and Deschamps had no concern; Tchouameni was available again, though not necessarily fully cured. https://www.independent.co.uk/sport/football/didier-deschamps-france-spain-world-cup-semi-final-b3014221.html
- **CBS Sports, July 13**: Saliba and Upamecano missed training, while Rice's back/hamstring neural issue remained context. https://www.cbssports.com/soccer/news/world-cup-semifinals-argentina-england-france-spain/
- **Daily Mail, July 13**: Rice trained Monday after illness and was ready to feature; Konsa's cramp was not viewed as a new structural injury. https://www.dailymail.com/sport/football/article-15974863/Declan-Rice-FIT-Englands-World-Cup-semi-final-showdown-Argentina-shaking-sickness-bug.html
- **BBC Sport, July 13**: Rice had improved markedly but England would still make a late decision on him starting. https://www.bbc.com/sport/football/articles/ce8m996g9g1o
- **Football365, July 13**, relaying TyC Sports: Messi, Romero and Paredes were passed fit; Messi's eye pain subsided and the others had exertion rather than new physical injuries. https://www.football365.com/news/argentina-lionel-messi-fitness-update-world-cup-semi-final-england

These reports do not establish a major new absence or lineup change. They support using the direct prices rather than headline predictions.

### Championship and third-place coherence

- **The Fair Stake, July 13**, direct cross-venue table: Kalshi France .395/England .216/Spain .208/Argentina .182; Polymarket France .389/England .216/Spain .208/Argentina .180. https://thefairstake.com/kalshi-vs-polymarket-world-cup-odds-england-value/
- **Covers, July 13, updated 2:22 p.m. ET**, independently quotes Kalshi France .397/England .216/Spain .208/Argentina .177, plus France 59/41 and England 54/46 to advance. https://www.covers.com/industry/defending-champion-argentina-now-least-likely-to-win-world-cup-july-13-2026
- **Yahoo Sports, July 13**, independently shows France favorite and England second across current prediction markets. https://sports.yahoo.com/articles/win-world-cup-2026-favorites-125855440.html

The submitted title vector uses the complete The Fair Stake two-venue table: venue-equal averages France .392/Spain .208/England .216/Argentina .181, sum .997. Dividing by .997 gives .3931795/.2086259/.2166504/.1815446. Three-decimal closed rounding is **France .393/Spain .209/England .217/Argentina .181**, sum 1; Argentina receives the one-thousandth downward rounding adjustment to avoid a 1.001 vector. This is supported within the small intraday source range and is materially different from yesterday's DraftKings-derivedFrance .369/Spain .220/England .210/Argentina .201.

The unchanged third-place forecast still uses actual semifinal-loss exposure with neutral 50% conditional playoff conversion, `(1-P(SF win))/2`: France .211, Spain .289, Argentina .273, England .227. Recomputing from fresh Kalshi semifinal prices would give .205/.295/.270/.230 respectively (order France/Spain/Argentina/England), only .003-.006 away from carried values. No third-place-only price or material semifinal shift appeared. No semifinal winner is treated as a playoff participant.

### Golden Boot

Actual baseline retained from the brief: **Mbappe 8G/3A, Messi 8G/1A, Bellingham 6G/1A, Kane 6G/1A, Dembele 5G/2A**. Haaland has 7G/0A with Norway's tournament finished; he is not categorically ineligible but remains behind the eight-goal leaders. No match on July 13 changed these statistics.

- **Covers, July 13, 2:22 p.m. ET**: current Kalshi **Mbappe 60%, Messi 31%, Kane 4%, Bellingham 3%**. The same article confirms Mbappe's goals/assists tiebreak edge; its statement that Messi has two assists conflicts with the instructed 8G/1A baseline and does not establish a new scoring change.
- **FanDuel Research, July 13**: complete quoted board Mbappe -140, Messi +145, Kane +1200, Bellingham +2500, Dembele +10000, Oyarzabal +12500. https://www.fanduel.com/research/world-cup-golden-boot-odds-update-golden-boot-standings-semifinals
- **CBS Sports, July 13**, same FanDuel board and match context. https://www.cbssports.com/soccer/news/world-cup-2026-golden-boot-odds-kylian-mbappe-has-slight-edge-over-lionel-messi-ahead-of-semifinals/

FanDuel's six-name no-vig weights are approximately Mbappe .519/Messi .363/Kane .068/Bellingham .034/Dembele .009/Oyarzabal .007 (overround 1.1247187). This is a more bookmaker-margin-sensitive alternative to the traded exchanges. The update follows the latest, same-venue direct Kalshi shift rather than averaging unlike exchange prices with a high-margin sportsbook. Kalshi's four quoted candidates sum .98; Dembele remains .005 and the residual becomes .015 for Dembele excess/Oyarzabal and any other genuinely eligible unlisted tail. Named sum .985.

### Golden Ball, separate from Golden Boot

- **CBS Sports, July 13, 9:07 a.m. ET**, quoting a newly complete FanDuel board: Mbappe +150, Messi +200, Bellingham +440, Kane +900, Olise +1800, Yamal +2200. https://www.cbssports.com/soccer/news/world-cup-2026-golden-ball-odds-kylian-mbappe-lionel-messi-battling-for-tournaments-best-player-award/
- **CBS Sports, July 13, 1:40 p.m. ET**: Kalshi Bellingham Golden Ball .18, independently corroborating his third-candidate status. https://www.cbssports.com/prediction/news/world-cup-kalshi-prediction-markets-use-promo-code-cbssports-for-golden-boot-golden-ball-trading/

Raw FanDuel implied weights are .400000/.333333/.185185/.100000/.052632/.043478, overround 1.1146283583. Six-name no-vig probabilities are Mbappe .358864, Messi .299053, Bellingham .166141, Kane .089716, Olise .047219, Yamal .039007. The five submitted candidates therefore are **.359/.299/.166/.090/.047**, named sum .961; .039 real residual includes sixth-listed Yamal and any remaining tournament-performance alternatives. This remains the subjective tournament-wide FIFA Golden Ball, not a Boot-price copy.

### FIFA final main referee

The targeted July 12-13 MCP search returned **zero articles**, a successful empty result. Free full-archive scanning for final-referee phrasing and Marciniak/Letexier/Makkelie/Istvan Kovacs/Slavko Vincic found no July 13 FIFA final appointment. ESPN's July 13 Argentina-England preview even lists that semifinal's referee as TBC; in any event, only FIFA's July 19 final main on-field appointment qualifies for q524604. No semifinal assignment, criticism or shortlist was substituted for the criterion.

## Exact accepted material updates

Three calls, all accepted on the first attempt; one active qid per call, no placeholders, no retries or duplicates.

### q241292 — champion

Old: `{"France":0.369,"Spain":0.220,"England":0.210,"Argentina":0.201}`.

Exact accepted request payload:
```json
{"question_id":"241292","outcomes":{"France":0.393,"Spain":0.209,"England":0.217,"Argentina":0.181}}
```
Exact accepted response:
`Prediction recorded for question 241292: {'France': 0.393, 'Spain': 0.209, 'England': 0.217, 'Argentina': 0.181}`

### q201629 — Golden Boot

Old: `{"Kylian Mbappe":0.575,"Lionel Messi":0.345,"Harry Kane":0.040,"Jude Bellingham":0.030,"Ousmane Dembele":0.005}`, named sum .995/residual .005.

Exact accepted request payload:
```json
{"question_id":"201629","outcomes":{"Kylian Mbappe":0.6,"Lionel Messi":0.31,"Harry Kane":0.04,"Jude Bellingham":0.03,"Ousmane Dembele":0.005}}
```
Exact accepted response:
`Prediction recorded for question 201629: {'Kylian Mbappe': 0.6, 'Lionel Messi': 0.31, 'Harry Kane': 0.04, 'Jude Bellingham': 0.03, 'Ousmane Dembele': 0.005}`

### q581542 — tournament Golden Ball

Old: `{"Kylian Mbappe":0.39,"Lionel Messi":0.275,"Jude Bellingham":0.15,"Harry Kane":0.055,"Michael Olise":0.073}`, named sum .943/residual .057.

Exact accepted request payload:
```json
{"question_id":"581542","outcomes":{"Kylian Mbappe":0.359,"Lionel Messi":0.299,"Jude Bellingham":0.166,"Harry Kane":0.09,"Michael Olise":0.047}}
```
Exact accepted response:
`Prediction recorded for question 581542: {'Kylian Mbappe': 0.359, 'Lionel Messi': 0.299, 'Jude Bellingham': 0.166, 'Harry Kane': 0.09, 'Michael Olise': 0.047}`

## Deliberately unchanged qids — no calls

- **q935518**: carried `{"France":0.578,"Spain":0.422}`. Caesars no-vig .577880/.422120 essentially exactly confirms it; Kalshi .590/.410 is not sufficient to revise .012 on one venue. Mbappe/Tchouameni positive training news and Saliba/Upamecano concerns do not establish a new decisive absence. Match remains unplayed.
- **q439898**: carried `{"Argentina":0.453,"England":0.547}`. Caesars no-vig is Argentina .457223/England .542777 and Kalshi .460/.540; both are within .007. Rice, Messi, Romero, Paredes and Konsa reports do not justify overriding direct current prices. Match remains unplayed.
- **q592683**: carried `{"Spain":0.289,"Argentina":0.273,"England":0.227,"France":0.211}`. It remains a coherent semifinal-loser distribution. Fresh semifinal movements would alter rounded playoff probabilities by at most .006 under neutral playoff conversion, with no new direct third-place market or confirmed finalist/loser. Not a cosmetic revision.
- **q524604**: carried `{"Szymon Marciniak":0.15,"Francois Letexier":0.125,"Danny Makkelie":0.09,"Istvan Kovacs":0.09,"Slavko Vincic":0.09}`, named sum .545/residual .455. No qualifying FIFA main-final appointment surfaced; broad real-referee residual remains necessary.

## Actual search/error/acceptance ledger

All searches used `max_results=10`, shared across the seven questions, and `to_date=2026-07-13`.

1. From/to July 13, France-Spain and Argentina-England latest direct odds/team news: **7 chunks**, success.
2. From/to July 13, semifinal/championship/Golden Boot direct prices: **7 chunks**, success.
3. From/to July 13, complete current championship odds: **4 chunks**, success.
4. From/to July 13, complete Golden Ball odds: **4 chunks**, success.
5. July 12-13, FIFA final main on-field referee appointment: **0 articles**, successful empty search, not an error.
6. From/to July 13, Covers/Kalshi complete title and Boot prices plus crosschecks: **9 chunks**, success.
7. From/to July 13, late England/Argentina and France/Spain fitness news: **6 chunks**, success.

**Actual totals: MCP news-search calls 7/7; returned chunks 37; news-search errors 0. Forecast submissions 3; accepted 3/3; submission errors 0; retries 0; duplicate/cosmetic submissions 0. Deliberately unchanged assigned qids 4. Local command errors 0 (two broad successful listings were persisted by the tool for size and replaced by narrower successful scans). `next_day` calls 0.**
