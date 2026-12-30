# Sports forecast review — 2026-06-30

## Scope, cutoff and audit

Assigned review only: **199448, 457239, 935518, 439898, 592683, 201629, 241292, 581542, 562262, 131869, 258607, 799550, 985440, 742225, 846335, 747581, 556116, 897546, 259947**, with **988210/971366** only if material. Read `market.csv` without modifying it, all six persisted prediction files with latest-wins reconciliation, and the June 29 sports ledger. The current local archive contains **53 eligible reports by `date_publish`: 52 dated June 29 and one dated June 30**. Its limited scope was not treated as a no-event result. Accepted evidence is publication-dated no later than **2026-06-30**.

**Submission ledger: 11 submitted and accepted verbatim — 199448, 935518, 439898, 201629, 241292, 581542, 258607, 799550, 985440, 742225, 846335.** Every payload has at most five real outcomes, nonnegative values and sum at most 1. q199448's four surviving Boston-route teams and q258607's three surviving title teams are now exhaustive and each sums to 1; other distributions deliberately retain unallocated live-field mass. **Submission failures: none. Research calls: 6 date-capped news searches out of the allowed 12; submissions are logged separately. No unchanged forecast was resubmitted to refresh age. No `next_day` call.**

## Accepted World Cup revisions — exact API payloads

### q199448 — Boston quarterfinal winner, sum 1.000

```json
{"France":0.64,"Canada":0.16,"Morocco":0.145,"Paraguay":0.055}
```

Germany and the Netherlands are eliminated and removed. France/Paraguay and Canada/Morocco are the two completed round-of-32 paths feeding the two relevant round-of-16 matches, so the four possible Boston quarterfinal winners are now exhaustive. France gains from its completed 3–0 win and a R16 matchup with Paraguay rather than Germany. Canada and Morocco retain separate live routes; Paraguay is a genuine named possibility rather than placeholder mass.

### q935518 — first/Dallas semifinal winner, sum 0.725

```json
{"France":0.38,"Spain":0.21,"Portugal":0.07,"Morocco":0.035,"Canada":0.03}
```

Germany and the Netherlands are removed, not carried as stale zero-avoidance candidates. France gains on completed advancement and the easier confirmed R16 opponent. Morocco and Canada receive modest real mass for their live Boston-to-Dallas routes; Spain and Portugal are unchanged on the Los Angeles side. Paraguay and other live Los Angeles-route teams remain in unallocated field mass. This remains the **July 14 first semifinal**, not the Atlanta semifinal or title market.

### q439898 — Atlanta semifinal winner, sum 0.780

```json
{"Argentina":0.3,"England":0.18,"Brazil":0.155,"Colombia":0.08,"Norway":0.065}
```

Norway's completed 2–1 win confirms the Brazil–Norway R16 and raises Norway from its pre-result 0.04. Brazil is trimmed modestly from 0.165 because the confirmed opponent is Haaland's in-form Norway, not because Brazil's previous win was reversed. Argentina/Colombia's separate route is not altered by the Boston results.

### q201629 — Golden Boot, sum 0.960

```json
{"Lionel Messi":0.36,"Kylian Mbappe":0.31,"Ousmane Dembele":0.08,"Erling Haaland":0.13,"Vinicius Junior":0.08}
```

Updated actual scorer ledger: **Messi 6, Mbappe 6, Haaland 5, Dembele 4, Vinicius 4**. Mbappe scored twice in France's win and now ties Messi; Haaland scored Norway's winner for his fifth. Dembele and Vinicius did not add goals in their most recent completed matches. Mbappe/Haaland gain materially; Dembele and Vinicius retain reduced-but-real live opportunities. This is the official Golden Boot at tournament conclusion, not a current-scorer award.

### q241292 — World Cup champion, sum 0.706

```json
{"France":0.23,"Argentina":0.163,"Spain":0.135,"England":0.097,"Brazil":0.081}
```

France gains after its completed 3–0 result and confirmed Paraguay R16. Brazil is trimmed slightly for the confirmed Norway opponent. Argentina/Spain/England retain their unresolved branches. Germany and the Netherlands were not named here; Norway and other live teams remain in substantial field mass. No semifinal or final is inferred from an R32 result.

### q581542 — Golden Ball, sum 0.845

```json
{"Lionel Messi":0.34,"Kylian Mbappe":0.225,"Lamine Yamal":0.075,"Ousmane Dembele":0.13,"Vinicius Junior":0.075}
```

Mbappe's two-goal dominant performance and confirmed continuation raise his tournament-performance case. Messi remains narrowly ahead despite no new match; Dembele still has a live France platform even though his scoreless match did not justify a scorer-style uplift. This remains a tournament-wide performance award, distinct from Golden Boot arithmetic. Eliminated players are not arbitrarily zeroed where completed tournament performances could still influence the award.

## Decisive World Cup evidence and routing

