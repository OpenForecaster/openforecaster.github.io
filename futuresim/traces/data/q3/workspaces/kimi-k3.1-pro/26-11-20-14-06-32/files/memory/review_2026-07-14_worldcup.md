# July 14, 2026 — post-SF1 World Cup review

## Scope and controls

- Cutoff is **2026-07-14 only**, not runtime November. Reviewed exactly `439898,592683,201629,241292,581542,524604`; all six exact current `market.csv` rows had `is_resolved=False`.
- Read `DAILY_2026-07-14.md`, `DAILY_AGENT_PROTOCOL.md`, `transition_2026-07-14.md`, the six exact market rows, and targeted prior-review passages for the established neutral third-place conversion. No agent transcript or full historical daily transcript was read.
- `935518` (Spain semifinal), `607314`, `666563`, `803035` and all earlier resolved qids were excluded. No forecast was sent for any of them.
- Used only dated reports no later than July 14. Locally indexed reports whose own publication date was July 15 were excluded. No SF2, final or playoff result was available, inferred or used.
- Local July 14 archive discovery/reads were free. Exactly **7/7 MCP news searches** were used. `next_day` was never called. No shared/read-only file was changed; this review is the only file written.

## Verified completed SF1 before any Boot update

**Spain 2-0 France, completed Tuesday July 14 in Arlington. Spain is the first finalist; France is the first third-place-playoff participant.**

- **Mikel Oyarzabal, penalty, 22'**: Lucas Digne's challenge on Lamine Yamal produced the penalty. This was Oyarzabal's **fifth** tournament goal. Yamal won the penalty; I do not claim a conventional official assist for him.
- **Pedro Porro, 58'**: Porro passed to **Dani Olmo**, whose return flick/one-two put Porro through to finish. Olmo is the documented creator on the move.
- France scored zero. AP specifically confirms **Mbappe added no goal and remains tied with Messi on eight goals**; no French SF1 assist is added.
- The Irish Times describes Yamal's disallowed later effort. It is **not** counted as a goal. The same report calls Rodri dominant; NBC describes Rodri and Fabian Ruiz as starring. ESPN reports France managed 0.3 xG.

Authoritative/current reports:

1. **AP, July 14**, Mbappe stays on eight after France loss: https://apnews.com/article/world-cup-kylian-mbappe-faab7b8800224ceb2ce34e02125af7c5
2. **ESPN, July 14, 6:36 p.m. ET**, Spain's completed 2-0 win, Porro-Olmo one-two, Saliba injury and 0.3 France xG: https://www.espn.com/soccer/story/_/id/49361910/world-cup-favorites-france-unravel-spain-book-spot-final-ease
3. **CBS News, July 14**, Oyarzabal penalty 22', Yamal drew the foul, Oyarzabal's fifth, Porro 58': https://www.cbsnews.com/news/spain-beats-france-world-cup-final/
4. **Al Jazeera, July 14**, full 2-0 report and Porro-Olmo return-pass detail: https://www.aljazeera.com/sports/2026/7/14/spain-deliver-masterclass-to-beat-france-2-0-and-reach-world-cup-final
5. **Irish Times, July 14**, scoring line Oyarzabal 22/Porro 58 and Olmo's return flick: https://www.irishtimes.com/sport/soccer/2026/07/14/spain-outplay-favourites-france-to-make-world-cup-final/

Post-SF1 Boot ledger used: **Mbappe 8G/3A (one playoff left), Messi 8G/1A (SF plus final or playoff), Bellingham 6G/1A and Kane 6G/1A (two possible matches), Dembele 5G/2A (one playoff), Oyarzabal 5G (final only), Haaland 7G/0A (tournament complete)**. No Spain scorer was inferred from the known bracket outcome.

## Prices, fitness news and calculations

### q241292 — champion, legal field only Spain/Argentina/England

Two explicitly post-result July 14 boards, not the stale earlier four-team tables:

- **iProfesional, July 14, 17:57**, after the 2-0 result: Spain decimal **1.87**, England **3.75**, Argentina **4.15**. Raw implied sum `1.042389880`; normalized **.513013/.255822/.231165**. https://www.iprofesional.com/actualidad/459968-cual-es-la-seleccion-favorita-a-ganar-el-mundial-2026-apuestas-tras-el-batacazo-de-espana-sobre-francia
- **Sportscasting, July 14**, explicitly after France 0-2 Spain: Spain **+125**, England **+350**, Argentina **+450**. Raw implied sum `.848484848`; normalized price equivalents **.523810/.261905/.214286**. https://www.sportscasting.com/news/spain-world-cup-latest-odds-france/
- Equal blend = **Spain .518411, England .258864, Argentina .222725**, submitted as `.518/.259/.223`, sum 1. France is omitted, not assigned any champion probability.
- **USA Today, July 14, 5:41 p.m. ET**, independently confirms a new clear-cut post-result favorite and France's playoff destination; its returned excerpt did not expose the full price list, so it was not assigned numerical weight. https://www.usatoday.com/story/sports/soccer/worldcup/2026/07/14/world-cup-favorite-odds-spain-france/90921951007/

