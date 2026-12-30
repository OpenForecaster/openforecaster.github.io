# Sports update — evidence cutoff 2026-07-10 inclusive

## Scope, lineage and outcome

- Read current `market.csv` criteria, July 9 sports ledger and July 10 main-desk note. Merged every `/agent/predictions/*.json` latest-per-qid rather than using `market.csv.my_prediction` as lineage. All **32 scoped qids** were active/open with blank truth/options; resolved **q985440=Alexander Zverev** and **q446236=Zhejiang** were excluded from submissions.
- Parent's later July 9 q653425 record supersedes the sports ledger: retained latest is **Lyles .35/Tebogo .31/Bednarek .215/Levell .09, sum .965**, not `.36/.32/.225/.095`.
- **8 material revisions accepted:** q742225, q935518, q241292, q897546, q24813, q32938, q891014, q277746. **24 retained.** One initial identifier-format rejection for `q742225` created no prediction; retry used active ID `742225`. Eight successful calls used one active qid each, with unique qids and genuine 2–5 outcome payloads.
- Used **12/14** targeted `search_news` calls, each `max_results=10`, `to_date=2026-07-10`; all returned results. No `next_day`, native web, Git, direct prediction/accepted-file edits or authoritative-market edits.

## Local archive first and cutoff audit

Parsed `/agent/workspace/articles/2026/07/10/articles.jsonl` null-safely with `python -I` before any news search.

| Check | Count |
|---|---:|
| Total rows | 2,750 |
| Eligible by `date_publish <= 2026-07-10` | 2,661 |
| Future metadata excluded | 89 |
| Invalid JSON rows | 0 |
| Null publication dates | 0 |

Eligible July 10=2,183; July 9=392; earlier=86. Future-date rows were not used, including July 11 duplicates of Spain/Wimbledon reports even when their event described July 10; independently eligible AP/AFP/Reuters/local reports supplied the evidence instead. A visible-publication scan of priority eligible reports found no July 11 publication/update stamps. July 11/12/14/15 references below are scheduled fixture dates, not later evidence. Local scans found no July 10 MotoGP/Tour articles and no completed remaining World Cup QFs.

## Verified evidence and implications

- **Wimbledon men:** ATP/AP/Reuters/local July 10 reports verify **Zverev def. Fery 7-6(0), 6-2, 6-4** and **Sinner def. Djokovic 6-4, 6-4, 6-4**. Final is Sinner–Zverev Sunday July 12. Sinner has won nine straight meetings/14 straight sets; reporting lists him as a firm to overwhelming favorite, including FanDuel **-465**. q742225 is therefore finalist-only and calibrated near a no-vig conversion of that line, but does **not** infer the title.
- **Wimbledon women:** WTA/Sportstar timestamp-valid previews put Muchova–Noskova on **Saturday July 11**. There is no timestamp-valid completed final/champion; q846335 retained.
- **World Cup:** AP/Reuters/Irish Times verify **Spain 2-1 Belgium**: Fabian Ruiz 30', Charles De Ketelaere 41', Mikel Merino 88'. Spain meets France July 14. Golden Boot table remains Mbappe/Messi 8, Haaland 7, Kane 6, Dembele 5, Oyarzabal 4; neither Merino/Ruiz nor Lamine Yamal changed that leading group. France-Spain forecasting balanced France's perfect tournament and opening **-144** price against a separate Gato Mestre near-50/50 simulation; `.56/.44` is not a claimed semifinal result. Argentina–Switzerland and England–Norway remain July 11 fixtures, so no other QF winner is invented. England suspension/training doubts and Norway hotel reports are pre-match information, not a completed-QF trigger requiring another title redistribution.
- **German MotoGP:** Friday official-session reporting gives Practice **Marc Márquez P1 1:19.394, Raul Fernandez P2 +.166, Ogura P6, Bezzecchi P7, Jorge Martín P8**, all direct Q2. Raul also led FP1. This supports own-weekend form changes only; q897546 still resolves to Sunday's **main race**, not practice/Q2/qualifying/sprint. Nothing was transferred to Silverstone q259947.
- **Tour de France:** BBC/AP and contemporaneous reports verify stage-7 sprint form on July 10: **Merlier 1st, Wærenskjold 2nd, Girmay 3rd, Kanter 4th, Philipsen 5th, Pedersen 9th**; Kooij was blocked and did not contest the win. This follows Kooij's stage-5 win/Kanter-Merlier podium. Stage 11 is Vichy–Nevers on July 15, not yet run; revision preserves a larger residual for other sprinters.
- **Golf:** PGA Tour/AP/Irish Times verify McIlroy 65-66, nine under and a three-way Scottish Open midway lead with Jordan Smith/Tom Kim; Scheffler 68-72 missed his first cut in 78 starts/four years. Royal Birkdale's Open is a different event: q32938 receives only a modest form move, with Scheffler's own history of playing The Open well after Scottish struggles limiting the downgrade.
- **Hard courts:** Sportsnet/TNT/Punto de Break/Gazzetta/Marca establish Alcaraz's Montreal withdrawal, very gradual wrist rehabilitation and a conditional Cincinnati comeback target before the US Open. This is direct North-American hard-court/Cincinnati evidence, not a Wimbledon-form transfer. The Cincinnati plan is not medical clearance or a confirmed match result, so both q891014 and q277746 retain substantial match-rust/availability discount and open-field residuals.

