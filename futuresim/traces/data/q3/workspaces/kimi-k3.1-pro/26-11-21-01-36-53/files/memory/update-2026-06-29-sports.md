# Sports forecast review — 2026-06-29

## Scope, cutoff and audit

Assigned review only: **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 131869, 258607, 799550, 985440, 742225, 846335, 747581, 556116, 897546, 259947**, with **988210/971366** only if material. Read current `market.csv`, all persisted prediction files (latest wins), the June 28 sports and main notes, and the June 29 local corpus/priority matches. Evidence is publication-dated no later than **2026-06-29**. The sole local row dated **2026-06-30**, the Straits Times fish-geneticist item at index 2013, is excluded despite the June 29 crawl date. No prediction record, market file, or other daily record is altered; no `next_day` call.

**Final submission ledger: 12 submitted and accepted — 199448, 439898, 241292, 201629, 581542, 985440, 742225, 846335, 562262, 897546, 259947, 971366.** Every API response repeated the exact submitted distribution recorded below. All payloads have at most five real named outcomes, nonnegative values and sums at most 1. Subtotals below 1 deliberately leave mass to other live candidates; q562262 alone sums to 1 because its outcome set remains England/India. **Failures: none. Date-capped MCP usage: 7 of the allowed 14.** No unchanged forecast was submitted merely to refresh age, and no unverified live-page score was treated as a completed result.

## Accepted revisions — exact API payloads

### q199448 — Boston quarterfinal winner, sum 0.910

```json
{"France":0.427,"Germany":0.18,"Netherlands":0.193,"Morocco":0.06,"Canada":0.05}
```

API accepted verbatim. Canada is confirmed through to match 90 against Netherlands/Morocco; South Africa is eliminated. Canada's previous 0.035 was a pre-R32 allocation. Fox Sports' June 28 pregame advance price was Canada -340 (about 77% raw implied), making a simple conditional update about 0.045; the dominant shot profile and Davies's return support only a modest further nudge to 0.05. Germany–Paraguay and Netherlands–Morocco receive no completed-result adjustment: the searches returned live pages, schedules or no result, not a verified finish. France–Sweden is scheduled June 30.

### q439898 — Atlanta semifinal winner, sum 0.765

```json
{"Argentina":0.3,"England":0.18,"Brazil":0.165,"Colombia":0.08,"Norway":0.04}
```

API accepted verbatim. Brazil is now confirmed in match 91 against Ivory Coast/Norway, one of the two round-of-16 games feeding Miami's quarterfinal and then Atlanta. The pregame Brazil -310 advance price (about 75.6% raw implied) conditions the prior 0.125 to about 0.165; the narrow late win does not justify treating Brazil as already through the next round. All other named teams retain their unresolved live branches; today's two completed matches do not touch Argentina/Colombia's Kansas City route.

### q241292 — World Cup champion, sum 0.668

```json
{"France":0.187,"Argentina":0.163,"Spain":0.135,"England":0.097,"Brazil":0.086}
```

API accepted verbatim. Brazil's 0.065 post-group Opta title rate is conditioned on confirmed advancement: 0.065 / approximately 0.756 from the June 28 pregame advance price gives 0.086. The difficult late win does not justify a larger uplift; there is no new full-tournament model. France/Argentina/Spain/England are unchanged pending their own results, and Netherlands/Germany/Colombia/Norway plus the remaining live field retain substantial unallocated mass.

### q201629 — Golden Boot, sum 0.945

```json
{"Lionel Messi":0.45,"Kylian Mbappe":0.18,"Ousmane Dembele":0.13,"Erling Haaland":0.08,"Vinicius Junior":0.105}
```

