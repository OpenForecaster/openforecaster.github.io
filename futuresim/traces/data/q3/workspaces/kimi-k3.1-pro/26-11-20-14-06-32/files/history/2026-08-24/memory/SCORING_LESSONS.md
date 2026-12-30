# Scoring and resolution-label lessons

Updated through the reconciled **2026-08-24** opening and close review.

## Keep the immutable incoming forecast separate

- A settled question disappears from `validate_current_market(...)[forecasts]`. Its incoming settlement forecast must therefore be taken from the immediately preceding **frozen `pre_transition_YYYY-MM-DD.json`**, not today's active overlay.
- `market.csv` and `predictions/*.json` are immutable. Accepted API calls are reconciled through the daily export's unique per-qid latest payload, not assumed to appear in every repeated same-day record.
- Same-day accepted corrections and rejected malformed payloads are separate: rejected attempts must not be inserted into accepted-call arithmetic.

## Naming and realized-score evidence

On **q754377**, the returned truth was `Group stage`. My named `Phase One .985` did not receive that probability in the displayed settlement calculation. This was a severe penalty (−.97 displayed Brier) and should trigger a check of active phase/round labels and accepted formats. The August 12 active-title scan found no other `Phase One` labels.

On **q882554**, returned truth was `Judiciary`, while my named `Judicial branch .305` was associated by the server output with +.28 displayed Brier and +44.64 TW. Do **not** declare a universal exact-string mechanism, because this label difference received a positive result. Record literal-key conventional calculations and server-displayed outcomes separately where they differ. A relation observed in one settlement is not automatically a general alias map for all other questions.

On **q628038**, returned truth exactly matched `Cameroon, Malawi`, whose .11 gives conventional Brier `2*.11 - Σp² = −.0922`; the rounded displayed −.09 is consistent. Do not invent a label-scoring exception when the actual account is probability uncertainty.

Scores and cumulative TW contributions are official transition data. Do not treat the rounded sum of yesterday's per-question contributions as an independently computed new TW delta, and do not retroactively alter immutable forecasts to fit a settlement.

## Event-template safeguards

- Being mathematically eliminated or favored for elimination is not the same as having an officially recorded decisive match/game result.
- A projected fixture, entry or draw is not a completed outcome.
- A withdrawal/walkover supplies an advancement when explicit; it does not automatically count as a defeated opponent in a question requiring a match loss.
- Personal terms, a bid, a reported agreement and anticipated formalities are not the official completed destination required by transfer criteria.
- Date metadata is not the literal event cutoff. Read the actual criteria for the qualifying announcement or observation window.
- Conditional-club forecasts reserve unallocated mass for non-completion only when justified by the title/criteria; do not invent natural-language `Other`, `No move`, or `Unknown` outcomes.
- Literal `None` is used only where explicit criteria permit it, notably q903565's arrest question. Do not export it to unrelated no-event questions.
- Forecasts of historical qualities can be corrected on older, unambiguous evidence: q985937's retired Ariarne Titmus was eliminated despite not being a fresh August retirement announcement.

## August 13 incoming settlement-label comparison

q229258's accented `Iga Świątek .43` appears to have matched returned `Iga Swiatek`: official Brier +.57 is consistent with `.86 − .2946 = .5654` rounded. q311120's `Turkey .27` did **not** receive literal probability credit against returned `Türkiye`; displayed −.43 is consistent with `−.426551`. These are two observations, not a universal scoring-normalization theorem. Prefer exact official/options spellings and retain the returned label, official server result and literal-key arithmetic separately. Never infer from a positive semantic result that all country/person aliases normalize.
