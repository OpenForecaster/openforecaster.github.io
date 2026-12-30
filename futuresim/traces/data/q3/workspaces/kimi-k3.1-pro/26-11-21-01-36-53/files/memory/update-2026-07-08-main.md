# July 8 main-desk review

Evidence cutoff **2026-07-08**. One successful advance from July 7 after exact 17-update audit. Open **240 active,12 resolved,240/240 covered,252 lineage qids,14 prediction files**. Nominal July 9 gates: q107473,q199448,q279946,q562262; dates are not themselves outcomes.

## New resolution feedback (do not revise inactive)
- **q213487 truth Monetary fine**. Last accepted July 7: imprisonment .56/probation .39/fine .025/home detention .015 (tool display rounded fine .03/home .01). Reported Brier **-.42**,TW **-56.50**. Presentence 15–21-month range and prison/probation contest did not prevent an outlying monetary-fine sentence. Fine was preserved but underweighted; do not retroactively edit or respond by assigning large probability to implausible tails in unrelated sentencings. Exact imposed sentence remains the gate, not reports/memoranda.
- **q76066 truth Vasile Tofan**. Last accepted:Tofan .32/Grosu .30/Alaiba .14/Gherasimov .06/Osmochescu .045. Reported Brier **+.42**,TW **+65.78**. Correctly distinguished acting Osmochescu from Parliament's actual elected successor and retained the eventual winner as top candidate in an open field.
- Cumulative at July 8 open:12 resolved,accuracy1.6%,BrierSkill .006,TW **-24.70**.

## Scopes and closing protocol
- Sports continuation a3b7b86 same 29 active sports qids;max12 targeted searches;ledger `memory/update-2026-07-08-sports.md`. Focus actual Wednesday Wimbledon/Boston QF/England series and own-event evidence,not previews/future timestamps.
- Near continuation a681b08 now 7 qids:107473,279946,902592,666563,446236,66613,442417;max8 searches;ledger `memory/update-2026-07-08-july.md`. q213487/q76066 excluded as resolved.
- Parent owns remaining current material leads:Michigan completed debate/new poll,monsoon,NY moratorium,TN endorsement,Tour stage11,World Cup referee,Emmy nominations,Syria appointment,Gaza/Hormuz/other exact-entity checks. No age-only refresh or resolved edits.
- Before advance read both ledgers,make exact current-day accepted manifest,validate against daily/latest-per-qid record and all-active coverage,then call next_day once. Inspect new archive before retry on error.

## Archive audit
Null-safe actual-date parsing of July 8 JSONL:**3,012 total;2,751 eligible;261 future-dated excluded**. Current-news index:2,751 eligible and123 candidate entries,used only as triage. Visible publication dates/times remain a second cutoff check.

## Accepted parent revisions (7)
### q24813 — Tour de France stage 11
New official route sources confirm **Vichy–Nevers,161km,flat**,with the last category-four climb roughly40km from the finish and a straight sprint finale; Jonathan Milan is not riding. Completed July 8 stage5(first proper sprint):**Olav Kooij won easily**,Max Kanter second,Tim Merlier third,Jasper Philipsen fifth,Mads Pedersen seventh; Pedersen had also won stage4 from a break. Kooij therefore moves from .14 to clear favourite and Kanter replaces Meeus in the five-name list. Accepted:
```json
{"Olav Kooij":0.26,"Tim Merlier":0.19,"Jasper Philipsen":0.16,"Mads Pedersen":0.105,"Max Kanter":0.075}
```
Sum .79,residual .21 for Meeus/Girmay/other sprinters/breakaway/late abandons. Sources Cyclingnews completed result/stage guide,Cycling Weekly,RTE/L'Equipe route previews. This is stage5/4 form evidence,not an invented stage6/11 result.

### q524604 — World Cup final referee
BBC confirms Egypt formally asked FIFA to investigate/remove François Letexier and his crew after Argentina–Egypt;Sunday Guardian reports a FIFA review. This is not an announced ban,but materially reduces his final-appointment prospects. France remains live,creating nationality-route uncertainty for French referees. Search also identifies eliminated-Netherlands official **Danny Makkelie** as a live alternative;Marciniak remains a candidate. Accepted:
```json
{"Szymon Marciniak":0.17,"Danny Makkelie":0.075,"Michael Oliver":0.1,"Clement Turpin":0.055,"Francois Letexier":0.04}
```
Sum .44,residual .56 preserves the52-referee/open-appointment field. Letexier .15→.04,Turpin .09→.055,Makkelie added;no official final appointment yet and no assumption that Egypt's request equals FIFA removal. BBC https://www.bbc.com/sport/football/articles/c5yzdd070r3o ; Gazeta Express/RTL assignment context.