API accepted verbatim. Updated scorer ledger remains **Messi 6; Mbappe/Dembele/Vinicius/Haaland 4**. Brazil–Japan goals went to Casemiro and Martinelli, not Vinicius; he did have a 58th-minute attempt saved. Vinicius gains modestly for guaranteed continuation rather than an unsupported scorer increase: 0.105 is below a simple survival-only conditional update (about 0.113 from 0.085/0.756), reflecting the scoreless and difficult performance. Haaland and the other unplayed candidates retain their own live branches. Players whose teams are eliminated retain reduced-but-real tournament award opportunities where sufficient goals/performances could still prevail; no Japan/Germany speculation is used to zero anyone.

### q581542 — Golden Ball, sum 0.820

```json
{"Lionel Messi":0.36,"Kylian Mbappe":0.17,"Lamine Yamal":0.075,"Ousmane Dembele":0.135,"Vinicius Junior":0.08}
```

API accepted verbatim. Brazil's survival preserves Vinicius's tournament platform and earns a small increase, but he did not score and the performance was not Golden Ball dominant. Hindustan Times's June 29 account of FIFA's **attacking power ratings** lists Deniz Undav 8.36, Messi 8.34, Mbappe 8.13 and Vinicius 7.92, with Undav on three goals/two assists in only 86 substitute minutes. This is a performance rating, **not the Golden Ball vote**, so it does not justify replacing named candidates or demoting scoring leader Messi. Undav remains in field mass, as do eliminated players whose tournament-wide award chance is reduced rather than logically impossible.

### q985440 — first completed men's semifinal winner, sum 0.890

```json
{"Jannik Sinner":0.6,"Novak Djokovic":0.16,"Félix Auger-Aliassime":0.06,"Daniil Medvedev":0.055,"Alexander Zverev":0.015}
```

API accepted verbatim. This stays distinct from champion odds. Day-one survivors relevant to the current named set were Sinner (five sets, nail injury described by him as not serious), Djokovic (four sets in 3h12), Auger-Aliassime (straight sets) and Medvedev (6–1, 6–2, 6–4). Sinner is trimmed for the unusually difficult opener and minor physical caution; the other three gain modestly for survival, with Medvedev/FAA rewarded for efficiency. Zverev did not have a day-one result in the full table and is unchanged. No semifinal matchup or order is inferred from opening-round court scheduling.

### q742225 — Wimbledon men's champion, sum 0.860

```json
{"Jannik Sinner":0.56,"Novak Djokovic":0.11,"Alexander Zverev":0.1,"Taylor Fritz":0.055,"Ben Shelton":0.035}
```

API accepted verbatim. Sinner survives but drops modestly from 0.59 after twice trailing by a set, a 3h30 workload and a painful fall/nail injury; his own all-clear prevents a more aggressive downgrade. Djokovic's four-set win preserves rather than materially transforms his title case. Fritz rises 0.005 because confirmed lucky loser Dusan Lajovic replaces injured Jack Draper as Tuesday's opponent. Zverev/Shelton had no completed day-one result and retain their values. Other live players including FAA/Medvedev remain in the deliberately unallocated 0.140 field.

### q846335 — Wimbledon women's champion, sum 0.795

```json
{"Aryna Sabalenka":0.215,"Elena Rybakina":0.19,"Mirra Andreeva":0.15,"Iga Swiatek":0.14,"Coco Gauff":0.1}
```

API accepted verbatim. Sabalenka's straight-set opener earns a small increase; Andreeva also advances in straight sets and moves to 0.15. Gauff rises to 0.10 after a 6–2, 6–1 win ended her four-match grass losing run. Rybakina and defending champion Swiatek had no day-one result and stay unchanged. Raducanu's withdrawal affects unlisted field, not these five. Eliminated seeds and Raducanu/Draper withdrawals are not grounds for large automatic favourite inflation this early.

### q562262 — England–India T20 series winner, sum 1.000

```json
{"India":0.45,"England":0.55}
```

