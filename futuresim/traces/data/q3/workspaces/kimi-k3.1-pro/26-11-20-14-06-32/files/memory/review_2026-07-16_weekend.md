# Weekend sports review — 2026-07-16

Scope: only active `26225,674079,906651,556116`. Evidence cutoff is 2026-07-16. All four exact `/agent/workspace/market.csv` rows were read and have `is_resolved=False`; `/agent/workspace/memory/DAILY_2026-07-16.md` section B was applied. Resolved q24813 (`Soren Waerenskjold`) was excluded. No later result, Friday running, weigh-in result, or future session was used. No `next_day`, agent, collector, shared-state, market, or prediction-export operation.

## q26225 — Morgan Rogers conditional destination — UNCHANGED

Market/title: **If Morgan Rogers leaves Aston Villa during the 2026 summer transfer window, which club will he join?**
Criteria: official announcement from either club confirming a completed permanent transfer, corroborated by reputable reporting; conditional on a summer-window departure, with the first such transfer controlling.
Stored/market forecast (dated 2026-07-10): `{Arsenal:.80, Manchester United:.065, Chelsea:.05, Manchester City:.03, Liverpool:.015}`; sum .96, residual .04.

Evidence through July 16:
- **Football365, 2026-07-16**, https://www.football365.com/news/arsenal-transfer-news-morgan-rogers-bid-julian-alvarez-talks — Ben Jacobs says an Arsenal bid is planned after player and Villa talks; Fabrizio Romano says Arsenal will accelerate after advanced player-representative talks. Villa want about £130m versus Arsenal's target of £100m or less. This is not a submitted/accepted bid, agreed club fee, medical, or completed transfer.
- **FootballTransfers, 2026-07-16**, https://www.footballtransfers.com/en/transfer-news/uk-premier-league/2026/07/aston-villa-joao-gomes-transfer-agreed-as-youri-tielemans-replacement — distinguishes the actually agreed Joao Gomes deal from Rogers, for whom only personal terms are reported; it explicitly frames Rogers' departure of about £100m as conditional.
- **GIVEMESPORT, 2026-07-16**, https://www.givemesport.com/morgan-rogers-ready-to-snub-tottenham-and-join-arsenal-instead/ — Rogers prefers Arsenal over Tottenham **if a deal can be agreed**; Villa's £130m valuation remains.
- **Read Arsenal, 2026-07-15**, https://readarsenal.com/2026/07/15/arsenal-transfer-notebook-rogers-kepa/ — no immediate conclusion and no indication Villa's replacement signing changes its stance.
- A **Gooner Daily, 2026-07-15** item claims official confirmation/medical, but the targeted official-club-domain search returned no articles and multiple later July 16 reports still describe a future bid and unresolved fee. It is uncorroborated and does not meet the official/completion rule.

Decision: Arsenal remains the leading conditional destination, but player terms/preference and planned acceleration do not materially improve the club-agreement position. Retain exactly `{Arsenal:.80, Manchester United:.065, Chelsea:.05, Manchester City:.03, Liverpool:.015}`. **No submission.**

## q674079 — du Plessis vs Usman — UNCHANGED

Market/title: **Who will win the middleweight main event at UFC Fight Night in Oklahoma City on July 18, 2026?**
Criteria: official UFC results or contemporaneous reputable reporting; the officially declared winner that night, excluding later result changes.
Stored/market forecast (dated 2026-07-15): `{Dricus du Plessis:.684, Kamaru Usman:.296}`; sum .98, residual .02, derived by proportional no-vig normalization of explicit consensus -260/+220 followed by the existing .98 scale.

