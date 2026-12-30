# Near-sports review — 2026-09-22

## Decision summary

Exactly the six qids in `scope_near_sports_2026-09-22.json` were reviewed. All six are **HOLD**: their exact accepted maps are retained, without normalization or additional probability credit. No match result, winning scorer, qualifying player declaration, or Aston Martin 2027 lineup announcement was found in the bounded corpus.

| Qid | Decision | Map sum | Short reason |
|---|---|---:|---|
| 173061 | HOLD | 0.980 | Fresh reporting dates England–Spain to September 26, not the question's September 19; no event substitution or result. |
| 564365 | HOLD | 0.686 | Portugal–Wales is scheduled for September 24; no match or official winning-goal credit yet. |
| 540490 | HOLD | 0.630 | No qualifying declaration found, but the September 20 window ending plus bounded-corpus absence is not proof that none exists. |
| 315568 | HOLD | 0.880 | Grand Prix form and current Red Bull-family assignments are not an Aston Martin 2027 race-seat announcement. |
| 447470 | HOLD | 0.955 | Baku remains scheduled for September 26; previews contain no classification and largely repeat pre-existing form. |
| 158157 | HOLD | 1.000 | First Ireland–Israel match remains scheduled for September 27; boycott pressure has not produced a team withdrawal or result. |

## Corpus, freshness, and continuity audit

- **Only article input used:** `/agent/workspace/articles/2026/09/22/articles.jsonl` (the September 28 path was not used). The scope JSON was used only for the six questions, criteria, and accepted maps.
- The file has **3,334 records**, all with stored crawl field `date = 2026-09-22`. Exactly **2,753** have `date_publish = 2026-09-22`, another **521** have earlier publication dates at or below the cutoff, and **60** have post-cutoff publication dates from September 23–26. The latter 60 were excluded; every cited article has `date_publish <= 2026-09-22`.
- Freshness for every source below comes from its stored `date_publish = 2026-09-22`, not its URL pathname. In particular, one Irish Times URL contains `/2026/09/23/`, while its stored publication and crawl dates are both September 22.
- Canonical URLs below retain the stored publisher URL, using the non-AMP route where mirrored and removing query strings/fragments. The Straits Times/Hindustan Times AFP versions of “Star coaches make their bows as Nations League returns” are one evidence item, not two independent updates. Likewise, the two Straits Times versions of the Reuters Verstappen/Baku preview are one evidence item.
- **Anti-double-credit rule:** HOLD preserves the accepted map exactly. Already completed results and pre-existing form repeated in today's previews were not credited a second time. No update relies on an asserted late-crawl discovery of an older URL, so no such discovery claim is made. Unlisted candidates were reviewed, but “Other”, “No declaration”, and similar placeholders were not added to any map.
- No forecast submission, `next_day`, external retrieval/search, or auxiliary-input edit was performed.
- `external_search_successful_calls: 0`
- `unsuccessful: 0`
- `external_search_unsuccessful_calls: 0`

### q173061 — HOLD

**Proposed full distribution:** `{"Spain": 0.38, "England": 0.36, "Draw": 0.24}`

Map sum: **0.980**.

#### Fresh evidence checked

1. Reuters, “Spain extend coach Luis de la Fuente’s contract to 2032.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/football/spain-extend-coach-luis-de-la-fuentes-contract-to-2032
2. AFP, “Star coaches make their bows as Nations League returns.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/football/star-coaches-make-their-bows-as-nations-league-returns

Both reports say Spain will play England at Wembley on **September 26**. Reuters also reports de la Fuente's extension through 2032 and Spain's 38-game unbeaten run. The qid title and resolution criterion instead specify the **September 19** fixture and require the full-time winner in that fixture. The September 26 reports cannot silently replace that event identity. Neither report supplies a UEFA official result or contemporaneous reporting of a completed September 19 match. This is not an England/Spain/Draw resolution, and the pre-existing unbeaten run is not credited again.

### q564365 — HOLD

**Proposed full distribution:** `{"Cristiano Ronaldo": 0.28, "Bruno Fernandes": 0.116, "No winning scorer": 0.115, "Goncalo Ramos": 0.1, "Rafael Leao": 0.075}`

Map sum: **0.686**. **“No winning scorer” is the criterion's exact valid response for a draw**, equivalent to “no qualifying event” only in that specified draw sense; it is not a placeholder.

#### Fresh evidence checked

1. AFP, “Star coaches make their bows as Nations League returns.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/football/star-coaches-make-their-bows-as-nations-league-returns

The report identifies Portugal's first league-phase match as **home to Wales on September 24**, with Jorge Jesus making his Portugal debut. At the cutoff the match has not been played. There is no UEFA match report, no Al Jazeera Sport match account, no final score, and no official goal credit from which to apply the “one more than the losing team's final total” rule. The report names no Portugal or Wales scorer and supplies no scorer-specific lineup, injury, or finishing evidence. Thus neither the listed Portuguese players nor unlisted Portuguese/Welsh candidates receive new credit. The AFP mirror at Hindustan Times was not counted separately.

### q540490 — HOLD

**Proposed full distribution:** `{"Rohit Sharma": 0.36, "Virat Kohli": 0.27}`

Map sum: **0.630**.

#### Fresh evidence checked

1. Hindustan Times, “A World Cup hero, captained Sanju Samson, Axar Patel - then his career took a brutal turn no one expected.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.hindustantimes.com/cricket/a-world-cup-hero-captained-sanju-samson-axar-patel-then-his-career-took-a-brutal-turn-no-one-expected-101790009937970.html

