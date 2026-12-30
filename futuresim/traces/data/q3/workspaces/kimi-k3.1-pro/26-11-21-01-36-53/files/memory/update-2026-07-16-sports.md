# Sports desk ledger — 2026-07-16

## Scope, evidence, and result

- Evidence cutoff **2026-07-16 inclusive**. Used **20 targeted `search_news` calls**, all date-capped; no native web and no `next_day`. Local priority leads were screened across all sports qids, not treated as event proof by themselves.
- Chronological latest-wins across every prediction file plus current `market.csv` found **41 active, in-scope sports questions**, all with an effective forecast, blank ground truth, and valid 1–5-name distributions. Resolved **q524604 was excluded and not submitted**. Near/institutional and parent-owned qids were excluded.
- **7 accepted updates + 34 retains = 41 reviewed.** Seven submission calls, seven successes, zero failures, no duplicate calls, and no age-only writes. Accepted-only manifest: `/agent/workspace/memory/accepted-2026-07-16-sports.json`.

## Primary q32938 — Friday outright halfway leader

### Completed Round 1 and timing

The supplied **“Brown and Im share Open lead”** headline was an intraround snapshot, not the final first-round result. Later timestamped R&A/official Open, AP/PGA Tour, BBC, and theScore coverage shows that the first round **completed** after roughly 15 hours:

| Position | Player(s) | R1 | To par |
|---|---|---:|---:|
| 1 | **Jackson Suber** | **65** | **−5** |
| T2 | **Daniel (Dan) Brown; Sungjae Im** | **66 each** | **−4** |
| T4 | Bryson DeChambeau, Cameron Young, Robert MacIntyre, Francesco Molinari, Thomas Detry, Alex Smalley, Pierceson Coody, Ryan Gerard, MJ Daffue | **67 each** | **−3** |
| T13 group | Scottie Scheffler, Collin Morikawa, Si Woo Kim, Henrik Stenson and others | **68 each** | **−2** |

Rory McIlroy and Matt Fitzpatrick both shot **72 (+2)**, seven behind Suber, after Thursday's stronger afternoon wind. Tommy Fleetwood and Jon Rahm shot **69 (−1)**. Justin Rose shot 75 (+5). No unfinished late starter is being used as a completed score, and no R2 score or winner has been invented.

Friday tee times are local Royal Birkdale times unless noted: Suber **07:30**, Morikawa **09:36**, Young **09:58**, McIlroy/Fitzpatrick **10:09**, Detry **11:41**, MacIntyre **12:25**, **Im/Brown 12:47**, Scheffler/DeChambeau **15:04**, Fleetwood/Rahm **15:15**. Forecast morning wind is **4–8 mph, gusts 13 mph**, versus afternoon **10–15 mph, gusts 22 mph**. DataGolf reporting in VSiN estimated a 0.9-stroke Friday morning/afternoon split. Suber therefore has both a one-shot lead and an early benign-wave advantage; Young is the strongest early-wave chaser. Brown/Im and Scheffler/DeChambeau face the less favorable side.

The forecast prices the **outright leader after Friday's completed second round**, not Thursday's leader or eventual champion. Suber's low outright-title price is not treated as a halfway-leader probability. Recent Suber form, Brown's four consecutive missed cuts, Im's stronger baseline, Young's world-No.4/early-wave position, and Scheffler's three-shot deficit/late start inform the split. The **.535 residual** is meaningful and includes DeChambeau, Morikawa, Coody, MacIntyre, Detry and the rest of the field; it is not an invented outcome.

Accepted q32938: `{"Jackson Suber":0.18,"Cameron Young":0.105,"Sungjae Im":0.085,"Scottie Scheffler":0.055,"Daniel Brown":0.04}` (sum **.465**).

## Other accepted updates

