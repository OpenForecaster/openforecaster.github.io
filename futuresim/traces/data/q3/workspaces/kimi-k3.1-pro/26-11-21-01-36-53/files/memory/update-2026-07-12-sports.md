# July 12 sports-desk review

Evidence cutoff **2026-07-12**. Host date was not used as an evidence date. No `next_day`, Git operation, manual prediction/market edit, or accepted-manifest edit was made.

## Scope, reconciliation and result

- July 11 scoped **37 active** sports qids. Excluding the now-resolved **q742225 = Jannik Sinner** and **q897546 = Marc Marquez** leaves **35 active descendants**. The explicitly requested **q935518**, handled by the sports desk on July 10 but omitted from the July 11 sports ledger, was also reviewed. Total reviewed: **36 active qids**, all verified `is_resolved=False` with blank ground truth in `market.csv`.
- Merged every dated prediction file chronologically, latest per qid. The July 11 sports ledger's q592683 value was not treated as authoritative because the parent subsequently replaced it; today's starting lineage correctly used `{"Spain":0.30,"Argentina":0.265,"France":0.24,"England":0.195}`.
- Result: **8 material updates accepted, 28 distributions deliberately retained, 0 failed submissions, 0 duplicate writes by this sports desk**. Every submission used one active **bare** qid, 1–5 real outcomes and a finite nonnegative distribution with sum <=1. Open fields retain genuine residuals; the four-team World Cup champion/playoff fields and the known semifinal pairings are exhaustive over their eligible outcomes. The separate near-desk q988210 overlap is documented below and is not represented as another sports write.
- This desk made **no submission** to resolved q742225/q897546 or parent-owned q981188/q617889, and made **no q163032 write**. Apart from q988210, whose overlap the coordinator identified as a scope-assignment error after my work, no near/geopolitical qid was submitted. The resolved questions' results or news were not used to write those resolved questions themselves.
- Sports post-call lineage, at the time of my close check: **19 prediction files**, **36/36 scoped active qids covered**, and exactly **8 July 12 sports records / 8 unique qids**, each matching its accepted payload. The other 28 match the retained table below. Subsequent cross-desk/parent reconciliation for q988210 is authoritative for the final controlling value, rather than this initial sports check being a global end-of-day uniqueness claim.

## Local archive and temporal checks

Parsed `/agent/workspace/articles/2026/07/12/articles.jsonl` with `python -I`: **2,066 valid JSON rows**, **1,992** with `date_publish <= 2026-07-12`; excluded 74 future-metadata rows (72 July 13, one July 19, one July 24). Read all **258** rows of `news-priority-2026-07-12.json`; its 86 broad scoped matches were treated as lexical triage, not validation. Sparse motorcycle/F1, entertainment/mile, unrelated-cricket, preview and already-played fixtures were not substituted for the actual question gates.

### Completed Argentina–Switzerland result (not a preview/live state)

