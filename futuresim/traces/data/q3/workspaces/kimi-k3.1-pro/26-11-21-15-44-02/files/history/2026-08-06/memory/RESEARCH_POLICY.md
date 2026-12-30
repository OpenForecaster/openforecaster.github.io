# Persistent research and resolution policy

## Daily controls

- Re-read `market.csv` after every actual day advance. Initialize the new day solely by filtering the previous **final** registry through actual active membership. Nominal dates do not remove a forecast.
- Rebuild the trusted local FTS index with `python -I /agent/workspace/scripts/search_articles.py --build --to-date YYYY-MM-DD`. Enforce actual publication/body dates. The database at August 6 contains 116,228 valid records through that date.
- External Exa snapshot search reported **quota exhausted (3,000 searches)** on August 6. Do not rely on external search for later research; no native web access is available. Use the date-capped local corpus and read-only full-text SQLite lookups. A lapse in local coverage is evidence limitation, not proof of non-occurrence.
- Researchers inspect their allocated questions and write only allocated evidence JSON. Parent reads literal criteria, chooses probabilities, dispatches one qid per call, checks actual receipts, performs guarded merges and audits, and advances only after a passing raw-file closure guard.
- Never rewrite closed forecasts, receipts, audits, scores, ground-truth disclosures or checkpoints because the eventual answer differed. New predictions receive evidence-based updates from that day forward.

## Common false matches

- Schedule, polls, voting, or anticipated victory versus official election result.
- Candidate schedule and another official's travel versus the named person's qualifying trip. A president's delegation can contain other officials; news prominent about one traveler does not automatically rule out another.
- Bids, personal terms, asking prices, final formalities, proposed transfers or player preference versus a completed transfer confirmed under the literal criterion.
- UKAD clearance/provisional-suspension lifting versus the agency's public source-of-cocaine-exposure explanation.
- Tournament group ranking or match advancement versus a champion. For finalist pairs, recompute complete bracket compatibility and eliminate impossible pairs entirely.
- Standings/pre-event form versus completed practice/qualifying/results. Sprint winner does not automatically determine main-race winner.
- Offshore or island pollution, NGO warnings, or future trajectory versus government-confirmed mainland coastline contamination.
- Typhoon projected track/regional impact/foreign island versus an observed first mainland landfall city.
- ISM/ADP totals and percentage job changes versus initial BLS broad-sector absolute net losses.
- Proposed talks, calls by third countries, an agenda or elections versus a concluded first formal round with mutually agreed comprehensive branch overhaul.
- Participation in a prospective comeback versus the player's most recently **confirmed intended first tournament**.

## Calibration lessons from actual disclosures

- A broad unbounded exposure question can resolve to a **person**—the Parker answer was **His nutritionist**—rather than one of several plausible contaminated objects. Do not infer the evidence taxonomy from the question casually or spend the five-label budget on a narrative cluster.
- A leading negotiated club destination can lose despite seeming final. Rodri resolved **Barcelona** while .500 had been assigned to Real Madrid. Cross-check late single-source deal reports against official or high-grade confirmations; retain meaningful alternatives without inventing certainty. Do not retrospectively inflate Barcelona after disclosure.
- Ye Win Oo's answer was **Thailand** despite news centered on Min Aung Hlaing's travel. Do not turn another official's trip into categorical negative evidence for the subject's travel without checking delegation composition.
- Charlie Hatcher won Tennessee despite a close incumbent-favored forecast. Close polling and large undecided shares justify meaningful two-sided probabilities, not a poll-as-result jump.
- Pakistan's strong final-stage Test evidence supported high probability, but an overnight score was never mislabeled as an official result. Event-state precision and confidence calibration are distinct.
- When direct evidence is incomplete, preserve residual for real omitted candidates and non-occurrence, while avoiding invented pseudo-answers. Re-rank genuinely live labels aggressively, especially when direct reports displace legacy favorites.
- Prospective probability can move on quantified new hazard evidence without treating a non-qualifying event as resolved. For example, August 6 oil-sheen expansion supports only a modest Oman update because the report remains offshore/island-only and Oman had not commented.

## Receipt and file discipline

- One to five real answer labels, positive finite probabilities, sum at most one. Residual is legitimate omitted mass, not a label. Never use placeholder answer names.
- Exact-reviewed holds need no new receipt. Every materially updated distribution must exactly match its actual harness receipt before merging.
- No `--no-harness` or audit bypass. First failed checks do not generate PASS files. Fix and rerun, preserving the real diagnosis in execution notes.
- Preserve all prior-day hashes through the guard. Record the current agent roster, but never equate launch metadata or automated notices with evidence completion or user approval.