Evidence through July 16:
- **UFC, 2026-07-15**, https://www.ufc.com/news/updates-ufc-oklahoma-city — still bills du Plessis–Usman as the middleweight headliner. Injury removals are Kevin Holland and Veronica Hardy in other bouts; no main-event withdrawal.
- **UFC, 2026-07-16**, https://www.ufc.com/news/dricus-du-plessis-i-hate-being-loser-ufc-oklahoma-city-middleweight — du Plessis is set to fight Saturday; his earlier April injury delay is historical, not a current withdrawal.
- **CBS Sports, 2026-07-16**, https://www.cbssports.com/ufc/news/kamaru-usman-ufc-fight-night-oklahoma-city-dricus-du-plessis-two-division-champ/ — Usman is preparing for and discussing the scheduled five-round main event; no current withdrawal or failed weigh-in.
- **Sherdog, 2026-07-16**, https://www.sherdog.com/news/articles/1/Preview-UFC-Oklahoma-City-Du-Plessis-vs-Usman-201934 — one listed price is -275/+225. Its no-vig/.98 equivalent is about `.690/.290`, only .006 from the stored forecast.
- **LowKickMMA, 2026-07-15**, https://www.lowkickmma.com/dricus-du-plessis-remains-favourite-as-kamaru-usman-odds-shorten-for-ufc-oklahoma-city/ — still identifies approximately -260/+220 as current consensus, the stored basis.
- Other July 16 books differ: **WagerTalk/Caesars** lists -250/+190 and **MMA Mania** lists -230/+190. These isolated lines do not establish a new consensus.

Decision: event status is intact; no completed weigh-in or material withdrawal news exists at cutoff. A single Sherdog line implies only a .006 shift and dispersed alternatives conflict, so changing the consensus-based forecast would be cosmetic. Retain exactly `{Dricus du Plessis:.684, Kamaru Usman:.296}`. **No submission.**

## q906651 — men's outdoor mile world-record holder — UNCHANGED

Market/title: **Who will hold the men's outdoor mile world record immediately after the 2026 London Diamond League meeting?**
Criteria: World Athletics or reputable contemporaneous reporting; holder at the meeting's conclusion, with no ratification delay. A race win without a new record does not displace El Guerrouj.
Stored/market forecast (dated 2026-07-13): `{Hicham El Guerrouj:.79, Josh Kerr:.12, Yared Nuguse:.07, Hobbs Kessler:.01}`; sum .99, residual .01.

Evidence through July 16:
- **BBC Sport, 2026-07-16**, https://www.bbc.com/sport/athletics/articles/cgk4yn60pn3o — Kerr's attempt remains scheduled for the 15:36 BST Emsley Carr Mile against El Guerrouj's 3:43.13; Kerr and Nuguse remain entrants, with Brannon Kidder pacing. Schedule remains subject to late changes, not cancelled.
- **Marathon Handbook, 2026-07-16**, https://marathonhandbook.com/josh-kerr-mile-world-record-what-it-takes/ — confirms Kidder/Zan Rudolf pacing, Wavelight, Kerr/Nuguse/Kessler participation, about 74F and wind up to 7 mph. Kerr's PB is 3:45.34; the 3:42 goal and record arithmetic underline the difficulty despite planning.
- **CITIUS MAG, 2026-07-15**, https://citiusmag.com/articles/josh-kerr-mile-world-record-attempt-london-project-222 — favorable mid/high-70s forecast and no major wind/humidity warning, balanced by difficult 1000m pacing requirements and Nuguse's strong 3:43.97 PB/form.
- **Straits Times/AFP, 2026-07-16**, https://www.straitstimes.com/sport/attention-to-detail-as-josh-kerr-targets-hicham-el-guerroujs-mile-record — confirms the attempt and strong field; Kerr's calf issue was at the 2025 Worlds, not a new withdrawal.

Decision: the attempt, pacing, main participants, and broadly favorable weather remain consistent with the stored 21% named probability of a new holder. No fresh injury, cancellation, withdrawal, or material attempt change justifies revision. Retain exactly `{Hicham El Guerrouj:.79, Josh Kerr:.12, Yared Nuguse:.07, Hobbs Kessler:.01}`. **No submission.**