- July 12 AP report syndicated by the [Korea Herald](https://www.koreaherald.com/article/10805998) and July 12 [Al Jazeera match report](https://www.aljazeera.com/sports/2026/7/12/argentina-defeat-switzerland-to-set-up-england-semifinal-at-world-cup-2026) establish **Argentina 3–1 Switzerland after extra time**.
- Scorers: **Alexis Mac Allister 10'**, heading in Messi's cross; **Dan Ndoye 67'** for Switzerland; **Julián Álvarez 112'**; **Lautaro Martínez** late in extra time. Breel Embolo was dismissed for a second yellow after the reviewed mistaken-identity incident. Messi therefore **assisted but did not score** and stayed on eight goals. Atlanta on July 15 is Argentina–England; Dallas on July 14 is France–Spain. No future result was inferred from these previews.

### Evidence used for material revisions

- **July 12 Opta Analyst, semifinal simulations:** [Opta](https://theanalyst.com/articles/world-cup-2026-semi-final-predictions-opta-supercomputer) gives advancement France **57.7%**/Spain **42.3%**, England **50.94%**/Argentina **49.06%**, and title chances France **34.05%**, Spain **23.45%**, England **21.94%**, Argentina **20.55%**. July 12 [RG](https://rg.org/en-ca/news/soccer/england-vs-argentina-world-cup-2026-preview-odds) qualification prices from seven sportsbooks put England at roughly 56–58% before removing overround; July 12 [SI](https://www.si.com/betting/france-vs-spain-odds-shift-with-world-cup-semifinals-set-les-bleus-remain-favorite) reports France -155/Spain +125, whose no-vig split is approximately 57.8/42.2. July 12 [Syracuse market roundup](https://www.syracuse.com/betting/2026/07/experts-update-world-cup-semifinal-odds-after-latest-messi-development.html), published 08:59 and updated 09:50, reports Polymarket France 39%, England 22%, Spain 20%, Argentina 19%. These are independent current calibrations, not actual semifinal results.
- **Golden Boot:** July 12 [Punch/FIFA standings report](https://punchng.com/fifa-confirms-mbappe-leads-messi-in-world-cup-golden-boot-race/) gives **Mbappé 8 goals/3 assists, Messi 8/2, eliminated Haaland 7, Kane and Bellingham 6/1, Dembélé 5/2**. FIFA ties break first on assists and then fewer minutes; Mbappé currently holds both advantages. The July 12 Syracuse roundup reports Mbappé 56%/59% and Messi 35%/34% on Polymarket/Kalshi, with Kane 4% and Bellingham 3%. This supports a larger Mbappé advantage without forcing the open field to sum to one.
- **Golden Ball no double count:** July 12 [Hindustan Times](https://www.hindustantimes.com/sports/football/forget-just-lionel-messi-and-kylian-mbappe-jude-bellingham-has-forced-his-way-into-the-golden-ball-race-101783823000425.html) calls Bellingham a strong third contender behind Mbappé and Messi, conditional on England advancing. His six goals and Norway brace were already incorporated on July 11, so q581542 was retained rather than boosted twice.
- **Golf:** July 12 [PGA Tour/AP](https://www.pgatour.com/article/news/daily-wrapup/2026/07/12/round-4-genesis-scottish-open-the-renaissance-club-recap-scores-leaderboard-wrapup) and [Irish Times/Reuters](https://www.irishtimes.com/sport/golf/2026/07/12/south-koreas-tom-kim-wins-scottish-open-rory-mcilroy-recovers-for-strong-final-round/) establish Tom Kim's closing 64 and two-shot Scottish Open win, McIlroy's closing 64/T7 and his statement that work remains before Thursday. July 12 [FanDuel](https://www.fanduel.com/research/the-open-golf-odds-who-are-the-favorites-for-the-2026-open-championship) lists McIlroy +700, Scheffler +750, Fleetwood +1400 and Rahm +2200 for the **four-round title**, not the halfway-leader gate. q32938 therefore receives only a measured candidate-list/form change: Tom Kim enters and Hovland returns to residual; no Scottish leaderboard or outright odds are copied as an R2 result.
- **British MotoGP:** July 12 [official MotoGP race report](https://www.motogp.com/en/news/2026/07/12/game-on-marc-marquez-pockets-perfect-sachsenring-weekend-to-ignite-title-charge/1076928) confirms Marc Marquez won by 1.996 seconds over Ai Ogura, Raul Fernandez was third and Jorge Martin fifth; Ogura has three straight Sunday podiums. [Official Aprilia/MotoGP medical update](https://www.motogp.com/en/news/2026/07/12/successful-surgery-for-bezzecchi-silverstone-the-target-for-return/1077859) says Bezzecchi's collarbone surgery succeeded and Silverstone is only a **hope/target**, with a definitive prognosis later. q259947 is adjusted modestly for current form and availability, not assigned Sachsenring's result and not confused with resolved German GP q897546.
- **England Test coach:** July 12 [iNews, 14:00](https://inews.co.uk/sport/cricket/england-sack-brendon-mccullum-andy-flower-replacement-4641266) reports **Andy Flower is the ECB's No. 1 choice** and that it is going “all out” to hire him; Langer, Flintoff, Morgan and Batty are alternatives. July 12 [BBC successor analysis](https://www.bbc.com/sport/cricket/articles/c0ly317wg32o) says the ECB will consider 6–10 names, could permit franchise commitments, identifies Flower/Trott prominently and notes Flintoff is not thought to be among the leading contenders. No permanent appointment has occurred. q988210 now names Flower/Langer but retains a .25 residual for Trott alternatives and omitted real candidates including Shastri, Kirsten, Batty, Dawson and Lehmann.
- **Other checked July 12 leads:** [AP](https://apnews.com/article/all-star-game-starting-pitchers-sanchez-cease-fcb2e716fce01c75726b8a4facf1db9c) confirms Cristopher Sánchez as NL All-Star starter; local July 12 AP/CBS reporting confirms Yordan Alvarez's AL-leading 31st homer. These do not materially turn a one-game MVP forecast into a season-award vote or a starting pitcher's award likelihood, so q607314 was retained. [AS](https://en.as.com/other_sports/carlos-alcaraz-injury-update-when-will-he-return-will-he-play-in-the-2026-us-open-f202607-n/), updated July 12 15:49 EDT, still reports light training, uncertain US Open participation and no confirmation; [Global Tennis News](https://www.globaltennisnews.com/carlos-alcaraz-us-open-injury-return-latest/) reports no announced decisive examination result. No medical clearance was invented and Alcaraz fields were not discounted a second time.

## Exact accepted payloads

| qid | Exact accepted outcomes | Sum / residual and material basis |
|---|---|---|
| **935518** | `{"France":0.58,"Spain":0.42}` | **1 / 0**. Fresh Opta and no-vig semifinal pricing converge at about 57.7–57.8% France, rather than the prior 56%. |
| **439898** | `{"Argentina":0.475,"England":0.525}` | **1 / 0**. Blend Opta's 49.06% Argentina with lower betting-market qualification estimates (roughly mid-40s); no actual semifinal score assumed. |
| **241292** | `{"France":0.36,"Spain":0.22,"Argentina":0.2,"England":0.22}` | **1 / 0**. Blend Opta's final-four title simulations with July 12 outright prediction/sportsbook markets; major corrections are Spain down and England up from stale bracket-implied weights. |
| **201629** | `{"Kylian Mbappe":0.545,"Lionel Messi":0.35,"Harry Kane":0.045,"Jude Bellingham":0.035,"Ousmane Dembele":0.015}` | **0.99 / 0.01**. Messi's verified scoreless quarterfinal, Mbappé's assists tiebreak and current Boot markets support a stronger two-man ordering; residual covers live unlisted scorers. |
| **592683** | `{"Spain":0.29,"Argentina":0.26,"England":0.24,"France":0.21}` | **1 / 0**. Updated semifinal-loss weights with an approximately balanced third-place playoff: Spain .58×.5, Argentina .525×.5, England .475×.5, France .42×.5, lightly rounded. Only the four surviving teams are eligible; actual semifinal losers remain unknown. |
| **32938** | `{"Rory McIlroy":0.09,"Scottie Scheffler":0.09,"Jon Rahm":0.06,"Tommy Fleetwood":0.045,"Tom Kim":0.03}` | **0.315 / 0.685**. Adds the timestamp-valid Scottish champion/current form candidate; replaces Hovland in the five-name list without confusing outright title prices with the exact R2-leader gate. |
| **259947** | `{"Marc Marquez":0.275,"Jorge Martin":0.2,"Marco Bezzecchi":0.14,"Ai Ogura":0.15,"Raul Fernandez":0.08}` | **0.845 / 0.155**. Marc/Ogura move up on completed form; Bezzecchi is discounted but not removed because Aprilia targets his return after the break. Residual includes Alex Marquez, Di Giannantonio, Acosta, Bagnaia and others. |
| **988210** | `{"Andy Flower":0.38,"Jonathan Trott":0.18,"Justin Langer":0.08,"Andrew Flintoff":0.07,"Eoin Morgan":0.04}` | **0.75 / 0.25**. First direct successor-preference reporting replaces the stale June 24 list. Flower is a target, not appointed; genuine alternatives remain unlisted in residual. |

Literal accepted API responses, in call order:

```json
{"result":"Prediction recorded for question 935518: {'France': 0.58, 'Spain': 0.42}"}
{"result":"Prediction recorded for question 439898: {'Argentina': 0.475, 'England': 0.525}"}
{"result":"Prediction recorded for question 241292: {'France': 0.36, 'Spain': 0.22, 'Argentina': 0.2, 'England': 0.22}"}
{"result":"Prediction recorded for question 201629: {'Kylian Mbappe': 0.545, 'Lionel Messi': 0.35, 'Harry Kane': 0.045, 'Jude Bellingham': 0.035, 'Ousmane Dembele': 0.015}"}
{"result":"Prediction recorded for question 592683: {'Spain': 0.29, 'Argentina': 0.26, 'England': 0.24, 'France': 0.21}"}
{"result":"Prediction recorded for question 32938: {'Rory McIlroy': 0.09, 'Scottie Scheffler': 0.09, 'Jon Rahm': 0.06, 'Tommy Fleetwood': 0.045, 'Tom Kim': 0.03}"}
{"result":"Prediction recorded for question 259947: {'Marc Marquez': 0.275, 'Jorge Martin': 0.2, 'Marco Bezzecchi': 0.14, 'Ai Ogura': 0.15, 'Raul Fernandez': 0.08}"}
{"result":"Prediction recorded for question 988210: {'Andy Flower': 0.38, 'Jonathan Trott': 0.18, 'Justin Langer': 0.08, 'Andrew Flintoff': 0.07, 'Eoin Morgan': 0.04}"}
```

Failed submission responses: **none**.

### Cross-desk q988210 reconciliation (coordinator-directed)

- The coordinator subsequently identified **q988210/q163032 as an inadvertent scope overlap**: both sports and near desks had reviewed them. Sports submitted only q988210, never q163032.
- The exact sports q988210 payload above was accepted and reflects the July 12 iNews 14:00 report naming Flower as the ECB's No. 1 target, the July 12 BBC 6–10-name candidate analysis, Trott's availability/interest and Langer/Morgan as alternatives. Flower stayed below .40 because he was targeted rather than appointed, Trott received .18 as a prominent fallback, and .25 remained with unlisted real candidates. Flintoff was limited to .07 because the BBC did not view him as a leading contender. These are the reasons for the sports distribution, not a claim that it must remain controlling.
- The coordinator reports that near independently used timestamp-valid **BBC/iPaper/Telegraph** evidence to put **Flower at .42 and include Rahul Dravid at .08**. Near's full distribution was not supplied to this desk and is not invented here.
- Per the coordinator, **no further sports submission will be made to q988210 or q163032**. The parent will select or rewrite q988210's final controlling forecast after all desk work stops. The literal sports response remains logged unchanged for provenance; its presence in the exact accepted table does not override the parent's reconciliation. All other sports decisions remain complete.

## Exact retained distributions (28 deliberate no-ops)

These are unchanged effective forecasts, not same-payload resubmissions.

| qid | Exact retained outcomes | Why no material July 12 write |
|---|---|---|
| 581542 | `{"Kylian Mbappe":0.32,"Lionel Messi":0.32,"Ousmane Dembele":0.115,"Erling Haaland":0.02,"Jude Bellingham":0.12}` | Bellingham's decisive brace/semifinal was already priced July 11; July 12 commentary confirms third-contender status rather than adding another performance. Residual .105. |
| 24813 | `{"Tim Merlier":0.325,"Olav Kooij":0.195,"Biniam Girmay":0.1,"Jasper Philipsen":0.13,"Mads Pedersen":0.075}` | Stage 9 Van der Poel breakaway win did not settle the future target sprint or establish a material sprinter withdrawal. Residual .175. |
| 524604 | `{"Szymon Marciniak":0.17,"Danny Makkelie":0.075,"Michael Oliver":0.1,"Clement Turpin":0.055,"Francois Letexier":0.04}` | Quarterfinal controversy is not a FIFA final appointment. Residual .56. |
| 653425 | `{"Noah Lyles":0.35,"Letsile Tebogo":0.31,"Kenneth Bednarek":0.215,"Bryan Levell":0.09}` | No official target 200m result/new own-event selection trigger. Residual .035. |
| 891014 | `{"Alexander Zverev":0.09,"Ben Shelton":0.04,"Carlos Alcaraz":0.23,"Jannik Sinner":0.555,"Novak Djokovic":0.04}` | Existing availability/rust discount retained; July 12 repeats uncertainty without announced scan/clearance/entry. Sinner's grass title is not mechanically converted to hard courts. Residual .045. |
| 277746 | `{"Alexander Zverev":0.12,"Ben Shelton":0.07,"Carlos Alcaraz":0.05,"Jannik Sinner":0.22,"João Fonseca":0.09}` | No Cincinnati draw or Djokovic completed-match loss. Conditional question voids if no qualifying loss; no synthetic void answer. Residual .45. |
| 372528 | `{"Jannik Sinner":0.565,"Carlos Alcaraz":0.12,"Alexander Zverev":0.195,"Novak Djokovic":0.045}` | July 11 direct Cincinnati availability update already incorporated; no achieved clearance/draw/result. Residual .075. |
| 418046 | `{"Jannik Sinner":0.25,"Carlos Alcaraz":0.11,"Alexander Zverev":0.14,"Taylor Fritz":0.095,"Ben Shelton":0.065}` | Conditional on Medvedev losing a completed Cincinnati match; no draw/loss or new medical fact. Residual .34. |
| 607314 | `{"Kyle Schwarber":0.2,"Yordan Alvarez":0.18,"Bobby Witt Jr.":0.095}` | Alvarez's 31st homer is form, not an All-Star game MVP event; Sánchez/Cease starting nods do not materially reorder one-game MVP hitters. Ohtani remains removed; residual .525. |
| 354508 | `{"Melissa Jefferson-Wooden":0.52,"Julien Alfred":0.38,"Ewa Swoboda":0.06}` | No new official Silesia women's 100m classification. Residual .04. |
| 805635 | `{"Atlanta Braves":0.33,"Los Angeles Dodgers":0.24,"New York Yankees":0.1,"Milwaukee Brewers":0.14,"Toronto Blue Jays":0.12}` | Skubal game reporting is not a completed trade/acquiring club; no-trade condition voids. Residual .07. |
| 920782 | `{"West Indies":0.36,"Pakistan":0.34,"Draw":0.3}` | No final Tarouba Test result; McCullum coaching news is unrelated. |
| 179451 | `{"Jayden Seales":0.28,"Shamar Joseph":0.26,"Alzarri Joseph":0.2,"Kemar Roach":0.12,"Jomel Warrican":0.14}` | No West Indies single-innings five-for in the exact target Test; women's Lord's reporting is unrelated. |
| 971366 | `{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}` | No Pakistan completed first-innings third-Test bowling figures. Residual .055. |
| 556116 | `{"George Russell":0.77,"Lewis Hamilton":0.225}` | Await official standings immediately after Belgium only; motorcycle Grand Prix reporting is unrelated. Residual .005. |
| 668636 | `{"Kimi Antonelli":0.48,"Lewis Hamilton":0.22,"George Russell":0.15,"Charles Leclerc":0.09,"Lando Norris":0.06}` | No material Italian GP own-event trigger. |
| 447470 | `{"Kimi Antonelli":0.56,"George Russell":0.16,"Lewis Hamilton":0.14,"Charles Leclerc":0.07,"Lando Norris":0.07}` | No material Azerbaijan GP own-event trigger. |
| 594916 | `{"Kimi Antonelli":0.39,"George Russell":0.21,"Lewis Hamilton":0.17,"Lando Norris":0.14,"Max Verstappen":0.09}` | No material Hungarian main-race trigger. |
| 48458 | `{"Kimi Antonelli":0.42,"Lewis Hamilton":0.21,"George Russell":0.17,"Lando Norris":0.09,"Max Verstappen":0.06}` | No material Spanish GP own-event trigger. Residual .05. |
| 475441 | `{"Kimi Antonelli":0.37,"George Russell":0.22,"Lewis Hamilton":0.16,"Lando Norris":0.14,"Max Verstappen":0.11}` | Hungarian FP3 had not occurred; no later session substitutes for that gate. |
| 669987 | `{"Kimi Antonelli":0.44,"Lewis Hamilton":0.2,"George Russell":0.17,"Charles Leclerc":0.08,"Max Verstappen":0.06}` | No material Dutch GP own-event trigger. Residual .05. |
| 674079 | `{"Dricus du Plessis":0.75,"Kamaru Usman":0.25}` | No official UFC Oklahoma City middleweight main-event result. |
| 906651 | `{"Hicham El Guerrouj":0.88,"Josh Kerr":0.07,"Jakob Ingebrigtsen":0.02,"Yared Nuguse":0.01,"Cole Hocker":0.01}` | No qualifying target-mile result; entertainment mentions are irrelevant. Residual .01. |
| 131869 | `{"Abhishek Sharma":0.27,"Tilak Varma":0.21,"Vaibhav Sooryavanshi":0.18,"Ishan Kishan":0.15,"Shreyas Iyer":0.12}` | Zimbabwe series starts July 23; India–England reporting is separate and bowling replacements do not reorder first-half-century batters. Residual .07. |
| 443143 | `{"Marta Kostyuk":0.29,"Leylah Fernandez":0.18,"Victoria Mboko":0.14,"Emma Raducanu":0.13,"Iva Jovic":0.12}` | No verified Noskova DC entry or material own-draw/form trigger. Residual .14. |
| 608158 | `{"Aryna Sabalenka":0.3,"Elena Rybakina":0.2,"Mirra Andreeva":0.17,"Iga Swiatek":0.16,"Linda Noskova":0.1}` | July 11 already added Wimbledon champion Noskova; July 12 champion profiles/ranking repeats are not another hard-court result. Residual .07. |
| 260735 | `{"Aryna Sabalenka":0.3,"Elena Rybakina":0.25,"Mirra Andreeva":0.16,"Iga Swiatek":0.14,"Linda Noskova":0.09}` | Separate Cincinnati weighting retained; no draw/own-event hard-court result. Residual .06. |
| 855662 | `{"Cincinnati Open":0.65,"US Open":0.18,"Mubadala Citi DC Open":0.01,"Mifel Tennis Open, Los Cabos":0.005}` | Cincinnati remains conditional target, not confirmed clearance; July 12 reports no decisive announced examination result. Residual .155 includes later/other confirmation paths. |

## Search ledger

Used exactly **14 targeted MCP `search_news` calls out of 16 allowed**, all with `max_results=10` and `to_date=2026-07-12`:

1. Argentina–England semifinal preview/odds/team news.
2. Golden Boot scoring and assists after Argentina–Switzerland.
3. Final-four outright and semifinal probabilities.
4. Alcaraz wrist, Cincinnati/US Open and hard-court prospects.
5. Golden Ball/Bellingham current award context.
6. Open Championship odds after the Scottish Open.
7. England Test coach successor candidates.
8. British MotoGP availability/form and Bezzecchi prognosis.
9. Open Championship second-round-leader-specific pricing (no direct half-way market found).
10. Cincinnati/US Open men's odds and hard-court context.
11. Noskova DC/Cincinnati/US Open entry and future-field reporting.
12. Alcaraz decisive examination/team announcement check (none announced).
13. MLB All-Star MVP, Alvarez and Sánchez context.
14. British MotoGP forward odds/predictions after Germany.

Local archive parsing is not included in that MCP count. No searches were used merely to justify age-only rewrites of unchanged late-season markets.

## Close verification

- Re-read `market.csv` after submissions: q742225 remains resolved to **Jannik Sinner**, q897546 to **Marc Marquez**; all 36 reviewed targets remain active.
- At the sports close check, before the coordinator's overlap message, re-read every prediction file: accepted payloads matched exactly once each in the July 12 sports scope; all 28 retained payloads matched the previous latest lineage. No same-qid sports duplicate, no >5 outcomes, no negative/NaN probability and no sum above 1. Final q988210 lineage is explicitly deferred to the parent's cross-desk selection/rewrite above.
- No write to `/agent/workspace/memory/accepted-2026-07-12.json`; no manual edit to `market.csv` or any file in `/agent/predictions/`; no `next_day` call.