API accepted verbatim; the outcome set remains the true binary England/India. This is a small further adjustment, not another full Ireland-loss downgrade. Assistant coach Ryan ten Doeschate said India is prepared to persist with Sanju Samson and Abhishek Sharma, wants to give players a long run, and said Vaibhav Sooryavanshi must bide his time despite being ready. Thus the prospect of an immediate high-upside opening change is reduced; this is continuity guidance, not a claimed official July 1 XI. Reuters/AFP June 29 also confirms a five-T20 England tour beginning July 1 and acknowledges adaptation problems likely to carry into quicker English conditions. Stokes's Test retirement is irrelevant to this T20 series and not used here. Sources: https://www.hindustantimes.com/cricket/indias-vaibhav-sooryavanshi-strategy-youngster-s-debut-on-hold-as-a-management-firm-on-samson-abhishek-101782722379329.html and https://www.straitstimes.com/sport/disbelief-in-india-camp-after-ireland-debacle.

### q897546 — German MotoGP main-race winner, sum 0.870

```json
{"Marc Márquez":0.43,"Jorge Martín":0.15,"Ai Ogura":0.11,"Marco Bezzecchi":0.13,"Fabio Di Giannantonio":0.05}
```

API accepted verbatim. Bezzecchi rises from 0.075 to 0.13 specifically because the June 29 reports say CT/X-ray and extensive hospital investigations found no injury, he was cleared for discharge and returned home sore. This removes the worst injury scenario while retaining soreness/recovery and start uncertainty; it is not framed as confirmed Sachsenring participation. The other riders are unchanged from yesterday's completed Assen reassessment, and no sprint result is being substituted for the main race.

### q259947 — British MotoGP main-race winner, sum 0.840

```json
{"Marc Marquez":0.25,"Jorge Martin":0.21,"Marco Bezzecchi":0.2,"Ai Ogura":0.11,"Raul Fernandez":0.07}
```

API accepted verbatim. The same new Bezzecchi no-injury/discharge evidence supports restoring him from 0.15 to 0.20 for the later Silverstone race, where recovery time is greater. This is below yesterday's pre-Assen 0.27 because crash aftereffects and current form remain relevant; no unsupported all-clear for future race performance is assumed. No new Acosta evidence or other participation change was found, so the other four named values remain intact.

### q971366 — most England wickets in Pakistan's third-Test first innings, sum 0.945

```json
{"Gus Atkinson":0.335,"Jofra Archer":0.28,"Josh Tongue":0.255,"Shoaib Bashir":0.075}
```

API accepted verbatim. Stokes has now completed his final international after announcing retirement during the New Zealand Test; he cannot be England's bowler in the September Pakistan Test. His previous 0.12 is therefore removed rather than left as a stale candidate. Most is redistributed to the three current central seam alternatives in proportion to their prior ordering, with a small Bashir increase and unallocated mass retained for other selection possibilities. Atkinson, Archer and Tongue all appeared in the concluded New Zealand Test, so their places remain actual selection alternatives rather than hypothetical names. Sources: Khaleej Times/AFP June 28 retirement report and Hindustan Times June 29 completed England–New Zealand report above.

## Decisive local findings saved before further review

### Completed World Cup matches

