# Near-sports review — 2026-09-23

## Decision summary

Exactly the five qids in `scope_near_sports_2026-09-23.json` were reviewed. All five are **HOLD**. Their accepted maps are retained exactly, without normalization, another probability credit for old information, or any added placeholder/residual candidate.

| Qid | Decision | Map sum | Short reason |
|---|---|---:|---|
| 173061 | HOLD | 0.980 | Fresh reports concern the upcoming September 26 England–Spain fixture, not a completed September 19 match. |
| 315568 | HOLD | 0.880 | There is no Aston Martin announcement of Stroll's 2027 race-seat teammate; another team's 2027 announcement does not qualify. |
| 447470 | HOLD | 0.955 | Baku practice remains ahead; fresh articles supply no timesheet, measured pace, or race classification. |
| 158157 | HOLD | 1.000 | Kosovo and the first Ireland–Israel match are distinct upcoming fixtures; political pressure is not a result or withdrawal. |
| 540490 | HOLD | 0.630 | Fresh 2027 World Cup discussion contains no qualifying player declaration; bounded absence cannot establish worldwide absence. |

## Corpus, freshness, and continuity audit

- **Only article input used:** `/agent/workspace/articles/2026/09/23/articles.jsonl`. All 3,364 records have stored crawl field `date = 2026-09-23`: 2,794 have `date_publish = 2026-09-23`, 504 have earlier eligible publication dates, and 66 have post-cutoff publication dates. The 66 post-cutoff records were excluded, leaving 3,298 records with `date_publish <= 2026-09-23`.
- The September 22 review and today's frozen scope carried forward the exact accepted/current forecast maps; `questions.json` was checked for question identity, resolution criteria, and unresolved status. No input map or auxiliary file was changed.
- Every evidence item cited below was checked in its complete stored `content` body, not merely its title or description. Every cited item has both stored `date = 2026-09-23` and `date_publish = 2026-09-23`. No older publication is promoted as fresh, so no first-appearance-in-current-crawl exception is claimed. URLs are the stored non-AMP publisher routes without query strings or fragments.
- **No duplicate evidence credit:** the Hindustan Times/Straits Times versions of the Spain AFP report are one evidence item; Hindustan Times canonical/AMP cricket copies are one item each; the Red Bull/Hadjar reports describe one contract announcement; and the Irish Times/Reuters accounts of the Ireland press conference are not independent sporting-form signals. HOLD does not recredit old previews, prior form, political context, or Hadjar's previously reported comeback.
- Residual probability stays implicit in the accepted maps. No unlisted candidate, generic residual label, or other placeholder is introduced, and no map exceeds five explicit nonnegative probabilities or a sum of 1.
- No `next_day`, forecast submission, external retrieval/search, native web access, or auxiliary-input edit was performed.
- `external_search_successful_calls:0`
- `unsuccessful:0`

### q173061 — HOLD

**Proposed full distribution:** `{"Spain": 0.38, "England": 0.36, "Draw": 0.24}`

Map sum: **0.980**.

#### Fresh evidence checked

1. Reuters, “Branthwaite thrilled by England return after injury battles.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/football/branthwaite-thrilled-by-england-return-after-injury-battles
2. AFP via Hindustan Times, “World Cup 'not enough' as Spain begin next chapter.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.hindustantimes.com/sports/football/world-cup-not-enough-as-spain-begin-next-chapter-101790127451110.html

The Reuters body says England begin against Spain **at Wembley on Saturday**, which is **September 26**. The AFP body likewise describes an upcoming Saturday match and directly quotes de la Fuente calling it “the match against England on September 26th.” These are prospective reports about September 26, not UEFA or contemporaneous full-time reporting of the **September 19** fixture named in both the qid title and resolution criterion. The later fixture cannot silently replace that event identity, and no result for either date is implied by squad news or coach comments.

Branthwaite's return, Spain's continuity and call-ups, and de la Fuente's contract extension do not supply a final score. The historical achievements repeated in the AFP preview are not newly credited. With no completed-target-match evidence, the accepted map remains unchanged and its residual remains implicit.

### q315568 — HOLD

**Proposed full distribution:** `{"Fernando Alonso": 0.54, "Sergio Perez": 0.14, "Yuki Tsunoda": 0.1, "Carlos Sainz": 0.06, "George Russell": 0.04}`

Map sum: **0.880**.

#### Fresh evidence checked

1. Reuters, “Alonso calls for changes after 'assassination' of F1 circuits.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/formula-one/alonso-calls-for-changes-after-assassination-of-f1-circuits
2. Reuters, “French driver Hadjar to remain at Red Bull in 2027.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/formula-one/french-driver-hadjar-to-remain-at-red-bull-in-2027
3. Reuters, “Ocon declares himself a 'free agent' amid speculation over F1 future.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/formula-one/ocon-declares-himself-a-free-agent-amid-speculation-over-f1-future

The Alonso body identifies him as a current Aston Martin driver discussing circuit character and **2027 technical regulations**; it does not confirm his or anyone else's 2027 Aston Martin race seat. The Hadjar body is an actual 2027 announcement, but it names **Hadjar alongside Max Verstappen at Red Bull**, not alongside Lance Stroll at Aston Martin. Team, season, teammate, and role therefore cannot be conflated. The Arab News account of that same Red Bull announcement adds no independent Aston evidence.

Ocon says he is a free agent next year and talking to other teams, but names no Aston Martin agreement or race-seat contract. His availability alone does not justify a new listed probability. None of the complete bodies supplies Aston Martin's official complete-2027-lineup announcement or corroboration of Stroll's announced teammate. All five accepted probabilities therefore remain unchanged.

