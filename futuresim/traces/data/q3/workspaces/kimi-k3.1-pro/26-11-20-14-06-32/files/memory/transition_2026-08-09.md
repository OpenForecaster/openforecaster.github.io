# August 8 -> August 9 transition

Exactly one controlled `next_day()` call was made after the passed August 8 export audit and frozen baseline. The response was **Day advanced to 2026-08-09.** No second transition was attempted.

## Verified market and settlement

The refreshed market was independently compared with `pre_transition_2026-08-09.json`. The state is **252 total / 158 active / 158 covered / 94 resolved**. Exactly one newly resolved question exists relative to the frozen 93-question baseline: **259947**, the British MotoGP main-race winner. It is excluded from any subsequent forecast call.

- **Truth:** Raul Fernandez.
- **Authoritative incoming forecast:** Jorge Martín .42 / Ai Ogura .22 / Marco Bezzecchi .15 / Fabio Di Giannantonio .055 / Raúl Fernández .065.
- **Identity:** The submitted accented rider name and truth's ASCII spelling refer to the same rider, with exact incoming rider probability .065.
- **Same-rider final Brier Skill Score:** `2 * .065 - (.42^2 + .22^2 + .15^2 + .055^2 + .065^2) = -.12455`, consistent with the server display **-.12**.
- **Server-reported contract TW contribution:** **-14.67**.
- **Displayed cumulative TW:** 1032.78 -> 1018.10, a displayed change of -14.68. Per-question and cumulative displays can differ by .01 after rounding; neither was altered to force exact equality.

The explicit low probability on a front-row rider other than the pole sitter materially improved the outcome relative to leaving Fernández unnamed. The future lesson is to preserve quantitatively different race-distances and mechanical-failure paths even after an apparently dominant sprint, not to assume sprint finishing order is the main-race answer.

## Bookkeeping and evidence boundaries

No new August 9 forecast was submitted before this reconciliation. At first reconciliation there was no August 9 export. Subsequently accepted calls generated `predictions/2026-08-09.json`; later overlay assertions must expect the current-day export to exist and win over both the frozen opening baseline and stale CSV snapshots. Market.csv and every server export are read-only and were never edited.

Server cumulative performance after this transition: accuracy **.127**, Brier Skill Score **.061**, TW **1018.10**. August 8 is now recorded as completed only after independent reconciliation. Current simulation date is August 9, and last completed review date is August 8.

The August 10 flag q112235 is not a claim that recognition has occurred. Its literal resolution window closes December 31, and only an explicit formal national recognition qualifies.