- **Brazil 2–1 Japan**, completed June 29 in Houston. Kaishu Sano scored Japan's 29th-minute opener; Casemiro headed Brazil's 56th-minute equaliser from Gabriel Magalhaes's assist; substitute **Gabriel Martinelli scored the winner in the sixth minute of stoppage time**. **Vinicius Junior did not score and remains on four tournament goals.** Brazil advances to face Ivory Coast or Norway in East Rutherford on Sunday. Source: Al Jazeera, June 29, https://www.aljazeera.com/sports/2026/6/29/martinelli-scores-late-as-brazil-beat-japan-2-1-enter-world-cup-last-16. This was a completed-match report, not an inference from either site's live blog.
- **Canada 1–0 South Africa**, completed June 28, with a stoppage-time Stephen Eustaquio strike from the edge of the penalty area. Canada advances to the round of 16 against Netherlands or Morocco in Houston on July 4; South Africa is eliminated. Canada led 12–6 in shots and 7–1 on target; Alphonso Davies returned from the bench in the 75th minute. Sources: Khaleej Times/AFP June 28, https://www.khaleejtimes.com/sports/fifa-world-cup/canada-score-late-winner-to-advance-to-last-16-at-world-cup, and Hindustan Times/AP June 29, https://www.hindustantimes.com/sports/football/canada-earn-first-knockout-win-on-stoppage-time-goal-vs-south-africa-stephen-eustaquio-the-hero-101782699703236.html. These are new completed results relative to yesterday's forecast review.
- Match-90 is therefore **Canada v Netherlands/Morocco**; match-91 is **Brazil v Ivory Coast/Norway**. Brazil's Atlanta/champion branch remains live and Japan is eliminated. No Boston/Atlanta/champion adjustment treats a scheduled Germany–Paraguay, France–Sweden or Netherlands–Morocco fixture as finished without a separate completed result.

### Wimbledon day one and confirmed withdrawals

- **Jannik Sinner beat Miomir Kecmanovic 4–6, 6–3, 6–7(6), 6–2, 6–3** in 3h30. He slipped and injured a nail, with blood visible through his shoe, but completed the match and explicitly said the injury was not serious. This is a survival result with a modest physical/performance caution, not a withdrawal. Sources: Al Jazeera and Irish Times, June 29, https://www.aljazeera.com/sports/2026/6/29/sinner-and-sabalenka-answer-doubters-on-wimbledon-day-one and https://www.irishtimes.com/sport/tennis/2026/06/29/jannik-sinner-bloodied-during-fierce-five-set-victory-in-wimbledon-opener/.
- **Aryna Sabalenka beat Teodora Kostovic 6–2, 6–3; Mirra Andreeva beat Magda Linette 7–5, 6–4; Coco Gauff beat Tamara Korpatsch in under an hour**, ending a four-match grass losing run. Jessica Pegula beat Darja Vidmanova 7–5, 6–3; Naomi Osaka beat Elsa Jacquemot 6–1, 7–5; Jelena Ostapenko beat Harriet Dart. Sources: Al Jazeera June 29 above and Hindustan Times June 29 Gauff report, https://www.hindustantimes.com/sports/us-sports/coco-gauff-explains-viral-bad-bunny-moment-after-wimbledon-win-reveals-how-she-became-the-singers-background-dancer-101782759587156.html.
- Men's completed results in the June 29 Al Jazeera wrap: **Daniil Medvedev 6–1, 6–2, 6–4 over Marin Cilic; Hubert Hurkacz 6–4, 6–2, 7–6(7) over 11th seed Casper Ruud; Roman Safiullin over 12th seed Andrey Rublev in five sets (deciding-set tiebreak 14–12); Joao Fonseca 7–6(4), 6–4, 6–3 over Roberto Bautista Agut; Rafael Jodar 6–3, 6–3, 7–5 over Felix Gill; Michael Zheng over Cameron Norrie in five sets.** Seeded Ruud/Rublev/Norrie losses eliminate unlisted field candidates, not a basis to pretend the entire title field has collapsed.
- **Emma Raducanu withdrew before playing** after a final scan showed a stress fracture in her lower right leg. **Jack Draper withdrew before playing Taylor Fritz** because of a recurrence of his left-arm injury and was replaced by lucky loser **Dusan Lajovic**. Sources: Reuters/Straits Times June 29, https://www.straitstimes.com/sport/tennis/injured-draper-follows-raducanu-out-of-wimbledon-without-hitting-a-ball; Hindustan Times June 29 Raducanu and Draper reports. Draper was not in the named forecasts; his withdrawal directly removes a difficult scheduled first-round opponent for Fritz rather than creating a Fritz withdrawal.
- The day-one Straits Times page at https://www.straitstimes.com/sport/tennis/wimbledon-day-one7 is retained as the contemporaneous schedule source, but its pre-match order of play is **not** used as a result for Wu–Djokovic, Auger-Aliassime–Shevchenko or any other unreported finish. q985440 remains the winner of the **first completed semifinal**, not generic champion odds.