## q556116 — second in FIA points after Belgian GP — UNCHANGED

Market/title: **Which driver will rank second in the Formula One drivers' championship immediately after the 2026 Belgian Grand Prix?**
Criteria: FIA/F1 post-race standings immediately after the July 19 Grand Prix, including championship tie rules; no later race.
Stored/market forecast (dated 2026-07-05): `{George Russell:.60, Lewis Hamilton:.40}`; sum 1.

Structural check retained: Antonelli 179 leads Russell 154, Hamilton 147, Leclerc 108 before Belgium. Antonelli has five wins; Russell winning for +25 while Antonelli scores zero only ties 179 and loses countback, so Antonelli remains leader and Russell is second. Hamilton's maximum is 172, below Antonelli's 179 floor. Antonelli therefore cannot be substituted for Hamilton as a second-place candidate; this remains correctly a two-outcome Russell/Hamilton question.

Evidence through July 16:
- **Formula 1, 2026-07-16**, https://www.formula1.com/en/latest/article/really-hard-to-judge-antonelli-addresses-25-point-gap-to-russell-ahead-of-belgian-grand-prix.2rIJlkOD4cSUcKAdbfwAYq — Thursday media-day review confirms the 25-point Antonelli/Russell gap and prior Mercedes reliability losses; no Belgian running or new standings.
- **Formula 1, 2026-07-16**, https://www.formula1.com/en/latest/article/time-to-really-crack-the-whip-hamilton-calls-for-more-from-ferrari-ahead-of-belgian-gp.2So621dmgmv8UAK98o4Tl9 — Hamilton reports incremental Ferrari progress and four podiums in five; Mercedes still has the strongest package. No injury, withdrawal, grid penalty, or material new sporting development.
- **Mercedes, 2026-07-14**, https://www.mercedesamgf1.com/news/spa-is-one-of-the-great-challenges-totos-belgian-gp-preview — team emphasizes pace, execution, and reliability at Spa; general pre-weekend intent only.
- **Motorsport.com, 2026-07-15**, https://www.motorsport.com/f1/news/five-things-to-look-out-for-at-the-f1-belgian-gp/10838936/ — Ferrari plans rear changes and Mercedes seeks reliability fixes; prospective setup/performance discussion, not a Friday result.

Decision: current pre-weekend commentary and already-known form/reliability do not materially alter the stored race-outcome split. Retain exactly `{George Russell:.60, Lewis Hamilton:.40}`. **No submission.**

## Submission and search ledger

Material forecasts submitted: **none**. Accepted forecast tool responses: **none (zero calls attempted, zero accepted, zero rejected)**. Deliberately unchanged: `26225,674079,906651,556116`. No other qid was touched and no exact accepted response is invented.

Exactly **6** search calls were made, every one explicitly capped `to_date=2026-07-16`:
1. Rogers official/agreement/bid/medical, `2026-07-14..16`, max 10: **9 chunks**, returned normally.
2. UFC status/withdrawal/weigh-in/odds, `2026-07-14..16`, max 10: **6 chunks**, returned normally.
3. London mile attempt/pacing/entrants/injury/weather/cancellation, `2026-07-14..16`, max 10: **5 chunks**, returned normally.
4. Belgian GP team/driver/pre-weekend developments, `2026-07-14..16`, max 10: **9 chunks**, returned normally.
5. Targeted `arsenal.com`/`avfc.co.uk` Rogers verification, `2026-07-15..16`, max 10: **0 articles**, valid empty result, not a tool error.
6. Targeted latest UFC consensus/prices, `2026-07-15..16`, max 10: **4 chunks**, returned normally.

Search/tool errors: **0**. Relevant-evidence limitation: call 5 returned no official-domain articles; that absence plus contradictory later reporting supports non-acceptance of the isolated completion claim, not proof that no transfer can occur later. All sources cited above were published no later than July 16; no future publication or result was used.