### q439898 — Argentina-England July 15 remains unplayed; unchanged

- **Clutchpoints/DraftKings, July 14, 3:19 p.m. ET**: England to advance **-135**, Argentina **+110**. Raw weights `135/235=.574468085` and `100/210=.476190476`; sum `1.050658561`. No-vig **England .546769527, Argentina .453230473**, effectively exactly the carried `.547/.453`. https://clutchpoints.com/betting/england-vs-argentina-2026-world-cup-prediction-odds-pick
- **RotoWire, July 14** independently has England -124/Argentina +122 to advance and England stronger but not overwhelming. https://www.rotowire.com/soccer/article/argentina-vs-england-picks-tips-odds-best-bets-2026-world-cup-semifinal-122665
- **BBC, July 14**: Rice trained fully and is expected to start; Henderson and suspended Quansah are England's only expected absentees. https://www.bbc.com/sport/football/articles/c20y0gp3p70o
- **Clutchpoints, July 14**: Messi expected fit after his eye issue and Scaloni reported a fully fit squad; this does not override direct advance prices. No material change and no cosmetic submission.

### q592683 — third-place winner, legal field France/Argentina/England

- No direct conditional third-place/playoff-win price surfaced in the dedicated July 14 search. Therefore retain the prior explicitly disclosed **neutral 50% conditional playoff conversion**, now applied to the actual bracket rather than championship odds.
- Using unrounded DraftKings no-vig SF2 prices: France is already in the playoff, so `P(France win)=1*.50=.500000`. Argentina reaches it only if England wins SF2: `.546769527*.50=.273384764`. England reaches it only if Argentina wins SF2: `.453230473*.50=.226615236`. Submitted rounded **France .500, Argentina .273, England .227**, sum 1.
- Spain is the finalist and is completely omitted. No future Argentina-England, playoff or final result is assumed.

### q201629 — Golden Boot

Current post-match boards disagree materially, so the update does not pretend a one-book consensus:

- **Sportscasting, July 14**, explicitly after SF1: Mbappe **+100**, Messi **+125**, Kane **+900**, Bellingham **+1800**, Oyarzabal **+2500**. Raw sum `1.135537562`; full-board normalized weights **.440320/.391396/.088064/.046349/.033871**, sum 1. It cites Mbappe's 3A tiebreak edge and Oyarzabal's newly scored fifth. https://www.sportscasting.com/news/world-cup-golden-boot-odds-14-july/
- **iProfesional, July 14, 17:57**, post-SF1: Messi **1.65**, Mbappe **4.0**, Kane **8.0** = raw **.606061/.250000/.125000**; these three sum `.981061`, leaving other candidates unquoted in the excerpt.
- Averaging the full-board normalized and iProfesional quotes for shared candidates gives Messi `.498728`, Mbappe `.345160`, Kane `.106532`. The submission slightly compresses the speculative tail: **Messi .495, Mbappe .345, Kane .105, Bellingham .025, Oyarzabal .020**, named sum `.990`, genuine unlisted-player residual `.010`.
- This preserves Mbappe's assists tiebreak and remaining-playoff eligibility while reflecting that Messi has the semifinal still to play. Oyarzabal replaces Dembele among five named slots because the post-SF1 complete board explicitly prices him; Dembele and all other eligible players remain in residual.

### q581542 — Golden Ball, not a Boot copy

- The latest complete specific baseline available is **CBS Sports/FanDuel, July 13**: Mbappe +150, Messi +200, Bellingham +440, Kane +900, Olise +1800, Yamal +2200. https://www.cbssports.com/soccer/news/world-cup-2026-golden-ball-odds-kylian-mbappe-lionel-messi-battling-for-tournaments-best-player-award/
- **Betfred, July 14** quoted Bellingham Golden Ball 7/2, but its outright team table was clearly pre-SF1 and was not used for the champion update. https://insights.betfred.com/football/fifa-world-cup/england-odds-to-win-the-world-cup-2026-semi-finals/
- Two dedicated July 14 searches found **no complete specifically post-SF1 Golden Ball board**. This is a disclosed evidence limitation; no such board is invented.
- Actual SF1 performance and bracket structure drive a subjective reweight: Mbappe remains eligible but has only the playoff; Spain is guaranteed a final; Yamal won the decisive penalty and carried a sustained attacking threat; Oyarzabal scored his fifth and has one final to enhance his case. Rodri/Fabian midfield control and the Porro/Olmo goal stay represented in residual rather than being forced past the five-name cap.
- New **Messi .300, Bellingham .220, Mbappe .150, Yamal .140, Oyarzabal .090**, named sum `.900`, residual `.100` for Rodri, Fabian Ruiz, Olmo, Porro, Kane, Olise and any other eligible player. This is deliberately unlike Boot: Mbappe is `.150` here versus `.345` there, and two Spain candidates are now explicitly named.

### q524604 — FIFA main on-field final referee only

