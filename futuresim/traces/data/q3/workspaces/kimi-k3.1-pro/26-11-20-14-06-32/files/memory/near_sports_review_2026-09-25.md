# Near-sports review — 2026-09-25

**Research proposals for parent verification only. Neither HOLD is a forecast submission or an approved forecast.**

## Baseline, corpus and continuity controls

- Exactly the two assigned qids, **q315568 and q158157**, were reviewed. Their complete titles, resolution criteria and current maps in `scope_near_sports_2026-09-25.json` were compared with the corresponding full `forecast` records in immutable `pre_transition_2026-09-25.json`; both maps match exactly. No parent-owned qid was reviewed.
- The only article corpus searched was `/agent/workspace/articles/2026/09/25/articles.jsonl`, using `local_search.py --crawl-date 2026-09-25 --max-date 2026-09-25` and bounded local-body checks. All **3,163** records have stored crawl field `date = 2026-09-25`: **2,556** have `date_publish = 2026-09-25`, **539** have earlier eligible publication dates, and **68** have `date_publish > 2026-09-25`. The 68 post-cutoff records were excluded, leaving **3,095** eligible records.
- Every article relied on below was checked in its complete stored `content` body, not merely through title or excerpt matching. All cited articles have stored `date = 2026-09-25` **and** stored `date_publish = 2026-09-25`. Stored publication dates, rather than URL paths or anticipated match calendars, govern freshness.
- The September 24 accepted call and near-sports review, plus earlier accepted context where needed, were used solely for duplicate control. In particular, q158157's September 24 Kosovo/Israel–Austria form adjustment and the earlier squad, club-form, neutral-venue and political context remain credited once. Prior Haas, Red Bull, endurance-interest and current-driver material does not qualify for q315568 and receives no renewed weight.

### q315568 — HOLD

**Proposed full distribution:** `{"Fernando Alonso": 0.54, "Sergio Perez": 0.14, "Yuki Tsunoda": 0.1, "Carlos Sainz": 0.06, "George Russell": 0.04}`

**Delta and residual:** Every named branch is unchanged, with delta **0.000**. Named sum remains **0.880**; implicit residual remains **1.000 - 0.880 = 0.120** for a genuinely unlisted eligible driver. Total named-plus-residual mass remains **1.000**, with no residual placeholder added to the map.

**Fresh sources checked in full:**

1. Reuters via Straits Times, “Verstappen denies Russell Azerbaijan practice clean sweep.” Stored `date: 2026-09-25`; stored `date_publish: 2026-09-25`; complete 2,010-character body read.  
   https://www.straitstimes.com/sport/formula-one/verstappen-denies-russell-azerbaijan-practice-clean-sweep
2. Reuters via Straits Times, “Audi confirms Formula 1 driver line-up for 2027.” Stored `date: 2026-09-25`; stored `date_publish: 2026-09-25`; complete 1,094-character body read.  
   https://www.straitstimes.com/sport/formula-one/audi-confirms-formula-1-driver-line-up-for-2027

**Assessment:** The first body is a report on Friday practice for the **2026 Azerbaijan Grand Prix**, not a driver-market announcement. It says Lance Stroll hit a barrier and suffered a puncture, calls Fernando Alonso his current Aston Martin teammate, and says both are set to start that race from the back because of power-unit penalties. Those current-weekend facts establish neither a **2027 Aston Martin Formula One race-seat contract** nor the team's official complete 2027 lineup alongside Stroll. Practice performance, grid penalties and present teammate status do not resolve or reweight the identity of Stroll's future teammate.

The second body does contain a real 2027 contract confirmation, but for the wrong team and pairing: Mattia Binotto says **Audi** will retain **Nico Hulkenberg alongside Gabriel Bortoleto**, exercising both contract extensions. It is not Aston Martin's first official announcement, does not name Stroll's teammate, and cannot promote either Audi driver as an Aston Martin candidate. Team identity, season, role and contractual event must all match; they do not here.

Bounded searches covered `Aston Martin`, `Aston-Martin`, `Aston`, `Stroll`, `Alonso`, every listed driver with `2027`, `line-up`, `lineup`, `teammate`, `team-mate`, `race seat`, and `contract`, with broader Formula One scans retained to catch an unlisted candidate. Beyond the sources above, the hits were current Baku sporting coverage, unrelated consumer-car references, Pete Alonso baseball coverage, or another team's driver news. They supply no official Aston Martin announcement or corroborated qualifying race-seat contract. Endurance-seat interest, reserve/test roles, speculation and other teams' confirmed lineups are expressly not substituted.

No older article newly appearing in today's crawl is used for a numerical update, and no late-discovery exception is claimed. The qualifying announcement was not discovered in this bounded current corpus; that is **not** proof of worldwide absence or of a later “no announcement” outcome. Because no relevant new contract evidence changes the assessment, exact HOLD preserves the accepted map and residual.

### q158157 — HOLD

**Proposed full distribution:** `{"Republic of Ireland": 0.39, "Israel": 0.31, "Draw": 0.3}`

**Delta and residual:** Republic of Ireland delta **0.000**, Israel delta **0.000**, Draw delta **0.000**. Named sum remains **1.000**; implicit residual remains **1.000 - 1.000 = 0.000**. No target winner is inferred and no zero-valued branch is added.

**Fresh sources checked in full:**

1. Irish Times, “Ireland finally buckle under Balkan onslaught in listless Kosovo loss.” Stored `date: 2026-09-25`; stored `date_publish: 2026-09-25`; complete 5,150-character body read.  
   https://www.irishtimes.com/sport/soccer/2026/09/25/ireland-finally-buckle-under-balkan-onslaught-in-listless-kosovo-loss/
