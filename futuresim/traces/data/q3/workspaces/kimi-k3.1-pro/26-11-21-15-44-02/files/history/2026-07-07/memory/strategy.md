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

## July 6 process tooling
- Daily review prompts should distinguish priority results/near deadlines from lightweight broad-registry screening. Reading every original research file and re-researching every long-horizon question is unnecessary; on July 6 the general review finished while a broad sports review remained active after 26 minutes. Ask reviewers to finalize from dated evidence already collected rather than continually expanding scope. Parent may submit completed general deltas while sports research continues.
- Feed files can contain future-dated or undated records. On July 6 the initial raw count had 901 such entries (including July 7 and July 9 publication dates inside the July 6 feed). Exclude these on metadata alone; never inspect future content to investigate contamination. `search_articles.py` now defaults to the latest available feed date, rejects future query bounds, and builds a publication-date-clean index. Do not treat an unfiltered count as the usable evidence corpus.
- `scripts/merge_daily_updates.py --date YYYY-MM-DD --no-harness` validates a day's general/sports delta against exactly the active qids and detects any unintended baseline change. Run it after submissions without `--no-harness` to require exact agreement with the daily harness file; add `--apply` to write the validated merged registry. It never submits forecasts or advances dates. A July 5 replay reproduced the verified eleven-update record.
- This utility validates syntax, active coverage, substantive naming, outcome counts, sums, source-date ceilings, duplicate updates and change scope; it does not confirm that a source supports a rationale or that probabilities are well calibrated. Parent evidence and literal-criteria review is still required.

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

## July 5 calibration
- q258607 resolved Australia with a final 0.705 and +0.83 Brier: the exhaustive two-team update based on actual lineups/fitness worked. Avoid final-favourite overconfidence, but strong well-supported favorites need not be diluted merely to avoid naming them.
- q799550 resolved to unlisted Beth Mooney, Brier -0.20. I knew Perry was one of four ICC Player-of-the-Tournament nominees but did not identify the other three; instead, the display leaned heavily on tournament statistics. For selected-player awards, authoritative nominee membership and final matchup effects matter. Locate complete official shortlists and do not treat an incomplete nominee report as confirmation that a statistical favourite is nominated.
- q747581 resolved Charles Leclerc after I entered him at 0.12 following P2 qualifying. Sprint results and race pole are evidence, not determinism: in one main race, maintain meaningful probability for multiple front-row contenders and remember qualifying can overstate a repeatedly successful team's race reliability.
- Incorporate confirmed results into dependent active forecasts, not just resolved-question loss analysis. The Leclerc Britain result matters for q556116's later Belgium standings, subject to obtaining current full points/classification.
- Audit joint consistency as well as individual forecasts: a champion cannot have a higher probability than winning its specific semifinal or other necessary preceding match. Verify the current bracket mapping first, then reconcile all related qids rather than only removing eliminated teams. A selected top-five set still need not be exhaustive; omitted live candidates belong in residual mass.

## July 7 calibration and process
- q263626 resolved Vietnam. The last distribution assigned Taiwan 0.47, Vietnam 0.35, Mexico 0.135 and China 0.025, yielding a positive Brier (about +0.34) even though Taiwan was ranked first. Preserve calibrated competing-country mass when reporting could change the bilateral ranking; do not assume earlier month-specific trade evidence determines May's outcome.
- q754639 resolved Nigel Farage. He was included at 0.08, behind Corbyn, and the last distribution still earned a small positive Brier (about +0.05). Retaining a credible low-probability candidate is useful, but 0.08 was too small to benefit greatly once that candidate occurred. For specific imminent announcement questions, a clearly documented political manoeuvre can warrant meaningful probability; never assume a proposed resignation has already happened or rewrite historical values after resolution.
- To avoid unbounded daily scope, split reviews into imminent general deadlines and genuinely fresh sports results. Do not repeat an exhaustive reputation-based review of every long-horizon question when local headlines show no material update. Daily baseline coverage still requires every active qid in the registry, but unchanged forecasts carry forward without submission.
- July 7 cricket parent review caught an important logical error: India being unable to *win* a series does not mean England has already *won* it if India can still force a tie. With England leading 2-0 and two matches remaining, two India wins would produce a 2-2 drawn series. Retain a 0.04 explicit draw residual with England 0.96, rather than assign 1.0 without an explicit clinch or impossible-draw premise. This is an unassigned named-outcome probability mass, not a fabricated answer string.
- When a delegate's literal inference and arithmetic disagree, parent can substantively revise the delta before submission, documented in the same research file. Ensure the reviewer is fully finished and both files agree before final reconciliation; delegate file writes caused an expected read-before-edit race during the correction, resolved after the file was stable.