| qid | Accepted outcomes | Sum | Material evidence and criterion |
|---|---|---:|---|
| 981188 | `{"Golden State Warriors":0.38,"Cleveland Cavaliers":0.35,"Philadelphia 76ers":0.13,"Miami Heat":0.1,"Minnesota Timberwolves":0.025}` | .985 | LeBron explicitly declined to announce at Fanatics Fest, so recruitment and timelines are not his public choice. Two timestamped July 16 market snapshots nevertheless moved sharply: Kalshi GSW 44/Cleveland 31 and Polymarket GSW 40/Cleveland 35. Blended with reporting that Cleveland remains the insider scenario to beat and Cleveland/Miami/Philadelphia the reporting focus, rather than copying viral Warriors recruitment. |
| 26225 | `{"Arsenal":0.62,"Chelsea":0.11,"Manchester United":0.075,"Bayern Munich":0.06,"Tottenham Hotspur":0.03}` | .895 | Romano/Jacobs reporting says Arsenal will accelerate, talks with Rogers' camp are advanced and Rogers remains the distinct top target. This is a modest conditional-transfer increase only. Personal terms/advanced talks are **not** a completed permanent Villa–Arsenal transfer; Villa's £100m–£130m fee gap remains. |
| 592683 | `{"France":0.64,"England":0.36}` | 1.000 | New direct **to-finish-third** FanDuel prices France −205/England +164 de-vig to **.6396/.3604**, correctly including extra time/penalties. Saliba's back injury and likely rotation/tired England alternatives limit any larger increase; predicted XIs are not official. |
| 201629 | `{"Lionel Messi":0.62,"Kylian Mbappe":0.36,"Harry Kane":0.01,"Jude Bellingham":0.005,"Ousmane Dembele":0.002}` | .997 | Messi/Mbappe remain **8 goals/4 assists vs 8/3**, with assists then minutes as tiebreakers. BBC confirms third-place goals count. FanDuel −200/+150 and Kalshi 62%/37% support the top-two reset. AP, BBC, The National and other tables retain **Dembele at five goals**, rejecting one inconsistent SI table saying six; Dembele/Oyarzabal retain only very long paths. |
| 581542 | `{"Lionel Messi":0.86,"Rodri":0.06,"Lamine Yamal":0.02,"Mikel Oyarzabal":0.015,"Kylian Mbappe":0.01}` | .965 | Fresh Golden Ball-specific prices — 1/8 and 1.12 at different books plus a reported Polymarket 90% — materially superseded the .56 prior. Messi's 8g/4a and two decisive semifinal assists underpin it. This is the media-voted tournament performance/prestige award, **not** the Golden Boot and not the annual Ballon d'Or. .14 remains outside Messi. |
| 855662 | `{"Cincinnati Open":0.8,"US Open":0.13,"Mubadala Citi DC Open":0.005,"Mifel Tennis Open, Los Cabos":0.001}` | .936 | Alcaraz has entered Cincinnati, will miss Canada, and BBC reports he intends Cincinnati as his April-wrist-injury comeback. This materially strengthens Cincinnati as his most recent intended return plan. Entry/organizer confirmation is not actual participation or universal personal medical clearance; Tennis365 noted he had not personally revealed a return date, so this is not made certain. |

## Retained 34 and dispositions

No forecast below was resubmitted merely because its file had aged.

