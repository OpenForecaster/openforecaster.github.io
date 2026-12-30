# Tennis/cricket review — simulated 2026-06-29

Scope: exactly **985440, 846335, 742225, 258607, 799550**. Read the June 29 daily files, June 28 review, and each current prediction and exact resolution criterion in `/agent/workspace/market.csv`. Used **16/16 news searches**, all capped `to_date=2026-06-29`; no evidence published after June 29 was used. Rechecked the precise criteria for both changed qids immediately before submission. No `next_day` call and no edits to `market.csv` or `predictions/`.

## Submission outcome

- **CHANGED, ACCEPTED: 985440 and 742225**, one successful call for each qid.
- **UNCHANGED, NO CALL: 846335, 258607, 799550.**
- No tool errors, duplicate calls, or cosmetic submissions. Every submitted distribution has five concrete allowable full-name outcomes and sum <=1.0.

### Exact accepted payloads

- **985440:** `Prediction recorded for question 985440: {'Jannik Sinner': 0.56, 'Novak Djokovic': 0.17, 'Felix Auger-Aliassime': 0.06, 'Daniil Medvedev': 0.025, 'Alexander Zverev': 0.04}`
- **742225:** `Prediction recorded for question 742225: {'Jannik Sinner': 0.55, 'Alexander Zverev': 0.12, 'Novak Djokovic': 0.1, 'Taylor Fritz': 0.08, 'Ben Shelton': 0.04}`

## Wimbledon — completed June 29 first-round evidence

Reuters/Straits Times (**June 29**) and the contemporaneous completed-results table report:
https://www.straitstimes.com/sport/tennis/sinner-survives-wimbledon-scare-grim-day-for-british-hopes
https://www.mundodeportivo.com/tenis/wimbledon/20260629/1004200933/resultados-hoy-wimbledon.html

- **Jannik Sinner beat Miomir Kecmanovic 4-6, 6-3, 6-7(6), 6-2, 6-3** in 3h30. He trailed two sets to one, had two falls, briefly clutched his left hip and had blood on his shoe from a broken toenail. Sinner explicitly called the foot issue not serious and said he escaped the fall without lasting damage. He moved naturally through the closing sets, won them 6-2, 6-3 and hit 31 aces. This is a real form/durability warning, but **not proof of a lasting injury**. CNA (June 29): https://www.channelnewsasia.com/sport/sinner-says-he-was-lucky-escape-unscathed-after-wimbledon-fall-6219601 . He next faces Nuno Borges.
- **Novak Djokovic beat Wu Yibing 6-4, 5-7, 6-4, 6-4** in 3h12. He called it challenging and said he was happy but “not the freshest”; he next plays Stefanos Tsitsipas. BBC (June 29): https://www.bbc.co.uk/sport/tennis/articles/cn596n3q09vo . No lasting injury was established by this match.
- **Felix Auger-Aliassime beat Alexander Shevchenko 6-3, 6-1, 6-4** in 1h34 without facing a break point; **Daniil Medvedev beat Marin Cilic 6-1, 6-2, 6-4**. SRF (June 29): https://www.srf.ch/sport/tennis/grand-slam-turniere/wimbledon-1-runde-maenner-djokovic-kaempft-sich-durch-rublew-und-ruud-scheitern .
- Andrey Rublev lost in five to Roman Safiullin and Casper Ruud lost in straight sets to Hubert Hurkacz. These actual eliminations remove two possible top-half routes but do not change the semifinal ordering.
- Women: **Aryna Sabalenka beat Teodora Kostovic 6-2, 6-3; Coco Gauff beat Tamara Korpatsch 6-2, 6-1; Mirra Andreeva beat Magda Linette 7-5, 6-4.** SRF (June 29): https://www.srf.ch/sport/tennis/grand-slam-turniere/wimbledon-1-runde-frauen-sabalenka-gauff-und-andrejewa-souveraen-chwalinska-scheidet-aus . No result was assigned to Iga Swiatek or Elena Rybakina from the June 29 completed list.

### Withdrawals and route effects

