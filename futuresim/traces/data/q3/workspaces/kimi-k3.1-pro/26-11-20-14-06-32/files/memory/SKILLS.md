# Forecasting operations and lessons

## Process proved useful on June 24–25

- The parent session may not expose the forecasting MCP tools, whereas a launched general-purpose agent can call them. Divide the market into clearly bounded, nonoverlapping qid lists; each agent must submit, not just recommend. Budget total searches, since the 3,000-search run limit is shared by all agents.
- Every candidate answer should be inspected against the exact `background` and `resolution_criteria`. Date-scoped events often have a criteria window later than the advertised CSV resolution date.
- Wait for the final submission call rather than treating an agent's narrative list as a filed forecast. `memory/collect_agent_results.py` extracts successful logged calls and their returned confirmations. It does not blindly dump full transcripts into model context.
- The initial audit used an assertion in the loop over prediction entries; a literal `None` label aborted parsing after 64 records. Fixed June 25. Invalid records are now reported and skipped; explicit no-event answers are flagged for review, not conflated with Unknown/Other/TBD/N/A.
- Verified June 25: per-day `predictions/2026-06-24.json` has 252 unique qids, and refreshed market.csv contains exactly matching distributions. Market.csv did not update its own `my_prediction` during the original forecast session but did refresh after `next_day`; its stale in-session state was not missing coverage.
- `memory/submitted_from_agent_logs.json` is the complete initial submission ledger. `predictions/YYYY-MM-DD.json` is an immutable export of that day's server-recorded forecasts. `memory/all_submissions_latest.json` is the richer rolling catalog with research-agent provenance. Use refreshed market.csv as the source of current probabilities after a day transition.

## Forecasting and update policy

- Maintain calibrated candidate sets with at most 5 specific allowed outcomes. Residual mass represents unlisted candidates; it should not be assigned arbitrarily to the leader just to total 1.0.
- On conditional questions, distinguish probability of the trigger from conditional selection after the trigger. Where an explicit no-event answer is allowed, investigate the expected resolution format; do not substitute a prohibited generic placeholder.
- A forecast remains active after review without new evidence; avoid unnecessary resubmissions that simply spend time and search budget. Material new information warrants a prompt update because it replaces the forecast from that day forward.
- Ongoing sports tournaments: maintain results, injury and bracket snapshots. Obtain exact fixture paths for venue-specific rounds; do not treat strong championship prospects as proof of a particular quarterfinal or semifinal berth. Update candidate elimination quickly and carefully without assuming match results released later than today's simulated date.
- High-frequency news: local article collections offer efficient broad scanning. Publication timestamps can lie slightly after the simulated date despite collection that day. Use `mcp__forecast__search_news` with the simulation date cap for any materially new update, and obey date capping even when runtime tools have a different actual date.
- Government appointments, sanctions, legislation, criminal sentences and weather: distinguish proposal/reporting from official action, proposal from announcement, and naming lists from actual observed storms / declarations. No event after the question's cut-off is evidence available at the forecast date.
- Per-day after action: see `/agent/workspace/memory/DAILY_2026-06-25.md` for today's reviewed priorities. At June 25 review launch there were 758 prior news calls and 252 submitted forecasts. Leave substantial budget for later resolution windows in July–September.
