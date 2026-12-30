# July 20 targeted events review

Scope: only active **q981188, q617889, q131869**. Read July 20 section B/shared controls, `transition_2026-07-20.md`, `TRANSITION_PROTOCOL.md`, `DAILY_AGENT_PROTOCOL.md`, the exact three `market.csv` rows and July 19 `_events.md`. Official clock: **2026-07-20**; transition `abdf8d1dcf4979a06` literally returned “Day advanced to 2026-07-20.” Runtime 2026-11-18 was not evidence.
All three exact rows had `is_resolved=False`, blank ground truth and the carried distributions below. Contractual criteria, not nominal metadata dates, governed.
Actions: **2 material updates accepted once each; 1 unchanged; exactly 8 searches (cap 8); 0 errors/retries.** No `next_day`, spawning, native web or market/predictions/shared-state writes. This assigned review is the only file written.

## q981188 — LeBron James public 2026–27 team choice: UPDATED

Exact criterion: James's **own public team choice**, corroborated by reputable reporting; neither signing nor a game is required. Pitches, shortlists, analysts' predictions and social banter do not resolve it.

Old: `{"Miami Heat":0.38,"Cleveland Cavaliers":0.34,"Golden State Warriors":0.15,"Philadelphia 76ers":0.09,"Minnesota Timberwolves":0.02}`; named `.98`, residual `.02`.
New accepted: `{"Miami Heat":0.44,"Cleveland Cavaliers":0.30,"Golden State Warriors":0.14,"Philadelphia 76ers":0.09,"Minnesota Timberwolves":0.02}`; named `.99`, residual **.01**. Miami `+.06`, Cleveland `-.04`, Golden State `-.01`; Philadelphia/Minnesota unchanged; residual `-.01`.

Own-choice evidence was checked before price evidence:
- Action Network, **2026-07-20, updated 3:15 PM EDT**: “we're still waiting,” and “James keeps quiet.” Kevin O'Connor reporting, Beverley's tease and suitor discussion are not an announcement. https://www.actionnetwork.com/nba/lebron-james-next-team-heat-become-polymarket-favorites-amid-rumors
- Bleacher Report, **July 20**: Shams Charania relays Rich Paul saying there is **no timetable**; James is still deciding among Cleveland/Miami/Philadelphia, with Golden State also mentioned. https://bleacherreport.com/articles/25456687-lebron-james-timeline-2026-nba-free-agency-decision-updated-amid-cavs-heat-76ers-rumors
- Heavy, **July 20, updated 3:05 PM**, explicitly says James had **yet to announce officially**. Bill Simmons's “Cleveland” opinion is an analyst prediction, not James's choice. https://heavy.com/sports/nba/los-angeles-lakers/lebron-james-rumors-news-cavs-cavaliers-heat/
- Kalshi, **July 20**, reports timing-market probabilities and says sources are merely hopeful for this week; Patrick Beverley's “rumor” that the decision comes today is not an announcement. James declined to discuss it at The Shop. https://news.kalshi.com/p/lebron-james-next-team-decision-odds-this-week-80-percent

Fresh, specific prices (all **July 20**):
- Action Network, **11:55 AM EDT**, gives Polymarket Miami **47**, Cleveland **32**, Golden State **12**, Philadelphia **7**; its same-time Kalshi table is **46/32/14/9** respectively. https://www.actionnetwork.com/legal-online-sports-betting/lebron-james-next-team-odds-heat-surge-to-favorites-as-decision-looms-this-week
- Kalshi's own article gives Miami **48**, Cleveland **24**, Philadelphia **16**, Golden State **13**.
- Heavy's **3:05 PM** update quotes Kalshi Miami **45**, Cleveland **30**, Golden State **16**, Philadelphia **10**.
- Bleacher Report's second July 20 article gives FanDuel **Miami +175, Cleveland +230, Golden State +410, Philadelphia +430, Minnesota +2200**. https://bleacherreport.com/articles/25456551-lebrons-decision-date-teased-patrick-beverley-amid-76ers-warriors-heat-nba-rumors
Disposition: materially stronger Miami pricing and softer Cleveland justify an update, but disagreement across venues/timestamps precludes copying any one board. The new distribution is a conservative blend, retains Minnesota and leaves .01 for unlisted teams. No resolution or announcement was inferred.

Exact accepted result: `Prediction recorded for question 981188: {'Miami Heat': 0.44, 'Cleveland Cavaliers': 0.3, 'Golden State Warriors': 0.14, 'Philadelphia 76ers': 0.09, 'Minnesota Timberwolves': 0.02}`. One call; no error/retry.

## q617889 — Vozinha's first completed club after Chaves: UPDATED

Exact criterion: first club joined after Chaves, via official club/player announcement or reliable contemporaneous reporting of a **completed move**; offers, negotiations and proposed transfers expressly do not count. No completed Vozinha move was found.

Old: `{"Colo-Colo":0.35,"Sport Recife":0.065,"Inter Miami":0.06,"Náutico":0.035,"Avaí":0.03}`; named `.54`, residual `.46`.
New accepted: `{"Colo-Colo":0.12,"Sport Recife":0.065,"Inter Miami":0.06,"Náutico":0.035,"Avaí":0.03}`; named `.31`, residual **.69**. Colo-Colo `-.23`; the other four remain unchanged; residual `+.23`.