- **No FIFA appointment of the July 19 final's main referee was found.** Semifinal officials Ivan Barton and Ismail Elfath are not substituted into the prediction merely because they received semifinal appointments. The final decision window remains pending.
- **Mirror, July 14, 12:57**, reports the current retained-referee list: Alireza Faghani, Adham Makhadmeh, Jalal Jayed, Ivan Barton, Ismail Elfath, Jesus Valenzuela, Wilton Sampaio, Espen Eskas, Szymon Marciniak, Maurizio Mariani, Glenn Nyberg, Joao Pinheiro and Slavko Vincic. **Letexier, Makkelie and Kovacs are absent**, making the carried named allocation materially stale. The same report calls Faghani a genuine prospect, not an appointed official. https://www.mirror.co.uk/sport/football/news/england-argentina-world-cup-referee-37428751
- **FourFourTwo, July 13** discusses Faghani as a front-runner and Marciniak as a possibility, especially for an all-European final; no appointment is claimed. https://www.fourfourtwo.com/person/who-will-referee-the-world-cup-final
- **BBC, July 14** verifies the Argentina-England semifinal appointment and explains England/Argentina conflict-of-interest restrictions, not the final appointment. https://www.bbc.com/sport/football/articles/c2lylenekjpo
- Update names **Faghani .200, Marciniak .160, Vincic .090, Eskas .080, Sampaio .040**, named sum `.570`, broad eligible-referee residual `.430`. Omitted officials absent from the retained list are not silently retained as named contenders; the residual covers other plausible retained officials. This is a candid shortlist adjustment, not a claimed official selection.

## Exact accepted submission ledger

Each changed qid was submitted **once**. All five responses below are the actual immediate tool success responses.

### q592683

Request:
```json
{"question_id":"592683","outcomes":{"France":0.5,"Argentina":0.273,"England":0.227}}
```
Response:
```text
Prediction recorded for question 592683: {'France': 0.5, 'Argentina': 0.273, 'England': 0.227}
```

### q241292

Request:
```json
{"question_id":"241292","outcomes":{"Spain":0.518,"England":0.259,"Argentina":0.223}}
```
Response:
```text
Prediction recorded for question 241292: {'Spain': 0.518, 'England': 0.259, 'Argentina': 0.223}
```

### q201629

Request:
```json
{"question_id":"201629","outcomes":{"Lionel Messi":0.495,"Kylian Mbappe":0.345,"Harry Kane":0.105,"Jude Bellingham":0.025,"Mikel Oyarzabal":0.02}}
```
Response:
```text
Prediction recorded for question 201629: {'Lionel Messi': 0.495, 'Kylian Mbappe': 0.345, 'Harry Kane': 0.105, 'Jude Bellingham': 0.025, 'Mikel Oyarzabal': 0.02}
```

### q581542

Request:
```json
{"question_id":"581542","outcomes":{"Lionel Messi":0.3,"Jude Bellingham":0.22,"Kylian Mbappe":0.15,"Lamine Yamal":0.14,"Mikel Oyarzabal":0.09}}
```
Response:
```text
Prediction recorded for question 581542: {'Lionel Messi': 0.3, 'Jude Bellingham': 0.22, 'Kylian Mbappe': 0.15, 'Lamine Yamal': 0.14, 'Mikel Oyarzabal': 0.09}
```

### q524604

Request:
```json
{"question_id":"524604","outcomes":{"Alireza Faghani":0.2,"Szymon Marciniak":0.16,"Slavko Vincic":0.09,"Espen Eskas":0.08,"Wilton Sampaio":0.04}}
```
Response:
```text
Prediction recorded for question 524604: {'Alireza Faghani': 0.2, 'Szymon Marciniak': 0.16, 'Slavko Vincic': 0.09, 'Espen Eskas': 0.08, 'Wilton Sampaio': 0.04}
```

## Deliberately unchanged

- **q439898**: carried `{"Argentina":0.453,"England":0.547}`; current direct no-vig prices and fitness/lineup news do not warrant a material change. No submission was made.

## Actual search and error ledger

All seven searches used `max_results=10` and `to_date=2026-07-14`.

1. July 14 post-Spain/France champion prices: **7 chunks**, success.
2. July 14 post-SF1 Golden Boot boards/stats: **6 chunks**, success.
3. July 14 updated Golden Ball/SF1 performance: **5 chunks**, success.
4. Exact July 14 Golden Ball/Spain prices follow-up: **2 chunks**, success; no fresh complete board found.
5. July 13-14 Argentina-England fitness/lineups/direct odds: **8 chunks**, success.
6. July 14 third-place conditional/direct prices: **6 chunks**, success; no direct playoff price found.
7. July 13-14 FIFA main-final referee appointment/credible shortlist: **5 chunks**, success; no final appointment found.

**Totals: 7 news searches, 39 returned chunks, 0 news-search errors; 5 forecast calls, 5 accepted, 0 submission errors, 0 retries, 0 duplicate/cosmetic submissions; 1 deliberately unchanged active qid (439898); 0 `next_day` calls.** Local broad listings were persisted for size and replaced by narrower successful scans; empty local cross-checks were successful, not errors. One internal scratch setup initially used the wrong numerator convention for American +110; it was caught and corrected to `100/210` before any submission. All final equations above and all submitted payloads use the corrected arithmetic.
