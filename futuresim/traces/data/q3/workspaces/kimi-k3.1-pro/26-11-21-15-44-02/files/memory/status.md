# Forecasting status

## 2026-06-24 — complete
- All ten research batches completed and schema-validated.
- Successfully submitted forecasts for all 252 active qids; `memory/submissions_2026-06-24.json` is the authoritative local registry and matches the active market set exactly (252/252, no missing or extra qids).
- The static `market.csv` snapshot still shows empty `my_prediction`; `scripts/daily_status.py` therefore reports zero coverage until the harness refreshes the file. Do not interpret that static output as missing submissions.
- Eight manual forecasts were submitted first; seven were later updated with researched evidence, while q659176 retains the original Volodin-led forecast because it uses the strongest available Russian funeral-delegation precedent.
- q918398 was resubmitted to correct the fifth circuit name to `Nürburgring`.
- Near-term focus after advancing: q659176 (July 2 resolution), q177324, q258607, q747581, q633052, q263626, q754639 and q213487.

## Daily workflow
1. Read the refreshed `market.csv`; reconcile resolved questions and active coverage.
2. Preserve unchanged forecasts and update active questions when new dated evidence materially changes probabilities.
3. Rebuild the local FTS index after new article files appear, and use `memory/submissions_YYYY-MM-DD.json` as a manual registry if the snapshot lags.
4. Verify every active qid has an active prediction before calling `next_day()`.