2. Al Jazeera, “Israel's Abu Farchi sent off for gun celebration in Nations League match.” Stored `date: 2026-09-25`; stored `date_publish: 2026-09-25`; complete 2,409-character body read.  
   https://www.aljazeera.com/sports/2026/9/25/israels-abu-farchi-sent-off-for-gun-celebration-in-nations-league-match
3. Times of Israel, “In first, Irish soccer player publicly opposes match with Israel set for Sunday.” Stored `date: 2026-09-25`; stored `date_publish: 2026-09-25`; complete 1,422-character body read.  
   https://www.timesofisrael.com/liveblog_entry/in-first-irish-soccer-player-publicly-opposes-match-with-israel-set-for-sunday/
4. Arab News, “Ireland's Knight says Israel match should not be played.” Stored `date: 2026-09-25`; stored `date_publish: 2026-09-25`; complete 1,690-character body read.  
   https://www.arabnews.com/football/irelands-knight-says-israel-match-should-not-be-played-3003173

**Assessment:** The Irish Times analysis is a more detailed retrospective of the **same Kosovo–Republic of Ireland match already credited on September 24**, not a new target-team match. Its descriptions of five centre-backs among ten outfielders, an effectively seven-defender system, Jake O'Brien's rust, Ogbene's first-half passing losses, Parrott's limited service and Kosovo's late pressure enrich the tactical account but do not constitute another independent match or form observation. Applying a second Ireland downgrade for those details would duplicate the existing Kosovo credit.

The Al Jazeera body likewise concerns Thursday's adjacent **Israel–Austria** fixture. Sayed Abu Farchi equalised in the 55th minute and then received a second yellow, hence a red, for his corner-flag celebration; Austria won **3–1**. September 24's accepted adjustment already included both that final score and his dismissal. The celebration mechanics and second-yellow detail do not justify crediting that match again. The body does not announce a target-match squad ruling or report a UEFA response—it says Al Jazeera contacted UEFA and Colorado Rapids. It expressly keeps **Ireland v Israel on Sunday at Nagyerdei Stadion, Debrecen** in the future, with the separate return on October 4. Neither Austria's 3–1 nor Kosovo's 1–0 is the target score.

The Times of Israel and Arab News bodies report the **same Jason Knight press comments** and receive one contextual check, not two evidence credits. Knight says the match should not proceed **“but it is going ahead”** and that he will try to focus on football. The proposed deeper discussion, calls for a boycott, FAI's declined ticket allocation and wider political pressure are not a player boycott, team/FAI withdrawal, cancellation, walkover, final score, or measured football-form update. Earlier captaincy/fulfilment and political context therefore receives no additional probability weight.

Exact and alias searches covered Ireland/Republic of Ireland, Israel, Debrecen, Kosovo, Austria, `Hallgrimsson`/`Hallgrímsson`, Knight, Parrott, `Sayed`/`Saied Abu Farchi`/`Farhi`, Sunday/target-date wording, squad, injury, suspended and result wording. They located only these contextual reports, duplicates and non-target items; Under-21 Slovakia coverage is a different team and fixture, and the October 4 reverse fixture is not the first September meeting. No article in the eligible current crawl reports an actual completed **Republic of Ireland–Israel** match or a new independent availability/form development sufficient to change the map. Bounded non-discovery is not worldwide absence.

The frozen September 24 change—Republic of Ireland **0.420→0.390**, Israel **0.300→0.310**, Draw **0.280→0.300**—remains embedded exactly once. A Draw remains the correct branch only if the actual first target match finishes level; no schedule, adjacent result, political statement or anticipated window is treated as that result. Exact HOLD is therefore appropriate.

## Duplicate, future-publication, alias and external-zero-call audit

- **Coverage and parser controls:** two scoped qids, two decision sections, and exactly one inline full distribution per section. All listed probabilities are specific, finite and strictly positive; q315568 has five branches and q158157 has three. Neither map exceeds **1.000** named mass. No map or evidence package for a parent-owned qid is included.
- **Duplicate/event identity:** Knight's two reports are one press-comment evidence item; the fresh Kosovo tactical account does not recredit Thursday's match; the Farchi celebration detail does not recredit Israel–Austria. Current Aston Martin practice does not become a 2027 contract, and Audi's genuine contract remains Audi's. The first September Ireland–Israel match remains distinct from Kosovo–Ireland, Israel–Austria, Under-21 football and the October reverse fixture.
- **Freshness:** all six cited canonical source URLs have stored publication date **2026-09-25** and were read in full. Every `date_publish` after September 25 was excluded from research and no post-cutoff evidence supports a decision. No older newly appearing article is relied upon for a numerical update, so no first-availability claim or late-discovery source proposal is made.
- **Alias and false-positive controls:** the Aston Martin hyphenated variant, every listed driver, target-team formal/short names, manager diacritics and Abu Farchi/Farhi/Sayed/Saied variants were checked. Consumer-car Aston Martin references, Pete Alonso, other F1 teams, political Ireland/Israel reporting and adjacent football teams were not conflated with the targets.
- **External calls:** successful external search calls **0**; unsuccessful external search calls **0**; external web retrieval, native search and news search calls **0**. All current evidence came from the stated local JSONL and the prior accepted local review context.
- **Task integrity:** `next_day` calls **0**; forecast submissions **0**; transport calls **0**; transcript reads **0**. No immutable input, scope, market or forecast file was edited. This designated review Markdown is the only file written.