### q447470 — HOLD

**Proposed full distribution:** `{"Andrea Kimi Antonelli": 0.53, "Max Verstappen": 0.12, "George Russell": 0.1, "Lando Norris": 0.14, "Charles Leclerc": 0.065}`

Map sum: **0.955**.

#### Fresh evidence checked

1. Reuters, “Alonso calls for changes after 'assassination' of F1 circuits.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/formula-one/alonso-calls-for-changes-after-assassination-of-f1-circuits
2. Reuters, “French driver Hadjar to remain at Red Bull in 2027.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/formula-one/french-driver-hadjar-to-remain-at-red-bull-in-2027
3. Reuters, “Shorter races a good compromise, says F1 champion Norris.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/formula-one/shorter-races-a-good-compromise-says-f1-champion-norris

The Alonso body explicitly says the Azerbaijan Grand Prix **“begins with first practice on Friday.”** Thus there is no completed Baku practice session in this fresh evidence: no classification, lap time, long-run measurement, or comparative pace signal. A modest practice-led update would require genuinely fresh incremental pace evidence, and none is present.

Hadjar's Red Bull extension and stated comeback are off-track/availability news, not Baku performance. His return had already appeared in the September 22 preview evidence and is not credited again; older season results repeated in that announcement receive no second credit either. Norris and Verstappen discuss shorter races and fuel rules beginning in 2027, not their current Baku speed. Alonso's criticism of circuit design likewise is not measured pace.

There is no official FIA race classification or contemporary race-winner report for this upcoming event. No listed driver's probability moves, no old karting or preview material is recredited, and no sixth driver is added without new performance evidence.

### q158157 — HOLD

**Proposed full distribution:** `{"Republic of Ireland": 0.42, "Israel": 0.3, "Draw": 0.28}`

Map sum: **1.000**.

#### Fresh evidence checked

1. Irish Times, “Hallgrímsson admits Israel controversy has taken attention away from Kosovo game.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.irishtimes.com/sport/soccer/2026/09/23/hallgrimsson-admits-israel-controversy-has-taken-attention-away-from-kosovo-game/
2. Reuters, “Ireland manager thanks prime minister for support ahead of Israel fixtures.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.straitstimes.com/sport/football/ireland-manager-thanks-prime-minister-for-support-ahead-of-israel-fixtures
3. Times of Israel, “Irish PM slams 'unacceptable' remarks from Israel's soccer federation amid spat.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.timesofisrael.com/irish-pm-slams-unacceptable-remarks-from-israels-soccer-federation-amid-spat/

The complete reports keep the fixtures distinct: Ireland play **Kosovo on Thursday, September 24**; the **first** Ireland–Israel match is **Sunday, September 27** at neutral Debrecen, Hungary; the return match is October 4 in Serbia. Kosovo is an adjacent opponent, not a substitute for Israel, and the October return cannot stand in for the first meeting. All match references remain prospective, with no UEFA result or final score.

The Irish Times quotes Hallgrímsson acknowledging distraction and the immediate priority of Kosovo. Reuters quotes captain Dara O'Shea saying the players will discuss the Israel situation together on Friday; that is a planned discussion, not an announced boycott, withdrawal, or match result. The Times of Israel body reports continuing political pressure but also the FAI's position that it has little choice but to fulfil the fixtures. None establishes an Ireland win, Israel win, or Draw.

The political backdrop and distraction were already present in the September 22 baseline and receive no repeated probability credit. The exhaustive three-outcome map therefore stays intact.

### q540490 — HOLD

**Proposed full distribution:** `{"Rohit Sharma": 0.36, "Virat Kohli": 0.27}`

Map sum: **0.630**.

#### Fresh evidence checked

1. Hindustan Times, “Why India have a 90 percent chance of winning 2027 World Cup with Rohit Sharma and Virat Kohli in squad as per Raina.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.hindustantimes.com/cricket/why-india-have-a-90-percent-chance-of-winning-2027-world-cup-with-rohit-sharma-and-virat-kohli-in-squad-as-per-raina-101790159701565.html
2. Hindustan Times, “India head coach Gautam Gambhir appreciates Rohit Sharma and Virat Kohli: ‘Shubman Gill is very fortunate'.” Stored `date: 2026-09-23`; `date_publish: 2026-09-23`.  
   https://www.hindustantimes.com/cricket/india-head-coach-gautam-gambhir-appreciates-rohit-sharma-and-virat-kohli-shubman-gill-is-very-fortunate-101790174825673.html

In the first body, Raina's 90% statement and Rinku Singh's hope that Rohit and Kohli play the 2027 World Cup are **third-party assessments**, not either player's declaration that it will be his final World Cup for India. Its retrospective references to reports that an England ODI might have been Rohit's last, and to his dismissal of those rumours, are also not a qualifying September 1–20 declaration about the 2027 tournament. Those old rumours are not newly credited.

The Gambhir body praises Rohit and Kohli and anticipates their involvement in the forthcoming ODI series. Selection expectations and a coach's praise do not satisfy the required public statement by the player, nor do they prove what either player said during the now-ended declaration window. Today's reporting could have documented an earlier qualifying declaration, but these complete bodies do not.

The bounded eligible-corpus search found no qualifying quote by Rohit, Kohli, or another Indian cricketer. That absence is confined to this crawl and cannot support a worldwide inference that no declaration occurred. Consequently there is no basis to zero or normalize the accepted candidates, treat the question as resolved by silence, or add a non-declaration outcome; both accepted probabilities and the implicit residual remain unchanged.
