# Parent execution log — July 14, 2026

## Start-of-day recovery

Created `submissions_2026-07-14.json` by filtering yesterday's registry to active IDs. Verified **223 unique forecasts exactly equal to the active set**. Removed q607314/q666563/q803035/q935518 after their reported resolutions and did not attempt retroactive correction. Rebuilt the local date-capped news index: **55,395 eligible articles**, 137 future/undated records excluded.

## Evidence ownership

Two bounded delegated reviews supplied general and other-sports records. Parent reviewed their literal criteria, actual JSON outputs, field eligibility, source dates and probability mapping. Parent separately completed football, venue/wildfire/typhoon and additional late-July checks. Research files are complete at 23 records, four of which intentionally copy exact baselines.

Important literal checks:

- Golden Boot resolves to the officially awarded leading scorer, using assists/minutes tiebreaks—not simply whoever is highest at any instant.
- Golden Ball is the tournament-wide official award, not team success, Golden Boot or pundit ranking.
- Open requires **outright first on the finalized second-round R&A leaderboard**, not a first-round lead or outright champion market.
- London mile resolves to the actual world-record holder at meeting conclusion, hence El Guerrouj if nobody sets a new record.
- F1 P2 is settled after Belgium, so Belgium's scoring and countback constraints eliminate all but Russell and Hamilton from the previous field.
- Syria requires official/SANA reporting, a completed permanent Rogers transfer requires an official club announcement, and the Gaza target compares **individual July 17 strikes**, not cumulative daily deaths.
- Rogers's possible negotiated personal terms, Syrian regional reports, F1 track offers, and public political reshuffle speculation were not described as completed official resolution events.

## Dispatched changes

The parent submitted exactly these 19 unique active qids, each once:

```text
131869 201629 241292 24813 249565 26225 329053 32938 425213
524604 556116 581542 592683 674079 872064 906651 918398 927657 981188
```

The exact distributions are preserved in `predictions/2026-07-14.json`, the merged `submissions_2026-07-14.json`, and the reasoned research JSON files. Every call returned `Prediction recorded`.

## Merger and validation

The merger now supports optional `updates_sports_secondary`, `parent_secondary` and `parent_late_july` source files, while requiring active-ID coverage, no duplicate qid updates, valid probabilities and equal-length source/date arrays. No-harness validation reported:

```text
active=223, covered=223, total_updates=19
change_counts_by_source={general:4, sports:5, sports_secondary:5,
                         parent_secondary:1, parent_late_july:4}
unchanged_evidence_entries_ignored=4
```

`--apply` then agreed with precisely 19 harness records and wrote the merged 223-entry registry. A separate audit confirmed:

- 223/223 coverage and exact active/set equality.
- 19/19 unique expected harness records and exact outcome/value equality with the registry.
- One-to-five non-placeholder outcomes, positive finite probabilities and each sum at most one.
- No submissions on resolved questions.
- Exhaustive feasible championship fields, valid semifinal branches and complete two-driver F1 feasibility set.

## Tomorrow-deadline review

- **q24813 Tour stage 11:** Merlier 0.40, Kooij 0.17, Philipsen 0.12, Girmay 0.105, Kanter 0.065, **residual 0.14**. DirectVelo confirms these riders classified after stage 10; stage 11's flat Vichy-Nevers profile is evaluated independently. Trentin's fever withdrawal and other riders' crashes were not misattributed to these sprinters.
- **q439898 Atlanta:** England 0.54, Argentina 0.46. FanDuel -128/+110 removes margin to approximately 0.5412/0.4588; no superseding confirmed-absence evidence justifies daily flipping. Rice/Bellingham are not assumed absent.

July 14 is fully reconciled and closed for advancement.