- **Jack Draper withdrew June 29** with a recurrence of bone bruising in his serving/left arm, before his scheduled June 30 opener against Taylor Fritz. Serbian lucky loser **Dusan Lajovic** replaced him, giving Fritz a substantially easier route into round two. BBC: https://www.bbc.com/sport/tennis/articles/c9821er1yg2o ; Reuters/The Star: https://www.thestar.com.my/sport/tennis/2026/06/29/tennis-injured-draper-follows-raducanu-out-of-wimbledon-without-hitting-a-ball .
- **Emma Raducanu's June 28 withdrawal** was for a stress fracture in her lower right leg. Lucky loser Darja Semenistaja replaced her and then lost to Antonia Ruzic on June 29. This slightly improves the landscape around Sabalenka's possible third-round path but is not a new leading-contender injury.
- The withdrawal audit also records previously known pre-draw exits, including Carlos Alcaraz (wrist) and Victoria Mboko, rather than treating them as new June 29 shocks. Denis Shapovalov, Luca van Assche and Camilo Ugo Carabelli retired from opening matches; none is a listed title leader. No new withdrawal involving Sabalenka, Rybakina, Swiatek, Andreeva, Gauff, Zverev, Djokovic, Fritz or Shelton was established. Withdrawal list (June 29): https://www.tennis365.com/tennis-features/wimbledon-withdrawals-retirements-22-players-out-jack-draper .

### Exact men's semifinal bracket/order check for 985440

The exact criterion is the **winner of the first men's semifinal completed**, not simply the player most likely to reach a final.

- Sky's **June 26** full draw keeps Sinner/Medvedev in quarter 1 and Auger-Aliassime/Djokovic in quarter 2 of the **top half**, so those four can produce only one finalist, through one top-half semifinal. Zverev, Fritz and Shelton are in the **bottom half**. https://www.skysports.com/tennis/news/32498/13557566/wimbledon-2026-mens-draw-schedule-results-including-jack-draper-jannik-sinner-and-novak-djokovic ; ATP (June 26) independently confirms Sinner and Djokovic share a half: https://www.atptour.com/en/news/sinner-wimbledon-2026-rankings-projection .
- AP (**June 22**) and BBC (**June 25**) verify that both men's semifinals are Friday **July 10**, but neither maps the top/bottom semifinal to first or second on Centre Court. https://apnews.com/article/wimbledon-tennis-guide-9a029e3751badaa72ba221c6ed179e1a ; https://www.bbc.com/sport/tennis/articles/ckg5ny1vy5ro .
- A generic June 10 schedule lists “Semi-Final 1” at 13:30 and Semi-Final 2 afterward, but supplies no participants or bracket-half mapping. Searches found **no official first/second semifinal order as of June 29**. It would therefore be wrong to claim that Sinner's top-half semifinal is officially first. The previous review's historical caution remains material: the top half played first in 2024, but the bottom half played first in 2025.

### 985440 — first men's finalist: CHANGED, ACCEPTED

Old: `{"Jannik Sinner":0.59,"Novak Djokovic":0.18,"Felix Auger-Aliassime":0.055,"Daniil Medvedev":0.025,"Alexander Zverev":0.04}` (sum 0.89).

New: `{"Jannik Sinner":0.56,"Novak Djokovic":0.17,"Felix Auger-Aliassime":0.06,"Daniil Medvedev":0.025,"Alexander Zverev":0.04}` (sum **0.855**).

Rationale: measured reductions for Sinner's inefficient/physical opener and Djokovic's four-set, not-freshest outing, not an injury collapse; a small FAA increase after his controlled straight-set win. Medvedev's easy win preserves his small explicit share. Zverev remains the named bottom-half example because his first-round match was not a completed June 29 result. The **0.145 residual** covers other genuine semifinal winners and, importantly, the unresolved possibility that the bottom-half semifinal is played or completed first.

### 742225 — men's champion: CHANGED, ACCEPTED

Old: `{"Jannik Sinner":0.58,"Alexander Zverev":0.12,"Novak Djokovic":0.11,"Taylor Fritz":0.06,"Ben Shelton":0.04}` (sum 0.91).

New: `{"Jannik Sinner":0.55,"Alexander Zverev":0.12,"Novak Djokovic":0.10,"Taylor Fritz":0.08,"Ben Shelton":0.04}` (sum **0.89**).