| qid(s) | Effective forecast retained | Reason |
|---|---|---|
| **241292** | Spain .59 / Argentina .41 | Exact Spain–Argentina final remains. FanDuel trophy −150/+130 normalizes to about .58/.42, too close for a material rewrite. Yamal/Porro concerns have not become confirmed absences. |
| **674079** | Dricus du Plessis .70 / Kamaru Usman .30 | Market criterion is **UFC Oklahoma City**, whose official main event remains intact. Sherdog −275/+225 de-vigs to .704/.296, effectively the existing split. Other card injuries do not affect this bout. |
| **906651** | Hicham El Guerrouj .90 / Josh Kerr .07 / Yared Nuguse .015 / Hobbs Kessler .006 / Ethan Strand .003 | Actual field still includes Kerr, Nuguse, Kessler, Strand, Nathan Green and others; no Ingebrigtsen/Hocker entry was introduced. Kerr needs 2.21 seconds off 3:45.34 to pass 3:43.13 despite two pacers/Wavelight and favorable weather. New field/forecast details confirm rather than materially change the prior. |
| **556116** | George Russell .76 / Lewis Hamilton .24 | Exact exhaustive post-Belgium second-place field already excludes mathematically eliminated drivers. Norris' grid penalty does not change that set; no age update. |
| **805635** | Braves .28 / Cubs .23 / Rays .18 / Dodgers .13 / Astros .06 | July 16 reporting repeats the same conditional strongest-suitor cluster; no actual Skubal trade and no replacement of the five named clubs. Question remains void if Detroit does not trade him. |
| **449245, 970163** | Existing Pathirage/Nadeem/Chopra/Peters/Walcott distributions | New javelin material was absent; no arrival, entry, fitness or result update beyond July 15. |
| **108618, 160265, 770763, 875467, 617889, 450664** | Existing Guimarães/Watkins/Konsa/largest-fee/Vozinha/Emiliano Martínez distributions | No fresh completed trigger. In particular, proposed Rogers valuation/personal terms do not beat the completed Elliot Anderson benchmark, and unrelated transfer completions do not.resolve any of these. |
| **45561, 131869, 920782, 179451, 971366** | Existing gymnastics and cricket distributions | Sooryavanshi's 14/13/15 debut innings and selection-pressure story are retrospective and do not establish the Zimbabwe XI or first fifty. No new second-Test result, first-Test five-wicket haul, or third-Test Pakistan first innings was found; irrelevant keyword leads were ignored. |
| **668636, 447470, 594916, 48458, 475441, 669987** | Existing future-stage Formula One distributions | Belgian reports/grid penalties are not results in these questions' own future races/sessions. q556116 alone used the exact mathematical second-place analysis. |
| **653425, 354508** | Existing men's 200m and women's 100m distributions | Adeleke's European-qualifier story is unrelated to these fields; no material new own-event result or withdrawal. |
| **891014, 277746, 372528, 418046** | Existing US Open/Cincinnati and opponent distributions | Cincinnati entry does not prove match fitness, alter an unknown draw, or identify a conditional opponent. q855662 alone captures the newly confirmed intended comeback tournament. Sinner's five-Masters season and Alcaraz's long layoff keep title revisions unjustified today. |
| **443143, 608158, 260735** | Existing women's title distributions | No new material draw/form/entry evidence in the Alcaraz report or other current leads. |
| **259947** | Existing British MotoGP distribution | No new main-race result, entry or prognosis; unrelated Formula One leads ignored. |

The 34 retained qids are exactly: **241292, 674079, 906651, 556116, 805635, 449245, 970163, 108618, 160265, 770763, 875467, 617889, 450664, 45561, 131869, 920782, 179451, 971366, 668636, 447470, 594916, 48458, 475441, 669987, 653425, 354508, 891014, 277746, 372528, 418046, 443143, 608158, 260735, 259947**.

## Twenty-search ledger

1. Exact Brown/Im headline search (no result).
2. Open R1 scores, R2 tee times and weather.
3. LeBron actual decision/current teams and prices.
4. Rogers completed-transfer versus advanced-talks status.
5. Brown/Im/Scheffler reports and official late-R1 follow-up.
6. Open R2 odds and draw analysis.
7. UFC official card and du Plessis–Usman prices.
8. London mile actual entries, pacing and weather.
9. Completed Open R1 leaderboard and final late starters.
10. Spain–Argentina final odds, availability and form.
11. France–England direct third-place prices and team news.
12. Golden Boot/Golden Ball current race and odds.
13. Dembele goal-count conflict and third-place scoring rules.
14. Golden Ball-specific current odds.
15. Alcaraz Cincinnati entry/intended-return confirmation.
16. India–Zimbabwe/Sooryavanshi batting evidence (no result from broad formulation).
17. Exact Sooryavanshi selection article follow-up.
18. Skubal current suitors and no-trade status.
19. West Indies–Pakistan and England–Pakistan current results (no result).
20. Exact Royal Birkdale Friday wind forecast.

## Authoritative reconciliation

Actual accepted record checked at `/agent/workspace/predictions/2026-07-16.json`: **10 unique qids total** at reconciliation, comprising the **7 unique sports writes** above plus other-desk **q56802, q329053, q903529**. Those other-desk rows were not claimed in the sports manifest. Each accepted sports qid occurred exactly once and its stored outcomes exactly matched the sports manifest. A final latest-wins pass still covered all 41 active sports questions, had no duplicate qid within a prediction file, and found every sports payload valid with finite nonnegative real outcomes and sum ≤1.

No manual edit was made to `market.csv` or anything under `predictions/`. No Git activity. No parent close and no `next_day` call.
