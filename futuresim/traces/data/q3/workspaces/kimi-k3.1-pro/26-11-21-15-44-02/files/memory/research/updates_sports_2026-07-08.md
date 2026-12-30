# Sports research delta — 2026-07-08

## Scope and evidence cutoff

- **Evidence cutoff: 2026-07-08.** This is a bounded delta against `/agent/workspace/memory/submissions_2026-07-08.json`, using the exact criteria in `/agent/workspace/memory/questions.json` and the known July 7 handoff. It does not submit forecasts, advance the day, modify the registry, or alter an earlier file.
- Searches used the trusted local article index with explicit July 7–8 or July 8-only bounds. No future-dated metadata was used. The cited July 9 report excluded from evidence did not support any update. No native web search was used and no MCP search result is relied upon.
- Completed quarterfinals are distinguished from Wednesday previews and Friday schedules. Probabilities are absolute, positive and displayed as no more than five genuine answers. Small live fields are exhaustive only where stated; this is not automatic normalization of a previously capped list.

## Material updates — four qids

### q562262 — England–India T20 series winner

| Outcome | Baseline | Proposed |
|---|---:|---:|
| England | 0.960 | **1.000** |
| Drawn-series residual | 0.040 | **removed on explicit clinch reporting** |

The fourth T20 is still scheduled for Thursday July 9 at Bristol; no result for it is inferred. The reason for changing the forecast is instead the new criterion-level wording. [Hindustan Times, July 8](https://www.hindustantimes.com/cricket/shreyas-iyers-rough-start-prompts-backing-he-will-realise-what-to-say-and-what-not-to-say-101783511541818-amp.html) explicitly calls England's 2-0 position after three matches an **“unassailable lead in the series.”** A [second July 8 report](https://www.hindustantimes.com/cricket/srikkanth-tears-into-team-india-management-for-shielding-tilak-varma-vs-fast-bowling-hell-soon-become-captain-101783516210343-amp.html) independently says England have **“already secured the series”** with matches remaining.

That directly supplies the clinch language missing from the July 7 handoff, rather than converting India's inability to win outright into an England victory by assumption. [The July 7 match report](https://www.khaleejtimes.com/sports/cricket/india-blown-away-by-england-pace-attack-in-third-t20i) remains the source for the completed third match and Thursday's fourth-match schedule.

### q742225 — Wimbledon men's champion

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Jannik Sinner | 0.625 | **0.655** |
| Novak Djokovic | 0.145 | **0.130** |
| Alexander Zverev | 0.095 | **0.190** |
| Arthur Fery | live residual | **0.025** |
| Felix Auger-Aliassime | 0.050 | eliminated |
| Taylor Fritz | 0.050 | eliminated |
| Flavio Cobolli | live residual | eliminated |

The four-name proposed set is exhaustive and sums to **1.000**. Only Sinner, Djokovic, Zverev and Fery remain live.

- [Djokovic's completed quarterfinal, July 8](https://www.aljazeera.com/sports/2026/7/8/djokovic-wins-five-hour-epic-to-earn-sinner-showdown-at-wimbledon): Djokovic beat Auger-Aliassime **7-6(10), 3-6, 6-3, 6-7(4), 7-6(4)** in **five hours 15 minutes**, was hurt in the first set, and will play Sinner on Friday. His title share is tempered by that physical toll rather than increased mechanically for advancement.
- [Wednesday's Wimbledon roundup, July 8](https://www.aljazeera.com/sports/2026/7/8/wildcard-fery-faces-zverev-in-wimbledon-semis-as-kostyuk-meets-noskova): **Fery beat Cobolli 6-4, 7-6(4), 6-0** and **Zverev beat Fritz 6-4, 6-4, 6-2**. They form the other Friday semifinal. Fritz was dealing with knee tendonitis, as detailed in the [match report](https://www.khaleejtimes.com/sports/tennis/fery-keeps-britain-believing-ahead-of-zverev-showdown-at-wimbledon).

Sinner remains favourite; Zverev gains substantially from his now-confirmed route, and Fery's live underdog share is explicit. No semifinal result or finalist is assumed.

### q846335 — Wimbledon women's champion

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Karolina Muchova | 0.260 | **0.300** |
| Coco Gauff | 0.240 | **0.260** |
| Marta Kostyuk | 0.140 | **0.240** |
| Linda Noskova | 0.110 | **0.200** |
| Jasmine Paolini | 0.160 | eliminated |
| Elise Mertens | 0.090 residual | eliminated |

The four live players are exhaustive and sum to **1.000**. [Kostyuk beat Paolini 6-3, 6-2](https://www.straitstimes.com/sport/tennis/kostyuk-makes-quick-work-of-paolini-to-take-wimbledon-semi-final-slot), and [Noskova beat Mertens 6-3, 7-5](https://www.straitstimes.com/sport/tennis/noskova-downs-mertens-to-reach-first-grand-slam-semi-final), both completed Wednesday results. They meet Thursday for a place in the final. Muchova–Gauff was already verified on July 7. The [combined semifinal report](https://www.aljazeera.com/sports/2026/7/8/wildcard-fery-faces-zverev-in-wimbledon-semis-as-kostyuk-meets-noskova) also notes Kostyuk's only prior meeting with Noskova was a straight-sets Madrid quarterfinal win this year.

The pre-existing narrow Muchova-over-Gauff ordering is retained; Kostyuk and Noskova receive most of the probability freed by the players they defeated. Neither women's semifinal has been played.

### q985440 — First player to reach the Wimbledon men's final

| Outcome | Baseline | Proposed |
|---|---:|---:|
| Jannik Sinner | 0.540 | **0.600** |
| Novak Djokovic | 0.210 | **0.200** |
| Alexander Zverev | residual | **0.150** |
| Arthur Fery | residual | **0.050** |
| Felix Auger-Aliassime | 0.080 | eliminated |
| Taylor Fritz | 0.050 | eliminated |
| Flavio Cobolli | residual | eliminated |

This is specifically the **winner of the first completed semifinal**, not a generic title-favourite display. The four live answers sum to **1.000**, but the **0.20 combined Zverev/Fery allocation is deliberately preserved because the Friday order is not established**.

Both actual semifinal pairings are confirmed by the completed Djokovic and Wednesday-roundup reports above. However, those articles say only that the matches are on Friday; they do not state which goes first. The focused local order-of-play search found only [Wednesday's order](https://www.straitstimes.com/sport/tennis/zverev-and-kostyuk-bid-to-continue-dominance-in-quarter-finals-at-wimbledon), not Friday's men's order. The proposed unconditional mapping therefore keeps **0.80 for Sinner/Djokovic and 0.20 for Zverev/Fery**, with Sinner and Zverev favoured within their respective pairings. It must not be replaced by a Sinner/Djokovic-only exhaustive pair without an actual order report.

**Residual match-order ambiguity:** no first semifinal is confirmed and no semifinal has been completed. Bottom-half players are not zeroed by a conventional top/bottom assumption. If a reliable Friday order subsequently identifies Zverev–Fery first, the appropriate mapping would instead be concentrated on Zverev/Fery, not the current top-half-weighted distribution.

## World Cup — no updates

- **q199448 France–Morocco:** unchanged at **France 0.61 / Morocco 0.39**, exhaustive. [The July 8 schedule](https://www.aljazeera.com/news/2026/7/8/world-cup-2026-quarterfinals-full-schedule-and-egypt-fifa-dispute) places the match on **Thursday July 9 at 20:00 GMT** in Boston; Wednesday is explicitly a tournament rest day, so no quarterfinal result has occurred.
- [France's July 8 availability report](https://www.straitstimes.com/sport/football/france-must-be-even-more-efficient-in-attack-against-morocco-says-deschamps) says Tchouameni might train and all other players are available; des Champs had not confirmed his fitness. [The prevailing preview](https://www.straitstimes.com/sport/football/morocco-offer-france-first-real-test-of-world-cup-credentials) says France will probably be without him and Morocco expect to be without striker Ismael Saibari. These are uncrystallized selection uncertainties on both sides, not a completed result or confirmed lineup shift sufficient to displace the baseline. FIFA upheld Olise's yellow card, but he is available Thursday; the booking creates only a conditional semifinal suspension risk. No odds change is made from generic preview assessments.
- **q935518, q241292, q201629, q581542 and q592683:** unchanged. The Dallas four-country forecast still sums to one (**France 0.375 / Spain 0.360 / Morocco 0.135 / Belgium 0.130**), and the Atlanta route is untouched. [The July 8 Golden Boot table](https://www.aljazeera.com/sports/2026/7/8/fifa-world-cup-golden-boot-race-messi-leads-mbappe-haaland-before-quarterfinals) confirms **Messi 8 goals/1 assist, Mbappe 7/2, Haaland 7/0 and Kane 6/1** but does not alter the eight-goal lead already incorporated on July 7. No new quarterfinal goals, award result, semifinal participant or third-place participant is assumed. Accordingly there is no new material team/award propagation to justify mechanically re-pricing these dependent questions.

## Other required checks — unchanged

- **q24813 Tour de France stage 11:** no stage-11 classification or sprinter withdrawal found. The July 8 result is explicitly **stage four**, not stage 11. Baseline remains Philipsen 0.265 / Merlier 0.245 / Pedersen 0.190 / Girmay 0.060 plus open residual.
- **q897546 German MotoGP:** no qualifying result, main-race result or material status change found; the race remains scheduled for July 12. Baseline remains Marc Marquez 0.300 / Martin 0.225 / Di Giannantonio 0.125 / Ogura 0.120 / Bezzecchi 0.080.
- **q607314 MLB All-Star MVP:** roster items include Byron Buxton's 10-day IL placement and pitching replacements, but no displayed leading hitter was removed and no All-Star Game performance has occurred. These items do not materially change the five named MVP probabilities. Baseline remains Ohtani 0.090 / Alvarez 0.085 / Witt 0.075 / Caminero 0.065 / Schwarber 0.060 plus residual.
- **q981188 LeBron James team choice:** no public team choice on July 8 found. The July 7 Lakers report still describes him as **“still choosing a new team.”** Baseline remains Cavaliers 0.530 / Warriors 0.160 / Heat 0.120 / 76ers 0.065 / Timberwolves 0.055 plus residual.
- **Transfers:** actual signings found were Alexia Putellas to London City and Jaidon Anthony to Brentford. Neither supplies a signed outcome for the targeted active transfer questions or a basis to re-price the highest-Premier-League-fee question; no LeBron announcement is disguised as a transfer item.

## Delta and validation summary

The accompanying JSON contains exactly **4 updates**: **q562262, q742225, q846335 and q985440**. Each has one to four specific real outcomes, finite positive probabilities with sums no greater than one, and equal-length source URL/date arrays dated no later than **2026-07-08**. Wimbledon champion probabilities include only verified semifinalists. The first-finalist distribution is intentionally distinct from the men's champion distribution and remains explicitly sensitive to the unverified Friday match order.