This retrospective concerns **Unmukt Chand** and says he retired from Indian cricket in **2021**. Its reference to Virat Kohli is a historical comparison, not a declaration by Kohli. It does not quote Chand, Rohit Sharma, Kohli, or another Indian cricketer saying between September 1 and September 20, 2026 that the **2027 men's ODI World Cup** will be his last for India. Other locally reviewed 2027 World Cup items concern South African David Miller remaining available or England's Will Jacks, so they fail the Indian-player/declaration criteria as well.

The declaration window has passed, but failure to locate a qualifying quote in this one bounded crawl cannot establish universal absence. There is no basis to zero either player, normalize them to 1.0, invent a “No declaration” outcome, or mark the question resolved from silence.

### q315568 — HOLD

**Proposed full distribution:** `{"Fernando Alonso": 0.54, "Sergio Perez": 0.14, "Yuki Tsunoda": 0.1, "Carlos Sainz": 0.06, "George Russell": 0.04}`

Map sum: **0.880**.

#### Fresh evidence checked

1. Reuters, “Red Bull’s Isack Hadjar to make racing return at Azerbaijan Grand Prix.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/formula-one/red-bulls-hadjar-to-make-racing-return-at-azerbaijan-grand-prix
2. Reuters, “Max Verstappen targets first 2026 win at Azerbaijan Grand Prix.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/formula-one/after-karting-fun-max-verstappen-looks-to-keep-winning-feeling-going-at-azerbaijan-grand-prix

The first item concerns **2026 Azerbaijan GP participation**: Hadjar returns alongside Verstappen, Liam Lawson returns to Racing Bulls, and Tsunoda returns to a reserve role. The second mentions Sergio Perez only as a former Verstappen teammate and past Baku winner. Neither is an Aston Martin announcement, confirms its complete **2027** lineup, or names Stroll's 2027 race-seat teammate. Hadjar, Lawson, and Arvid Lindblad are mentioned in Red Bull-family roles, not as Aston candidates. Weekend performance, historical Baku success, and reserve/test roles do not satisfy the announcement criterion or justify shifting the accepted map.

### q447470 — HOLD

**Proposed full distribution:** `{"Andrea Kimi Antonelli": 0.53, "Max Verstappen": 0.12, "George Russell": 0.1, "Lando Norris": 0.14, "Charles Leclerc": 0.065}`

Map sum: **0.955**.

#### Fresh evidence checked

1. Reuters, “Max Verstappen targets first 2026 win at Azerbaijan Grand Prix.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/formula-one/after-karting-fun-max-verstappen-looks-to-keep-winning-feeling-going-at-azerbaijan-grand-prix
2. Reuters, “Red Bull’s Isack Hadjar to make racing return at Azerbaijan Grand Prix.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.straitstimes.com/sport/formula-one/red-bulls-hadjar-to-make-racing-return-at-azerbaijan-grand-prix
3. “Why Formula 1 is racing in Azerbaijan, which borders Iran, amid uncertainty over Middle East races.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.arabnews.com/motorsport/why-formula-1-is-racing-in-azerbaijan-which-borders-iran-amid-uncertainty-over-middle-east-races-3002691

The reports schedule practice for September 24 and the race for **Saturday, September 26**. There is no FIA classification or race winner by the cutoff. The Reuters preview repeats already completed form—Antonelli's two straight wins/eight season wins, Verstappen's recent podiums, and Norris's Madrid virtual-safety-car loss. Adding more probability for those same facts would double credit the accepted baseline. Karting is an exhibition, and Hadjar's recovery/current teammate changes do not quantify a new winning probability before any Baku session.

Unlisted **Lewis Hamilton** is noted as third in the standings, **Isack Hadjar** as returning from injury, and **Sergio Perez** only for previous Baku wins. None has fresh competitive Baku evidence sufficient to displace a listed driver. A Singapore promotional appearance by Charles Leclerc and Lando Norris is likewise not performance evidence. Therefore all five accepted probabilities remain unchanged; no sixth candidate or “Other” placeholder is introduced.

### q158157 — HOLD

**Proposed full distribution:** `{"Republic of Ireland": 0.42, "Israel": 0.3, "Draw": 0.28}`

Map sum: **1.000**.

#### Fresh evidence checked

1. Irish Times, “Football bodies struggle to keep sport and politics apart as Israel games approach.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22` despite `/2026/09/23/` in the URL.  
   https://www.irishtimes.com/sport/soccer/2026/09/23/football-bodies-struggle-to-keep-sport-and-politics-apart-as-israel-games-approach/
2. CBS News, “Irish athletes sign open letter urging national soccer team to boycott Israel matches.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.cbsnews.com/news/irish-athletes-push-mens-soccer-team-to-boycott-matches-against-israel-as-controversy-grows/
3. Arab News, “Amnesty condemns Israel’s Nations League participation as ‘unconscionable’.” Stored `date: 2026-09-22`; `date_publish: 2026-09-22`.  
   https://www.arabnews.com/middle-east/amnesty-condemns-israels-nations-league-participation-as-unconscionable-3002686

The reports consistently place the **first** Ireland–Israel match on **September 27**, behind closed doors at a neutral venue in **Hungary**, with the second on October 4 in Serbia. Ireland first plays Kosovo and Israel first plays Austria on September 24; those are different fixtures and cannot be substituted as results here. CBS reports an open letter from more than 160 Irish athletes urging a boycott, while also reporting the FAI's position that it will fulfil the fixtures. The Irish Times describes political pressure and distraction but no player boycott or team withdrawal.

No UEFA result or contemporaneous final-score report exists yet. The neutral venues and political backdrop are not counted again as new sporting form, and advocacy without a team/FAI reversal is not converted into an Israel win, Ireland win, or Draw probability shift. The exhaustive three-outcome accepted map therefore remains intact.