### Cricket and motorsport checks awaiting adjudication

- Local June 29 coverage confirms Stokes's international retirement and England's series loss to New Zealand, while some commentary urges McCullum's dismissal. This must be separated from an official permanent-coach appointment for q988210. Stokes is directly material as a named future England bowler in q971366.
- Local India–England coverage contains selection advice and post-Ireland autopsy material; an expert demanding Vaibhav Sooryavanshi's selection is not an actual XI or official squad change. q562262's outcome set remains England/India; q131869 is a separate Zimbabwe-series first-fifty question.
- No new June 29 **local** MotoGP medical/participation headline was found for Bezzecchi or Acosta. A subsequent targeted, date-capped MCP check did find decisive Bezzecchi news: Moto.it's June 29 Assen debrief says that after extensive Groningen hospital investigations Bezzecchi returned home **sore but without injury** (`dolorante ma indenne`). Motorcycle Sports' June 29 report independently says CT/X-ray examinations found no injury, he was cleared for discharge, and returned to Italy. Sources: https://www.moto.it/MotoGP/motogp-2026-dopogp-dolanda-ad-assen-aprilia-spadroneggia-ma-bez-va-ko-in-diretta-oggi-alle-18-video.html and https://motorcyclesports.net/ja/the-30-seconds-motogp-didnt-show-what-really-happened-to-bezzecchi-after-the-assen-crash-and-why-the-broadcast-made-the-right-call-ja/. This materially reduces catastrophic-injury risk but is not yet an official German GP entry confirmation; soreness and subsequent participation uncertainty remain. No new Acosta recovery evidence was returned.

## Additional completed Wimbledon results and search ledger

- BBC June 29 confirms **Novak Djokovic beat Wu Yibing 6–4, 5–7, 6–4, 6–4** in 3h12, fending off six break points in the fourth set; he next plays Stefanos Tsitsipas: https://www.bbc.co.uk/sport/tennis/articles/cn596n3q09vo. Mundo Deportivo's June 29 complete day-one table separately confirms **Félix Auger-Aliassime beat Aleksandr Shevchenko 6–3, 6–1, 6–4**, as well as all Sinner/Medvedev/Djokovic results above: https://www.mundodeportivo.com/tenis/wimbledon/20260629/1004200933/resultados-hoy-wimbledon.html. It also gives **Coco Gauff 6–2, 6–1** and **Tsitsipas 6–1, 6–4, 6–2 over Hugo Gaston**.
- Zverev, Fritz, Shelton, Rybakina and defending champion Swiatek were **not results in that completed day-one table**; no result or withdrawal is invented for them. Sinner, Djokovic, Medvedev and Auger-Aliassime survived in the half relevant to q985440's current named set; q985440 will not simply copy q742225.
- MCP usage so far: **7 calls** in this review. (1) Round-of-32 odds/schedule established Sunday's Canada fixture and Monday's Brazil, Germany and Netherlands fixtures; (2) Germany targeted result search returned live/pre-match pages only, including a 1–1 second-half score, which is expressly **not** being promoted to a completed outcome; (3) Netherlands targeted completed-result search returned no articles; (4) Germany scorer/result follow-up still provided no verified final result; (5) Wimbledon full day-one results returned BBC/Mundo Deportivo above; (6) India–England official lineup search returned no articles; (7) MotoGP targeted medical search returned Bezzecchi's no-injury discharge above. **Search stopped at 7 calls; no broad follow-up sweep was run.**

## Complete result status used for routing