- La Tercera, **July 18**, directly quotes agent Adilson dos Santos: contacts existed but were **“no es nada concreto y menos formal”**; Colo-Colo called approaches preliminary. This direct evidence justified yesterday's fall to .35, rather than giving the old reported formal offer decisive weight. https://www.latercera.com/el-deportivo/noticia/representante-de-vozinha-aclara-las-dudas-sobre-el-futuro-del-arquero-hubo-contactos-con-colo-colo/
- Cooperativa, **July 19, 08:40**, repeats the same direct denial and reports Venezuelan plus three/four Brazilian contacts without agreed destinations. https://www.cooperativa.cl/noticias/deportes/futbol/colo-colo/representante-de-vozinha-reconocio-contacto-de-colo-colo-veremos-que/2026-07-19/085141.html
- Material later evidence: Cooperativa, **July 19, 14:05**, says Vozinha's option cooled, his transfer was on the verge of collapse after another round, and Colo-Colo had advanced for Santiago Mele. https://www.cooperativa.cl/noticias/deportes/futbol/colo-colo/colo-colo-avanzo-por-santiago-mele-tras-enfriarse-la-opcion-de-vozinha/2026-07-19/140627.html
- TVN, **July 19**, quotes César Luis Merlo: Mele is Colo-Colo's new goalkeeper on a proposed one-year loan and “Lo de Vozinha nunca pasó de un ofrecimiento.” AS and Fox Sports independently report Mele's selection and failed Vozinha negotiations. https://www.tvn.cl/deportes/futbol-nacional/no-sera-vozinha-detallan-que-colo-colo-llego-a-acuerdo-santiago-mele- ; https://chile.as.com/futbol/colo-colo-tiene-nuevo-arquero-acuerdo-cerrado-f202607-n/ ; https://www.foxsports.com.mx/2026/07/19/santiago-mele-saldra-de-rayados-de-monterrey-para-ir-a-colo-colo-en-lugar-de-vozinha/
- Completion caveat: El Observador, **July 20, 14:18**, says Mele is still at details with Tuesday key; Bolavip, **July 20, 17:53**, says extraordinary board approval is still awaited. Mele is not treated as an officially completed transfer. https://www.elobservador.com.uy/seleccion/santiago-mele-esta-cerca-convertirse-nuevo-jugador-un-grande-sudamerica-luego-competir-vozinha-sensacion-del-mundial-2026-n6051373 ; https://bolavip.com/cl/colocolo/colo-colo-define-su-primer-refuerzo-y-se-complica-el-retorno-de-jordhy-thompson
- Ge, **July 18**, says Vozinha did not accept Colo-Colo's initial proposal and Avaí/Atlético-GO/Ceará did not open negotiations. The offer is not completion. https://ge.globo.com/futebol/copa-do-mundo/noticia/2026/07/18/sensacao-da-copa-do-mundo-vozinha-recebe-oferta-do-colo-colo.ghtml
Disposition: multiple credible, later reports of Mele winning the goalkeeper race materially reduce Vozinha/Colo-Colo, while pending Mele formalities preserve .12 for a failed alternative deal/revival. No official Vozinha destination emerged; stale alternative clubs receive no cosmetic repricing. The enlarged residual covers unnamed Brazilian/Venezuelan contacts, Monterrey and other qualifying clubs.

Exact accepted result: `Prediction recorded for question 617889: {'Colo-Colo': 0.12, 'Sport Recife': 0.065, 'Inter Miami': 0.06, 'Náutico': 0.035, 'Avaí': 0.03}`. One call; no error/retry.

## q131869 — India's first half-century in July Zimbabwe T20Is: UNCHANGED

Exact criterion: first Indian individual innings of at least 50 in the July men's Zimbabwe T20I series, established by official scorecards/contemporaneous reports. Aggregate runs, other opponents/formats and projections do not qualify.
Carried: `{"Abhishek Sharma":0.38,"Ishan Kishan":0.15,"Shreyas Iyer":0.13,"Vaibhav Sooryavanshi":0.12,"Tilak Varma":0.08}`; named `.86`, residual **.14**. **No submission**; valid forecast retained.
- India Today, **July 12**, confirms the actual schedule: **July 23, July 25 and July 26, all Harare**. None had been played by July 20; no XI, toss, innings or fifty is assumed. https://www.indiatoday.in/sports/cricket/story/india-tour-of-england-zimbabwe-prince-yadav-ravi-bishnoi-replace-injured-duo-2946169-2026-07-12
- ICC, **July 12**, confirms the current 15-player squad after **Ravi Bishnoi replaces injured Varun Chakaravarthy**. All five named batters remain eligible; Prabhsimran Singh, Rinku Singh, Shivam Dube and Suryansh Shedge preserve the residual. https://www.icc-cricket.com/news/india-name-injury-replacements-for-upcoming-white-ball-series
- InsideSport, **July 20, 2:09 PM**, reports Vaibhav, Ashok Sharma and Bishnoi arriving in Harare, others likely to join; this is not a withdrawal or XI. https://www.insidesport.in/cricket/vaibhav-sooryavanshi-ashok-sharma-reach-harare-for-zimbabwe-t20is-others-likely-to-join-soon/
- InsideSport, **July 20, 7:22 PM**, is editorial/lineup-and-weakness commentary, recycling England-series form (Vaibhav's 42, Tilak's role and statistics). It supplies no new completed innings, team sheet or withdrawal and is not enough to displace the calibrated order. https://www.insidesport.in/cricket/tilak-varma-vaibhav-sooryavanshi-problem-mistakes-shreyas-iyer-india-cant-repeat-vs-zimbabwe/
- ABP, **July
[...truncated]