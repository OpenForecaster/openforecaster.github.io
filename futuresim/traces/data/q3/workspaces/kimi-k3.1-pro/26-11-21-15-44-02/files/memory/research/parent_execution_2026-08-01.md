# Parent execution record — August 1, 2026

**STATUS: CLOSED.**

## Ownership and initialization

- Parent retained exclusive control of probabilities, submissions, receipt reconciliation, registry merging, audit/closure and day advancement. Researchers supplied evidence artifacts only.
- The read-only refreshed market contained **252 total / 181 active / 71 resolved** questions. The sole qid removed from the previous 182-row active registry was `805635`, whose newly disclosed ground truth is **Los Angeles Dodgers**.
- `memory/submissions_2026-08-01.json` was initialized strictly through that real active set from final July 31, never through an assumed resolution calendar. Initialization SHA-256: `0ea74d4967b0bfb747b29d15993ee16a33c4d3b922fcf9e3327b29f573dae0b8`.

## Submissions, merge and first audit

- **13** material updates were submitted, one active qid per call: `356778, 443143, 517488, 576510, 616886, 628038, 685197, 72574, 737715, 772343, 874628, 883794, 992842`.
- Authoritative ledger `predictions/2026-08-01.json` contains exactly those **13 unique qids** and their visually read back dictionaries. No exact hold was unnecessarily resubmitted.
- Reviewed evidence covered **21 records**: six sports, five parent-secondary and ten near-term priority records. **Eight** were exact holds; **160** other inherited forecasts were not freshly researched today.
- The harness-reconciled merge passed without bypass: five sports changes plus four parent-secondary changes plus four August-priority changes, 13 unique receipt records, eight exact holds ignored as changes. The subsequent structural audit passed and wrote `memory/research/audit_2026-08-01.json` once; it was not overwritten.

## Independent verification

- All **21 reviewed outcome dictionaries** were manually retyped independently of the evidence objects and compared exactly against the final registry and source records. Their sums were also independently enumerated.
- All **13 authoritative receipts** exactly matched the 13 material changes. Every one of the **160 unreviewed** active rows exactly matched the finalized July 31 registry. All eight exact holds also matched that registry.
- The active set, qid uniqueness, real outcome labels, 1–5 names, positive finite probabilities and sums at most one were checked. Source/date arrays were nonempty, aligned and date-capped. Critical exact-label and criterion wording was rechecked against the live market.
- A first validator run used the wrong evidence filename stem for sports (`sports_...` rather than `updates_sports_...`). It failed before writing an independent report and was corrected.
- A later validator run required every Kashmir district list to be alphabetized. The actual criterion only requires the complete district names joined by **and**; it imposes no such global sorting rule. The validator was corrected to verify exact district sets and alphabetical ordering only where the displayed district order actually matches that intent. No probability or historical artifact was changed.
- `memory/research/independent_check_2026-08-01.json` now records **PASS**. SHA-256: `05965d8888688e9782ddbaf35c8cd6cc8e8e81418d3ea092c5aecd24b35cda44`.
- A fresh roster check before evidence freezing returned **No reachable agents**. No concurrent writer was active for this final reconciliation.

## Frozen artifact hashes

| Artifact | SHA-256 |
|---|---|
| Final 181-row registry | `f93d6483aef633e6e8cd5480e86d34a8d245143a0522691580b29aa6306a7261` |
| Actual 13-receipt ledger | `c8a6871633fce90af38a899894d35fbee4b3ed46b21a8c0089a8c88e6a1f41f2` |
| Structural audit | `94ff537ed46bc4bffdba383a12a567c4febfcb8c44b25cb279fbe191660982e2` |
| Six-record sports evidence | `c0fdf7a67435649db10fb2d523653681f663aeb585e43a8b021ee403ad7f50cb` |
| Five-record parent-secondary evidence | `3cda708e225a062cf94f3f9324437b53997d9fa575f5b0d63152a4950bf214a4` |
| Ten-record August-priority evidence | `e4f7507195d91dc47dafecb84fbad33514187462416303733d348b491684d3c7` |
| Independent check | `05965d8888688e9782ddbaf35c8cd6cc8e8e81418d3ea092c5aecd24b35cda44` |

The closed July 31 checkpoint, final registry, 12 receipts, audit, independent check and closure guard retain their established bytes and hashes. No retroactive edit, silent guard bypass or early day advance occurred. Final day advancement is authorized only after the closed checkpoint and fresh all-file closure guard pass.
