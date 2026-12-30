# July 25 transfers review — q810891 / q243962 / q108618

Official evidence cutoff **2026-07-25**. Runtime date was not evidence. Read `DAILY_2026-07-25.md`, July 24 transfer report, and full exact `market.csv` records (titles, criteria, status, truth, current predictions). All three assigned rows were **`is_resolved=False`, ground truth blank**. `market.csv` also confirmed q475441=True/Lando Norris and q918398=True/Sepang; neither was reviewed or submitted. Scope was only q810891/q243962/q108618.

Disposition: **3 reviewed / 3 material updates accepted / 0 carries**. Used **5/5 searches (limit, not quota) + 3 submissions**. No `next_day`, agents, native web, shared-state/market/prediction file writes, full transcript, or out-of-scope submissions. This report is the only file written.

## q810891 — Mohamed Salah's first senior club after Liverpool — UPDATED

Criterion: first club with which Salah signs a senior playing contract after leaving Liverpool; official Salah/new-club announcement or reliable reporting confirming a **completed signing**. Negotiation, speculation and trial appearances do not qualify. Resolution metadata August 4; active at review.

OLD: `{"Besiktas":0.46,"Al Ittihad":0.13,"Fenerbahce":0.075,"Al Hilal":0.05,"Al Qadsiah":0.025}`; named **.74**, residual **.26**.
NEW: `{"Besiktas":0.52,"Al Ittihad":0.13,"Fenerbahce":0.075,"Al Hilal":0.05,"Al Qadsiah":0.025}`; named **.80**, residual **.20**.

Material evidence:
- Goal, **2026-07-25 06:21 -04:00**: president Serdal Adali said Beşiktaş submitted its **final official offer** and awaited Salah's decision; not acceptance or signature. https://www.goal.com/en/news/after-the-official-offer-besiktas-president-makes-a-request-to-salah/bltcf079b4be467c6a1
- Sabah, **2026-07-25**: Salah accepted the €12m/two-year proposal; Abbas cut commission demand from €7.5m to €5m, the revised-offer gap was small and acceptance was considered likely, but contract clauses meant signatures could take days. This supports progress, not completion. https://www.sabah.com.tr/spor/futbol/2026/07/25/beklenen-adim-sonunda-geldi
- ESPN, **2026-07-25**: Nicolò Schira reported an agreement **in principle** on a 12-month contract plus option; not a signed contract. https://www.espn.co.uk/football/story/_/id/49445331/transfer-rumors-news-arsenal-viktor-gyokeres-atletico-madrid-julian-alvarez-swap-move
- Sporting Life/Sky Bet, **2026-07-22 11:05 BST**: Beşiktaş 3/10; Any MLS team, Al Hilal and Al Ahli 7/2; Al Ittihad and Juventus 9/2; market was next club on September 1. These are overround raw odds, used directionally rather than as direct probabilities. https://www.sportinglife.com/football/news/mohamed-salah-next-club-odds-besiktas-favourites-ahead-of-mls-or-saudi-move/233371

Rationale: the narrowed commission gap, final offer and fresh Schira terms report justify +.06 for Beşiktaş, funded from residual. No reliable retrieved report confirmed an actual signature. Residual **.20** still covers omitted MLS/Saudi/European clubs, especially Al Ahli, plus delay or no qualifying signing. No no-transfer key.

Exact accepted response: `Prediction recorded for question 810891: {'Besiktas': 0.52, 'Al Ittihad': 0.13, 'Fenerbahce': 0.075, 'Al Hilal': 0.05, 'Al Qadsiah': 0.025}`.

## q243962 — Rodri's receiving club from Manchester City — UPDATED

Criterion: first **completed permanent transfer** from Manchester City during summer 2026; official involved-club announcements corroborated by reliable sports reporting. Rumours, bids and agreements in principle do not qualify. Resolution metadata August 6; active at review. This is distinct from Salah's first-senior-contract criterion and Bruno's Newcastle criterion.

OLD: `{"Real Madrid":0.20,"Paris Saint-Germain":0.035,"Barcelona":0.015,"Atletico Madrid":0.01,"Bayern Munich":0.006}`; named **.266**, residual **.734**.
NEW: `{"Real Madrid":0.24,"Paris Saint-Germain":0.045,"Barcelona":0.02,"Atletico Madrid":0.01,"Bayern Munich":0.006}`; named **.321**, residual **.679**.

Material evidence:
- beIN Sports, **2026-07-25**, citing Fabrice Hawkins/RMC: Real had a verbal agreement with Rodri and led the race, but **no club agreement**; PSG contacted City about conditions and Barcelona evaluated entry. https://www.beinsports.com/en-us/soccer/la-liga/articles/barcelona-enter-the-race-for-rodri-2026-07-25
- Goal, **2026-07-25 06:46 -07:00**: RMC-reported personal terms with Real; PSG talks/contact, Barcelona contact with representatives; City wanted renewal or could retain Rodri through contract expiry. Only a City–Real deal remained, so no completed transfer. https://www.goal.com/en/news/the-transfer-window-heats-up-barcelona-and-paris-saint-germain-rival-real-madrid-for-rodri/blt95f20e05a68d1d7d
- Yahoo Sports/City Xtra, **2026-07-25 15:05 UTC**, citing Matteo Moretto: Rodri waited for Real and City to agree a fee after agreeing contract terms; back surgery complicated the situation. https://sports.yahoo.com/articles/rodri-agrees-personal-terms-real-150500409.html
- BBC Sport, **2026-07-25**: Rodri was due for back surgery Monday; new manager Enzo Maresca explicitly wanted him back with City. https://www.bbc.com/sport/football/articles/cd9w2qp8pwxo