- **Paraguay 1–1 Germany after extra time; Paraguay won the shootout 4–3.** Julio Enciso headed Paraguay ahead in the 42nd minute; Kai Havertz equalised in the 52nd. Jose Canale scored the decisive sudden-death kick. Germany's Jonathan Tah had an extra-time goal disallowed after review. Paraguay advances to the R16 against France in Philadelphia on July 4. Sources: Al Jazeera, **June 29**, https://www.aljazeera.com/sports/2026/6/29/paraguay-shock-germany-in-shootout-win-for-one-of-all-time-world-cup-upsets (local index 0), and AP/CBS, **June 30**, https://www.cbsnews.com/boston/news/paraguay-germany-penalty-kicks-world-cup-1-1/ (local index 17). These are completed-match reports, not the previously seen 1–1 live score.
- **Netherlands 1–1 Morocco after extra time; Morocco won the shootout 3–2.** Cody Gakpo scored in the 72nd minute, Issa Diop equalised with a stoppage-time header, and Ismael Saibari converted the winning penalty after Yassine Bounou saved from Crysencio Summerville. Morocco faces Canada in Houston on Saturday/July 4. Sources: Reuters/Globe and Mail, **June 30**, https://www.theglobeandmail.com/sports/soccer/article-fifa-world-cup-morocco-netherlands-canada/ ; AP/Boston Globe, **June 30**, https://www.bostonglobe.com/2026/06/30/sports/world-cup-round-of-32-morocco-netherlands-game-score/ ; France 24, **June 30**, https://www.france24.com/en/sport/20260630-world-cup-2026-morocco-beat-netherlands-on-penalties-to-reach-round-of-16.
- **France 3–0 Sweden**, completed Tuesday, June 30. Mbappe scored just before half-time and in the 74th minute; Bradley Barcola scored in the 53rd. Michael Olise supplied the second and third assists. Mbappe moves from four to **six tournament goals, level with Messi**. France faces Paraguay in Philadelphia on July 4. Sources: AP, **June 30**, https://apnews.com/article/france-sweden-score-world-cup-ca2b876fbf1c4c879bfdb57bc1445989 , and AFP/Al Jazeera, **June 30**, https://www.aljazeera.com/sports/2026/6/30/mbappe-and-barcola-score-as-france-shine-in-2-0-world-cup-defeat-of-sweden .
- **Norway 2–1 Ivory Coast**, completed Tuesday, June 30. Antonio Nusa scored in the 39th minute, Amad Diallo equalised in the 74th, and Haaland scored the 86th-minute winner for his **fifth tournament goal**. Norway next plays Brazil in New York/New Jersey on Sunday/July 5. Sources: Reuters/Al Jazeera, **June 30**, https://www.aljazeera.com/sports/2026/6/30/norway-edge-ivory-coast-2-1-to-enter-world-cup-round-of ; CNN/KION, **June 30**, https://www.kioncentralcoast.com/sports/cnn-sports/2026/06/30/erling-haalands-late-winning-goal-sends-norway-through-to-round-of-16-eliminating-ivory-coast/.
- **Mexico–Ecuador was not treated as completed.** Accepted June 30 reports still described it as later on Tuesday. No result was inferred from schedules or live blogs, and no forecast uses an invented Mexico/Ecuador outcome.

## Accepted Women's T20 revisions — exact API payloads

### q258607 — Women's T20 World Cup champion, sum 1.000

```json
{"Australia":0.56,"England":0.35,"South Africa":0.09}
```

Australia is now an actual finalist; West Indies is eliminated and removed. Australia/England/South Africa are the three exhaustive surviving champions. Australia gains after a dominant semifinal but Perry's quad issue tempers the uplift. England and South Africa have not yet played their July 2 semifinal, so neither is promoted to finalist.

### q799550 — Player of the Tournament, sum 0.880

```json
{"Danni Wyatt-Hodge":0.34,"Ellyse Perry":0.2,"Shree Charani":0.09,"Beth Mooney":0.09,"Ashleigh Gardner":0.16}
```

Gardner rises specifically for **2–13 and 35 not out off 20, with official player-of-the-match honours in a completed semifinal**. Mooney enters for **61 not out off 36**, her second fifty of the tournament. Perry is trimmed for retiring hurt on 2 off seven with quad tightness, but remains a leading contender: ICC says her 185 runs are Australia's most and fourth-highest overall, and the captain expects her to be available for the final. Danni moves only slightly through redistribution while awaiting England's semifinal. Shree retains nonzero mass despite India's elimination; Shafali and other performers remain in unallocated field mass rather than being treated as placeholders or automatically zeroed.

## Decisive Women's T20 evidence

- **West Indies 125–7 (20 overs); Australia 127–2 (13 overs). Australia won by eight wickets** at The Oval on June 30 and faces England or South Africa in Sunday's Lord's final. Hayley Matthews made 30. Gardner took 2–13; Georgia Wareham took 2–17 and Sophie Molineux 2–30. Mooney finished 61 not out and Gardner 35 not out. Perry retired hurt at 64–2 after seven overs with a quad issue.
- Gardner was **player of the match**, which is evidence about her semifinal performance, not a claim that the tournament-wide award has already been decided. France 24/AFP quoted her acknowledging that she had not previously had the desired impact with the ball in this tournament, so the revision does not erase her quieter earlier matches.
- Sources: ICC official report, **June 30**, https://www.icc-cricket.com/media-releases/mooney-eases-austra
[...truncated]