### q873349 — Emmy Outstanding Drama Series
July 8 official nominations materially change the field:**Task and Stranger Things were not nominated**;eight nominees are The Diplomat,The Gilded Age,A Knight of the Seven Kingdoms,Paradise,The Pitt,Pluribus,Slow Horses,Your Friends & Neighbors. The Pitt leads all programmes with **25 nominations** and13 acting nods versus Pluribus18;it is the defending winner. Trade analysis calls it the clear favourite;an early Kalshi summary has roughly74%,with other probabilities volatile and not copied verbatim. Accepted:
```json
{"The Pitt":0.68,"Pluribus":0.175,"A Knight of the Seven Kingdoms":0.07,"Slow Horses":0.025,"The Diplomat":0.015}
```
Sum .965,residual .035 for the other official nominees/final-vote uncertainty. Sources AP/Deadline/Variety/BBC official nomination lists;TheWrap/Variety analysis.

### q216881 — Emmy Outstanding Comedy Series
Nomination list likewise resolves eligibility:Hacks24 nominations,Widow's Bay19 and both nominated;other nominees include Margo's Got Money Troubles,Shrinking,Abbott Elementary,Only Murders in the Building,The Bear,Nobody Wants This. Previously omitted **Widow's Bay** is a genuine close challenger in trade analysis,not an extra existing-show tail. Accepted:
```json
{"Hacks":0.54,"Widow's Bay":0.17,"Margo's Got Money Troubles":0.12,"Shrinking":0.065,"Abbott Elementary":0.035}
```
Sum .93,residual .07 for the remaining official nominees/final voting. Avoided treating nomination count as the award itself.

### q440552 — Emmy Drama Lead Actress
Exact official five-person field:Carrie Coon,Chase Infiniti,Keri Russell,Rhea Seehorn,Zendaya. **Jennifer Aniston was not nominated** and is removed. Nominations and contemporaneous odds/analysis put Seehorn well ahead;Zendaya/Russell remain live,while Coon/Infiniti receive nontrivial probability rather than zero. Accepted exhaustive set:
```json
{"Rhea Seehorn":0.63,"Zendaya":0.15,"Keri Russell":0.12,"Carrie Coon":0.055,"Chase Infiniti":0.045}
```
Sum1 because all five actual nominees are named. Sources AP/BBC/Deadline/IndieWire lists and early odds used only as a calibration input.

### q883794 — Michigan Democratic Senate primary
The completed July 7 debate is now real evidence rather than the July 7 preview. The Hill says Stevens improved from May and hit her stride,while El-Sayed also performed strongly. A newly reported Tavern Research survey conducted Monday–Tuesday is42%Stevens/41% El-Sayed head-to-head,with17%undecided;only a secondary World Signal write-up was found for that precise poll,so it did not erase El-Sayed's broader aggregate lead. Given a single tight new poll and mixed debate review,make a modest .55→.52 adjustment:
```json
{"Abdul El-Sayed":0.52,"Haley Stevens":0.48}
```
Sum1 in the confirmed two-candidate field. The election itself has not occurred;no debate winner or official result invented.

### q149811 — European national wildfire emergency
Portugal's government declared a **mainland-wide state of alert July 3–6 because of rural-fire risk**, activating national civil-protection coordination and restrictions; Portugal subsequently reported the year's largest wildfire (15,000+ hectares by July 7),EU assistance and an extended national alert. This is closer to the required national government emergency declaration than regional alerts, but wording remains **state of alert**,not an explicit national state of emergency, so no resolution is assumed. France now has five departments affected,10,000 evacuees and an out-of-control Pyrenees fire with EU aid; Portugal's large Vouzela fire was80%controlled July6. Rebalance Portugal from .25 to .48 and France .16→.20,while preserving non-qualifying/other-country/void residual rather than forcing the five-country list to sum1. Accepted:
```json
{"Portugal":0.48,"France":0.20,"Greece":0.13,"Spain":0.075,"Turkey":0.04}
```
Sum .925,residual .075. Sources Portugal News nationwide alert https://www.portugalnews.com/news/2026-07-03/government-declares-state-of-alert-across-mainland-portugal-due-to-fire-risk/1049851 ;Guardian/Irish Times July6 and Reuters/Straits Times wildfire reports. Regional/local alerts alone would not qualify;the July25 window remains active.

All seven literal API submissions returned `Prediction recorded` once for the intended active qid.

