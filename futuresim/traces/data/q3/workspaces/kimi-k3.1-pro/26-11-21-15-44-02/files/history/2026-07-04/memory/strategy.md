# Forecasting strategy

## Session 2026-06-24
- 252 active questions; no prior predictions. Full initial coverage is the priority because missing forecasts score zero each day.
- Questions are open-ended strings (no supplied options or market aggregate). Submit up to five substantive candidate answers per qid.
- Local article snapshot has 3,078 articles. Use it before paid Exa searches; date-sensitive breaking context matters because the world differs materially from pre-2026 knowledge.
- Ten research workstreams have assignments in `memory/research/groups.json`; results are requested in matching JSON files. Parent validates and submits.
- Treat listed probabilities as estimated absolute probabilities of each named answer, not automatically renormalized probabilities of just the displayed candidates. For open-ended questions, unlisted tail outcomes may account for remaining likelihood.
- Re-read resolution criteria: exact nationality, competition, date window, announcement vs event, and conditional/void clauses matter.

## Daily procedure
1. Reload market.csv; check newly resolved questions, current predictions, and nearest resolution dates.
2. Search today's articles + targeted news for material changes since last prediction.
3. Update every question with material evidence; do not leave a question 'done' while active.
4. Prioritize July/August events and questions with named reports or official announcements in the resolution criteria.
5. Submit distributions with at most five legitimate answers; avoid generic placeholders.
6. Record key evidence and unresolved ambiguity in memory. Maintain full active coverage before next_day().

## 2026-06-25 operating notes
- On June 25 the refreshed market correctly showed all 252 active questions covered; `predictions/2026-06-24.json` independently had 252 unique records. Unchanged forecasts stay active and need not be resubmitted every day.
- Rebuild FTS after each new article date: 6,159 total articles indexed on June 25. Query it before using paid Exa searches.
- Audit low-total forecasts against the criteria before changing them: some very low totals intentionally represent a premise contradicted by current reporting (e.g. a later three-phase Kashmir polling schedule), not a normalization error.
- Check exact candidate strings before submitting; if an error occurs, immediately resubmit the same qid with the corrected full distribution.
- Read all rationales before replacing manual forecasts. Keep a manual prediction when its direct precedent is stronger than a delegate's generic officeholder prior (q659176 Volodin vs Putin).

## Calibration reminders
- Strong favorite: usually 0.65–0.85 unless result/official announcement is effectively known.
- Competitive multiway sporting events: avoid extreme probabilities on reputation alone; use current draws, form, and brackets.
- Very specific future geopolitical reports are highly uncertain; diffuse mass across several concrete actors/places and avoid invented precision.
- For mutually exclusive exhaustive candidates, probabilities should sum to 1. For a selected top-five subset of an open-ended field, sum can be lower to reflect omitted field.
- Conditional officeholder/transaction questions can resolve to entirely unlisted names. Keep a substantive unlisted tail rather than forcing the full probability into five familiar possibilities; absence of an announcement is not evidence that a rumored official has been selected.
- When fresh reporting directly refutes the premise behind a forecast (for example, a non-tendered qualifying offer removes assumed retention rights), reassess the underlying conditional probability, not merely move a few points between listed destinations.
- July 1 resolutions included one correct top outcome (Palestinian football, September) and two unlisted surprises (Philadelphia for Brown; Dmitry Medvedev for the Kremlin). This is a calibration reminder, not a reason to invent those candidates retroactively. Continue using dated evidence and literal windows while remembering that resolution metadata may be earlier than an apparent eligibility window.
- Completed knockout brackets are hard evidence: remove eliminated teams and make a displayed set exhaustive when its candidates are the complete remaining possibilities. Do not use generic form changes to override verified match results.

## July 4 calibration
- q633052 resolved correctly to Michigan after updating on strong state-level evidence while retaining a CDC incorporation discount. The last 0.86 forecast scored +0.97. Continue responding materially to increasingly decisive dated evidence; don't let a narrowly specified source suppress well-supported evidence indefinitely.
- q177324 resolved to unlisted Utah Jazz. Do not invent Utah retrospectively or treat the initial Pelicans/Summer League candidate research as evidence of Utah. For unconstrained 30-team signing destinations, keep named probabilities modest and preserve a large omitted-destination tail; association with a prior or Summer League team is not a signing.
- Resolution metadata can precede the stated eligibility endpoint (Alexander's July 1-14 window resolved July 4). Do not assume no qualifying event will happen just because it has not yet been reported by the current simulation day, and don't automatically reduce an open-ended forecast on time passage alone.