## Accepted priors, exact payloads and literal API outputs

### q742225 — Wimbledon men's champion
- Prior: `{"Jannik Sinner":0.58,"Novak Djokovic":0.12,"Alexander Zverev":0.28,"Arthur Fery":0.02}`
- Accepted: `{"Jannik Sinner":0.79,"Alexander Zverev":0.21}`; sum 1.0 across the only two possible champions. Eliminated Djokovic/Fery removed. Next trigger: official final result.
```json
{"result":"Prediction recorded for question 742225: {'Alexander Zverev': 0.21, 'Jannik Sinner': 0.79}"}
```

### q935518 — first World Cup semifinal winner
- Prior: `{"France":0.65,"Spain":0.3,"Belgium":0.05}`
- Accepted: `{"France":0.56,"Spain":0.44}`; sum 1.0 across the only two possible winners. Belgium removed; France/Spain remain future semifinalists, not resolved winner. Next trigger: official July 14 result.
```json
{"result":"Prediction recorded for question 935518: {'France': 0.56, 'Spain': 0.44}"}
```

### q241292 — World Cup champion
- Prior: `{"France":0.35,"Argentina":0.205,"Spain":0.195,"England":0.125,"Norway":0.045}`
- Accepted: `{"France":0.3,"Argentina":0.205,"Spain":0.29,"England":0.125,"Norway":0.045}`; sum .965, residual **.035** for Switzerland/open real outcomes after Belgium elimination. Other QF teams unchanged. Next triggers: completed QFs/SFs/final.
```json
{"result":"Prediction recorded for question 241292: {'Argentina': 0.205, 'England': 0.125, 'France': 0.3, 'Norway': 0.045, 'Spain': 0.29}"}
```

### q897546 — German MotoGP main-race winner
- Prior: `{"Marc Márquez":0.5,"Jorge Martín":0.18,"Ai Ogura":0.11,"Raul Fernandez":0.06,"Marco Bezzecchi":0.055}`
- Accepted: `{"Marc Márquez":0.52,"Jorge Martín":0.15,"Ai Ogura":0.1,"Raul Fernandez":0.095,"Marco Bezzecchi":0.04}`; sum .905, residual .095. Raul gains for FP1/P2; Marc gains modestly for Practice P1; no session treated as race result. Next triggers: qualifying/sprint and official Sunday main-race classification only.
```json
{"result":"Prediction recorded for question 897546: {'Ai Ogura': 0.1, 'Jorge Martín': 0.15, 'Marc Márquez': 0.52, 'Marco Bezzecchi': 0.04, 'Raul Fernandez': 0.095}"}
```