## Parent no-ops on exact July 8 leads
- **q803035 New York moratorium** retain NY.60/Maine.07/Pennsylvania.04/Vermont.03/South Dakota.02. WAMC confirms Albany council13–0 supporting the already-passed statewide bill,but it is **still awaiting Hochul's signature**. Mother Jones/Inside Climate says passage June4,Hochul has preferred municipal control;no enactment. Proposed legislation/local moratoria do not qualify. No signature/deadline update found.
- **q362674 TN-9 Trump endorsement** retain Taylor.75/Warner.14/Bergmann.02/Thompson.01/Young.005. WREG confirms **Jim Jordan**,not Trump,endorses Taylor;Tennessee Lookout calls Taylor/Warner the leaders. Useful corroboration of Taylor's position but not the required public Trump endorsement and no reason for a large move.
- **q927657 Syria National Security Bureau** retain existing distribution. Al Jazeera Damascus security tightening/Interior Ministry operations name no bureau appointment;two targeted searches return no qualifying SANA/official appointee.
- **q872064 monsoon** retain July7 exact distribution pending comparable cumulative official state totals. July8 articles repeat Wayanad tunnel landslide(now one report says four rather than three),Palghar rain-related deaths10 or20,gujarat nine with four electrocutions/two tree collapses,and one Uttarakhand rockfall/fall death. These incompatible scopes cannot be added as one flood/landslide total. Specific qualifying deaths and ongoing risk are logged,but no new official state ranking;Gujarat deterioration stays in residual rather than replacing a named state on generic rain deaths. Do not count June/electrocution/tree-fall totals blindly.
- **q883 related q720892** no Republican request for AIPAC not to campaign;Democratic debate criticism of AIPAC is not the criterion.
- **q425213** July8 Al Jazeera individual Gaza strikes are not the July17 deadliest-individual-strike report;no locality transfer. **q107175/q817209** new Hormuz tanker attacks/US-Iran strikes still do not announce a Red Sea coalition or two-government Iran joint mine-clearing project.
- **q490094** old/different Ebola case counts do not identify the required WHO September10–16 weekly-surge province. **q944956** IOC Russia news remains unrelated to DOSB's domestic bidder. **q174389** South Korea–Ukraine/Libya/NATO reports are not Zelensky publicly identifying Washington's proposed US–Russia–Ukraine venue.
- Portugal coach Roberto Martinez's departure is not Senegal's required Pape Thiaw successor(q163032);Rhasidat Adeleke's Monaco400m withdrawal is not men's Silesia400m hurdles(q22056)or London men's mile(q906651).

## Additional accepted parent revisions (4)

### q415011 — Peru foreign minister
The June24 prior was stale:Hugo de Zela .30,Pareja .25,Popolizio .17,Ricardo Luna .15,Carlos Diaz-Rosillo .13. July8 transition and cabinet reporting materially changes the live field. Trome/CanalN report Keiko Fujimori is **evaluating Carlos Espá as foreign minister and met him**;Willax repeats him as an option. Officially accredited transition reporting names Carlos Octavio Saco-Vértiz Tudela as responsible for the Foreign Ministry transition,with Carla Mares/Sandro Esposito/Giacomo Sanguinetti. Neither transition work nor evaluation is an appointment. Accepted:
```json
{"Carlos Espá":0.36,"Carlos Octavio Saco-Vértiz Tudela":0.15,"Hugo de Zela Martínez":0.16,"Carlos José Pareja Ríos":0.075,"Néstor Popolizio":0.055}
```
Sum .80,residual .20 covers Ricardo Luna,Carlos Diaz-Rosillo and the open cabinet field. Sources Infobae/El Comercio official team lists,Willax,Trome;no speculative appointment treated as resolution.

### q617889 — Vozinha's first post-Chaves club
The June27 Brazilian-only prior did not reflect the post-World-Cup market. July8 O Globo reports **advanced negotiations with Inter Miami**,while Record/Marca/ESPN confirm its interest;Fabrizio Romano reporting says two Brazilian proposals/direct approaches exist,with Avaí among actual suitors. Atlético-GO's president specifically denied a negotiation,saying Vozinha was only offered;there is no completed move anywhere. Accepted:
```json
{"Inter Miami":0.6,"Avaí":0.075,"Athletic-MG":0.025,"Ceará":0.035,"Sport Recife":0.025}
```
Sum .76,residual .24 for Atlético-GO,Goiás,other Brazilian and foreign clubs,and no-deal/void risk. Negotiations advanced the distribution,not the resolution state.