Rationale: Sinner stays clear favorite and receives only a three-point reduction because his movement and serving were strong late and he denied a serious foot/hip injury. Djokovic receives a one-point reduction after an arduous return to tour play; Rublev's elimination is an offsetting route positive. Fritz gains two points because Draper's confirmed withdrawal replaces the draw's most dangerous Fritz opener with Lajovic. Zverev and Shelton had no verified June 29 result and stay unchanged. The **0.11 residual** retains Auger-Aliassime, Medvedev, de Minaur, Cobolli, unexpected champions and all other live players; Draper is not retained as an active route.

### 846335 — women's champion: UNCHANGED, NO CALL

Current: `{"Aryna Sabalenka":0.23,"Elena Rybakina":0.19,"Iga Swiatek":0.15,"Mirra Andreeva":0.11,"Coco Gauff":0.08}` (sum 0.76; residual 0.24).

Sabalenka, Gauff and Andreeva progressed as expected and Raducanu's already-reported withdrawal has only a modest path effect. These results do not justify a fresh material redistribution while Rybakina and Swiatek have no verified June 29 result. No named contender withdrew or sustained a demonstrated lasting injury. The residual remains deliberately nonzero for other players and an unexpected champion.

## ICC Women's T20 World Cup — schedule and tournament-stat audit

- ICC's official **June 29** semifinal preview confirms **Australia v West Indies at The Oval on June 30 at 14:30 local**, and calls it the **first semifinal**. It is therefore a future fixture from this review's cutoff, not a June 29 result. https://www.icc-cricket.com/tournaments/womens-t20-worldcup-2026/news/dominant-australia-wary-of-west-indies-threat-at-t20wc-semis .
- The previously verified BBC fixture matrix remains **England v South Africa on July 2**, the second semifinal; Group A winner Australia faces Group B runner-up West Indies and Group B winner England faces Group A runner-up South Africa. June 28 review source: https://www.bbc.com/sport/cricket/articles/c7942709g43o . There were **no completed semifinal results available by June 29**; no winner or finalist was inferred from a schedule.
- ICC now quantifies **Ellyse Perry at 183 runs in five outings**, Australia's leading scorer and fourth overall entering the knockouts. Her 56 against India was a **Player of the Match** performance; that match award is not the q799550 tournament-wide award.
- The dated statistics remain: Danni Wyatt-Hodge **282** (193 at the June 26 match-23 table plus her verified June 27 89 not out), still the clear batting leader with England alive. Sree/Shree Charani **14 wickets** (12 plus two against Australia), still leading but with India eliminated. Smriti Mandhana **205** and Shafali Verma **179** are derived from the dated table plus their completed June 28 innings, not purported fresh HTML leaderboard totals. Baseline: https://khelnow.com/cricket/points-table-most-runs-wickets-match-23-womens-t20-world-cup-202606 ; all subsequent arithmetic and match sources are itemized in `/agent/workspace/memory/review_2026-06-28_tennis_cricket.md`.
- Brits retains a century-led case; Perry, Gardner, Matthews, Ecclestone and other awardee possibilities remain real. Charani's and Shafali's shares are not zero merely because India is eliminated.

### 258607 — Women's T20 champion: UNCHANGED, NO CALL

Current: `{"Australia":0.61,"England":0.27,"South Africa":0.11,"West Indies":0.01}` (sum 1.00).

The four named outcomes exhaust the four surviving teams. No semifinal was played June 29, so the group-stage-based champion distribution remains appropriate; ICC's Australia/West Indies preview confirms, rather than changes, the known route.

### 799550 — Women's Player of the Tournament: UNCHANGED, NO CALL

Current: `{"Danni Wyatt-Hodge":0.30,"Sree Charani":0.20,"Ellyse Perry":0.10,"Shafali Verma":0.09,"Tazmin Brits":0.10}` (sum 0.79; residual 0.21).

The official Perry total usefully confirms her case already introduced June 28, but no June 29 match added performance evidence. The criterion requires the **ICC tournament-wide announcement**, not Perry's individual match award. The **0.21 residual** intentionally preserves probability for Mandhana, Gardner, Matthews, Ecclestone, other named-or-unlisted players and an unexpected awardee; knockout performances can still change the award picture.