| Competition | Completed results accepted by the June 29 cutoff | Result not inferred |
|---|---|---|
| Men's World Cup round of 32 | **Canada 1–0 South Africa** (Eustaquio stoppage time); **Brazil 2–1 Japan** (Sano 29; Casemiro 56; Martinelli 90+6) | No verified final accepted for Germany–Paraguay or Netherlands–Morocco. Their live scores/previews are excluded. France–Sweden and all later fixtures remain future. Only these two completed knockout-result sets drove route revisions. |
| Wimbledon men, assigned-candidate-relevant day-one outcomes | Sinner 4–6, 6–3, 6–7(6), 6–2, 6–3 Kecmanovic; Djokovic 6–4, 5–7, 6–4, 6–4 Wu; FAA 6–3, 6–1, 6–4 Shevchenko; Medvedev 6–1, 6–2, 6–4 Cilic. Other checked seed eliminations: Hurkacz over Ruud 6–4, 6–2, 7–6(7); Safiullin over Rublev 6–4, 6–7(6), 3–6, 6–3, 7–6(14–12); Zheng over Norrie 6–7(7), 6–2, 6–7(2), 6–3, 7–6(10–4); Quinn over 14th seed Darderi; Carreno Busta advanced when Shapovalov retired | No result invented for Zverev, Fritz or Shelton. Draper withdrew before the Fritz match and Lajovic is the replacement. No first-round court order is treated as semifinal order. |
| Wimbledon women, assigned-candidate-relevant day-one outcomes | Sabalenka 6–2, 6–3 Kostovic; Andreeva 7–5, 6–4 Linette; Gauff 6–2, 6–1 Korpatsch; Pegula 7–5, 6–3 Vidmanova; Osaka 6–1, 7–5 Jacquemot; Bencic 6–2, 6–1 Stojsavljevic | No result invented for Rybakina or defending champion Swiatek. Raducanu withdrew with a lower-right-leg stress fracture; this is not a played loss. |

The **complete June 29 day-one men's and women's tables**, including all field results beyond the assigned candidates, were retrieved from Mundo Deportivo's dated report linked above rather than extrapolating from the earlier partial schedule. Those full tables confirm no additional Sinner/Djokovic/FAA/Medvedev/Sabalenka/Andreeva/Gauff result was missed; full scores for the outcomes material to these forecasts are recorded in the table.

## Reviewed no-ops — exact effective distributions, not resubmitted