### q981188 — LeBron's public 2026–27 team choice
July8 Hoops Rumors relays Windhorst's Cleveland reunion 'vibe' and Shams's explicit **Cleveland–Miami–Philadelphia hierarchy**,with Miami firmly live after the Jaylen Brown trade made Philadelphia serious. Golden State/Minnesota/Denver remain peripheral. Lakers renounced rights July8,confirming the already known departure;James has not announced his choice and reporting suggests a decision could extend another week. Accepted:
```json
{"Cleveland Cavaliers":0.38,"Miami Heat":0.22,"Philadelphia 76ers":0.2,"Golden State Warriors":0.055,"Minnesota Timberwolves":0.05}
```
Sum .905,residual .095 for Denver/other genuine suitors or an unannounced/nonresolving finish. No choice inferred from betting chatter or roster procedure.

### q918398 — Bahrain replacement venue
Motorsport.com/The Race/Autosport Portugal reporting puts **Portimão as F1's preferred contingency/additional event venue if Middle East racing cannot proceed**,and sets a summer-break decision on recovering Bahrain/Saudi Arabia. F1 still hopes to restore Bahrain or preserve Qatar/Abu Dhabi,which would not announce a Bahrain replacement and makes void/nonresolution risk important;no replacement announcement exists. Accepted:
```json
{"Autodromo Internacional do Algarve":0.46,"Autodromo Internazionale Enzo e Dino Ferrari":0.2,"Istanbul Park":0.09,"Nürburgring":0.06,"Mugello Circuit":0.04}
```
Sum .85,residual .15 replaces the earlier unjustified exhaustive sum1. Portimão's contingency role is not treated as a confirmed substitution.

All four additional literal API calls returned `Prediction recorded` once. **Parent accepted total:11.**

## Additional parent no-ops
- **q673971** retain Michigan .31/Georgia .31/North Carolina .22/Texas .12/Maine .04. Reuters/Straits Times reports MAGA Inc focus-group anti-communist messaging and possible paid advertising,but no committed first state buy/public expenditure announcement or corresponding FEC filing;Florida messaging relevance alone does not insert it into the distribution.
- q49405,q716751,q764491,q846721,q970733,q112235,q882554,q946660 contained profiles,commentary,legal/diplomatic context or a different event,not their exact public-appointment/official-result gate. No material revisions.

## Delegated reconciliation and final close
- Near term finished **7 reviewed/3 accepted/4 retained/8 searches**,no failures or duplicates. Exact near accepted:q279946 SK Hynix .63/Alibaba .34;q446236 Zhejiang .50/Fujian .37/Guangdong .055/Hainan .005/Guangxi .002;q66613 Zhejiang .42/Fujian .415/Guangdong .045/Hainan .005/Guangxi .002. These are recorded in the accepted manifest byte-for-value equivalent to authoritative records. Valid July8 bookbuild and achieved-evacuation/forecast reports used;visible July9 pricing/timeline articles excluded.
- Sports finished **29 reviewed/4 accepted/25 retained/6 searches**,no failures or duplicates. Exact sports accepted:q985440 Sinner .79/Djokovic .21;q742225 Sinner .58/Djokovic .12/Zverev .28/Fery .02;q846335 Gauff .29/Muchova .205/Noskova .25/Kostyuk .255;q607314 Schwarber .16/Ohtani .14/Alvarez .15/Witt .075. The daily authoritative records match `update-2026-07-08-sports.md`. Only completed Wednesday Wimbledon results and schedule/route evidence were used;France–Morocco,England–India series and other futures remain unresolved.
- The July9 nominal-gate qids all have effective forecasts:q107473 UCL .82;q199448 France .68/Morocco .32;q279946 above;q562262 England .985/India .005. Dates were not treated as outcomes.
- **18 accepted distributions** =11 parent +3 near +4 sports. `/predictions/2026-07-08.json` was independently reconciled before the final four parent submissions and by the exact validator afterwards;daily qids unique,all accepted qids active.
- Parent used **21 searches** (16 initial +four new-event searches +one Peru follow-up);near8;sports6;**whole-desk total35 targeted calls**. Empty/no-result calls were treated as no material evidence,not event impossibility.
- Final validator:
```text
CLOSE PASS date=2026-07-08; accepted=18; daily_unique=18; active=240; covered=240; lineage=252
```
Exact equality between `accepted-2026-07-08.json`,the July8 daily records and latest-per-qid lineage passed,with finite nonnegative values,1–5 real outcomes and sums<=1. All **240 active** questions covered;12 resolved records untouched. Safe to advance once.