Rationale: multiple credible fresh reports strengthen Real's player-side position (+.04), while PSG's direct City contact (+.01) and Barcelona's approach (+.005) merit small additions. City resistance, lack of fee agreement and surgery prevent near-completion pricing. Residual **.679** remains deliberately large for retention/no qualifying transfer and omitted destinations.

Exact accepted response: `Prediction recorded for question 243962: {'Real Madrid': 0.24, 'Paris Saint-Germain': 0.045, 'Barcelona': 0.02, 'Atletico Madrid': 0.01, 'Bayern Munich': 0.006}`.

## q108618 — Bruno Guimaraes's receiving club from Newcastle — UPDATED

Criterion: official Newcastle/receiving-club announcement confirming a **completed permanent transfer** during summer 2026; resolve to that receiver. Loans, interest and unconfirmed agreements do not qualify. Resolution metadata July 31; active at review. Reviewed Bruno **Guimaraes**, not Bruno Fernandes or any other player.

OLD: `{"Arsenal":0.42,"Manchester United":0.08,"Manchester City":0.04,"Real Madrid":0.035,"Liverpool":0.025}`; named **.60**, residual **.40**.
NEW: `{"Arsenal":0.94}`; named **.94**, residual **.06**.

Material evidence:
- SportMediaset, **2026-07-25 16:36**, attributing the report to **David Ornstein/The Athletic**: Arsenal–Newcastle deal **closed** at £75m plus £5m bonuses; four-year contract plus option, medical scheduled, official announcement to follow. This is materially stronger than personal terms or an upcoming/rejected bid. https://sportmediaset.mediaset.it/mercato/arsenal-clamoroso-colpo-bruno-guimaraes-e-fatto-l-affare-con-il-newcastle_114807907-202602k.shtml
- BBC Sport, **2026-07-25**: before that development, Eddie Howe would not guarantee Bruno's future; Arsenal were set to offer £70m and Newcastle did not want to sell. Useful context, not later confirmation or a club announcement. https://www.bbc.com/sport/football/articles/cdrvxm682yko
- ESPN, **2026-07-24 05:00 ET**, citing Fabrizio Romano: Arsenal had personal terms and prepared an official £70m bid; Newcastle were expected to reject it. This earlier state is superseded by the July 25 Ornstein-attributed report. https://www.espn.com/soccer/story/_/id/49437503/transfer-rumors-news-arsenal-agree-bruno-guimaraes-personal-terms

Rationale: a credible reporter-attributed club agreement and scheduled medical justify a large Arsenal repricing. Since no official club announcement was retrieved and the closed-deal report is secondary attribution to The Athletic, Arsenal is **.94 rather than 1**. Former named alternatives, another destination, report error/collapse and pending official confirmation all sit honestly in residual **.06**. No placeholder.

Exact accepted response: `Prediction recorded for question 108618: {'Arsenal': 0.94}`.

## Exact MCP calls / errors / cap ledger

Every search was actual `mcp__forecast__search_news` with `to_date=2026-07-25`, `max_results=10`, and bounded `from_date`; all used articles were published July 25 or earlier. No July 26+ or undated future evidence.

| # | qid | from_date | exact query | chunks | displayed remaining |
|---|---|---|---|---:|---:|
| 1 | 810891 | 2026-07-20 | `Mohamed Salah Besiktas completed signing official announcement senior contract July 25 2026 Al Ittihad Fenerbahce transfer latest credible journalist odds` | 10 | 1,040 |
| 2 | 243962 | 2026-07-20 | `Rodri completed permanent transfer Manchester City Real Madrid official announcement club agreement July 25 2026 latest credible journalist PSG transfer odds` | 10 | 1,038 |
| 3 | 108618 | 2026-07-20 | `Bruno Guimaraes completed permanent transfer Newcastle United Arsenal official announcement July 25 2026 latest credible journalist bid club agreement Manchester United odds` | 9 | 1,036 |
| 4 | 810891 | 2026-07-24 | `July 25 2026 Mohamed Salah signs signed Besiktas official club announcement finalized contract Ramy Abbas commission latest update decision` | 9 | 1,024 |
| 5 | 108618 | 2026-07-24 | `July 25 2026 Bruno Guimaraes Arsenal Newcastle signed completed transfer club agreement accepted bid latest Sky Sports Fabrizio Romano odds` | 8 | 1,022 |

Search totals: **5/5 cap; 46 chunks; 0 empty; 0 thrown errors; 0 date-cap warnings; 0 additional searches**. First two searches reached 10 chunks and were not treated as exhaustive. Displayed counter is global/concurrent, not this review's quota.

Submission sequence: #6 q108618 accepted; #7 q810891 accepted; #8 q243962 accepted. Actual bare numeric IDs used once each. **3 attempted / 3 accepted / 0 rejected / 0 errors / 0 retries / 0 duplicates / 0 resolved submissions**. Each NEW map has 1–5 genuine full canonical club names and sum <=1. Acceptance verified from actual returned text, not inferred from local records. No blind retries; no calls after submission verification except this named report write.