| qid | Exact retained distribution | June 29 decision |
|---|---|---|
| **457239** | `{"Argentina":0.496,"Colombia":0.179,"Switzerland":0.105,"Australia":0.06,"Ghana":0.045}` | No completed round-of-32 result in the Kansas City branch. Canada is not on this route; Brazil/Japan does not touch Argentina, Colombia, Switzerland, Australia or Ghana. No stale Portugal restoration and no result guessed for later fixtures. |
| **935518** | `{"France":0.28,"Spain":0.21,"Germany":0.06,"Netherlands":0.1,"Portugal":0.07}` | First/Dallas semifinal remains Boston v Los Angeles paths. Neither Germany nor France nor Netherlands has an accepted completed result today; Canada's small field-mass improvement on the Boston side does not warrant changing all five named final-reaching values. Portugal stays live on the Los Angeles branch. |
| **592683** | `{"Argentina":0.09,"France":0.08,"Spain":0.07,"England":0.055,"Portugal":0.045}` | No semifinal, semifinal loser or third-place playoff participant exists. Confirmed R32 survival does not make Brazil/R32 losers third-place playoff teams; title probability was not blindly propagated into this distinct market. |
| **131869** | `{"Abhishek Sharma":0.25,"Sanju Samson":0.15,"Ishan Kishan":0.16,"Shreyas Iyer":0.14,"Tilak Varma":0.23}` | Still the separate first Indian fifty in the **Zimbabwe** series. No Zimbabwe XI/squad or fifty exists. Ten Doeschate's England-tour continuity comments and columns advocating Rajat Patidar/Vaibhav Sooryavanshi are not an official Zimbabwe selection change. |
| **258607** | `{"Australia":0.44,"England":0.39,"South Africa":0.11,"West Indies":0.06}` | Four actual semifinalists remain exhaustive; Australia–West Indies is June 30 and England–South Africa July 2. No June 29 semifinal result. |
| **799550** | `{"Danni Wyatt-Hodge":0.35,"Ellyse Perry":0.23,"Shree Charani":0.11,"Shafali Verma":0.1,"Ashleigh Gardner":0.075}` | No new tournament match or official Player-of-the-Tournament announcement. Eliminated Indian players retain possible award opportunities but were not arbitrarily zeroed yesterday or today. |
| **747581** | `{"Andrea Kimi Antonelli":0.42,"Lewis Hamilton":0.1,"George Russell":0.27,"Lando Norris":0.035,"Max Verstappen":0.12}` | Austrian classification was fully incorporated yesterday. No Silverstone practice, qualifying, sprint, reliability or main-race result exists; generic Ferrari/McLaren challenge commentary is not a fresh completed result. |
| **556116** | `{"Lewis Hamilton":0.22,"George Russell":0.62,"Kimi Antonelli":0.075,"Charles Leclerc":0.045,"Lando Norris":0.015}` | Russell's current second-place standing and 40-point deficit to Antonelli were incorporated yesterday. Britain/sprint and Belgium remain; no new official post-race points table today, so no standings revision. |
| **988210** | `{"Ravi Shastri":0.28,"Jonathan Trott":0.25,"Andrew Flintoff":0.23,"Eoin Morgan":0.14,"Gary Kirsten":0.1}` | Stokes's completed retirement and England's 2–1 home-series loss increase pressure on the regime but do not identify a successor. Harmison's June 29 opinion that McCullum should leave is commentary, not ECB action or a new candidate. McCullum's BBC account of trying to dissuade Stokes contains no resignation or replacement. No official appointment/permanent-coach shortlist justifies changing the conditional candidate ordering. |

## Remaining dated source ledger and carry-forward

1. **FOX Sports, June 28:** pregame R32 advance prices (Canada -340, Brazil -310) used only for conditional route updates: https://www.foxsports.com/stories/soccer/2026-world-cup-round-32-odds.
2. **Al Jazeera, June 29 schedule:** confirms the day's three remaining fixtures and pre-match Opta values; useful for mapping/schedule only, not for treating Germany/Netherlands as completed: https://www.aljazeera.com/sports/2026/6/29/fifa-world-cup-round-of-32-schedule-predictions-and-latest-news.
3. **Hindustan Times, June 29:** FIFA attacking power ratings and Messi/Mbappe/Undav/Vinicius context, distinguished from actual Golden Ball criteria: https://www.hindustantimes.com/sports/football/lionel-messi-denied-top-billing-in-fifas-world-cup-rankings-despite-record-breaking-group-stage-show-101782741579554.html.
4. **BBC, June 29:** Djokovic 6–4, 5–7, 6–4, 6–4 Wu, linked above.
5. **Mundo Deportivo, June 29:** complete men's/women's day-one result tables, linked above.
6. **Reuters/Straits Times, June 29:** Draper withdrawal/Lajovic replacement and Raducanu confirmation, linked above.
7. **Hindustan Times, June 29:** India opening-pair continuity and Vaibhav waiting; England-tour autopsy; Harmison/McCullum commentary; completed England–New Zealand series, all linked in their respective sections.
8. **Moto.it and Motorcycle Sports, June 29:** Bezzecchi no-injury/discharge reports, linked above.

Next material triggers only: a verified Germany/Netherlands final or later completed R32 winners; official updated scorer cards; the next Wimbledon result/withdrawal and actual semifinal order; an official England/India XI rather than selection advocacy; a real Women's T20 semifinal; official MotoGP participation confirmation or new Acosta recovery information; and an ECB permanent-coach announcement or genuinely new candidate shortlist. No automatic resubmission is needed merely to refresh forecast age.