### q24813 — Tour stage-11 winner
- Prior: `{"Olav Kooij":0.26,"Tim Merlier":0.19,"Jasper Philipsen":0.16,"Mads Pedersen":0.105,"Max Kanter":0.075}`
- Accepted: `{"Olav Kooij":0.2,"Tim Merlier":0.26,"Jasper Philipsen":0.14,"Mads Pedersen":0.09,"Max Kanter":0.085}`; sum .775, residual **.225** for Girmay, Wærenskjold and other real sprinters. Next triggers: further sprint form/withdrawals, then official stage-11 classification.
```json
{"result":"Prediction recorded for question 24813: {'Jasper Philipsen': 0.14, 'Mads Pedersen': 0.09, 'Max Kanter': 0.085, 'Olav Kooij': 0.2, 'Tim Merlier': 0.26}"}
```

### q32938 — Open Championship second-round leader
- Prior: `{"Scottie Scheffler":0.105,"Rory McIlroy":0.07,"Jon Rahm":0.06,"Tommy Fleetwood":0.045,"Viktor Hovland":0.04}`
- Accepted: `{"Rory McIlroy":0.09,"Scottie Scheffler":0.09,"Jon Rahm":0.06,"Tommy Fleetwood":0.045,"Viktor Hovland":0.04}`; sum .325, residual .675. Small form revision only, not Scottish leaderboard substitution. Next triggers: own-event draw/form and official R&A second-round leaderboard.
```json
{"result":"Prediction recorded for question 32938: {'Jon Rahm': 0.06, 'Rory McIlroy': 0.09, 'Scottie Scheffler': 0.09, 'Tommy Fleetwood': 0.045, 'Viktor Hovland': 0.04}"}
```

### q891014 — US Open men's champion
- Prior: `{"Jannik Sinner":0.53,"Carlos Alcaraz":0.3,"Alexander Zverev":0.09,"Ben Shelton":0.04,"Novak Djokovic":0.04}`
- Accepted: `{"Jannik Sinner":0.555,"Carlos Alcaraz":0.23,"Alexander Zverev":0.09,"Ben Shelton":0.04,"Novak Djokovic":0.04}`; sum .955, residual **.045**. Net effect of delayed/uncertain Alcaraz return; no grass result mechanically transferred. Next triggers: medical clearance, actual hard-court entries/results or official US Open result.
```json
{"result":"Prediction recorded for question 891014: {'Alexander Zverev': 0.09, 'Ben Shelton': 0.04, 'Carlos Alcaraz': 0.23, 'Jannik Sinner': 0.555, 'Novak Djokovic': 0.04}"}
```

### q277746 — player who defeats Djokovic at Cincinnati, conditional on a loss
- Prior: `{"Jannik Sinner":0.22,"Carlos Alcaraz":0.08,"Alexander Zverev":0.12,"João Fonseca":0.09,"Ben Shelton":0.07}`
- Accepted: `{"Jannik Sinner":0.22,"Carlos Alcaraz":0.05,"Alexander Zverev":0.12,"João Fonseca":0.09,"Ben Shelton":0.07}`; sum .55, residual .45. Direct availability/rust update only; no Cincinnati draw, opponent, loss or synthetic void outcome invented.
```json
{"result":"Prediction recorded for question 277746: {'Alexander Zverev': 0.12, 'Ben Shelton': 0.07, 'Carlos Alcaraz': 0.05, 'Jannik Sinner': 0.22, 'João Fonseca': 0.09}"}
```

Rejected preflight-format call (no stored duplicate/forecast): `{"result":"Error: question_id 'q742225' is not an active question in market.csv."}`

## Retained distributions and next material triggers

These are uncha
[...truncated]