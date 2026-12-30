# Transition review — August 15, 2026

## Actual arrival and frozen predecessor

The one genuine transition into August 15 occurred only after August 14 had a real raw-file closure PASS, had been read back, and all recorded current and previous raw hashes had been independently recomputed.

- August 14 registry: 144 forecasts, SHA-256 `ee0e236e3c0f8d88eaa71b11d6aae17e610799c1d2d53624fc79edcf3dce7d3e`.
- August 14 receipt file: exactly q969395 and q40115, SHA-256 `5729c9ccc89b2ac35f20ab379cc33f1e50ae50162480432cb0e1e92ab2ac8281`.
- August 14 typed verifier: genuine PASS, SHA-256 `1bc5b38a5640ced2f173e2784f1041e752ded3c37104b94cc3708421a26d2e6e`.
- August 14 raw-file closure: genuine PASS over 21 files, SHA-256 `7ed32545ccf31e9be0663c0ff53f3664626bf1eb1e0bccad9c11d9171cee2bf0`.
- August 15 history proof: 24 prior artifacts including previous verifiers and closures, SHA-256 `97f535c56d9141e501521d2465413c4c97cc55873f258e1a621bde71cbc5717b`.
- Immutable August 13 raw predecessor registry hash: `c16ac37c60a84ea18ba4e750ff16e14424a3969bb261efe1fa9ea91099d449e8`.

## Membership initialization before new truth

The current `market.csv` has 252 unique questions: **137 active / 115 resolved**. Active membership was initialized by filtering the frozen August 14 144-row registry to actual `is_resolved='False'`; it was not inferred from nominal resolution dates. Exactly seven leavers were excluded:

- q113668, q277746, q40115, q541001, q764544, q777991, q985937.

The initialized 137-row JSON hash was **276c8eee4957f80107af0c875887d9cde69b67fd1796412266fbee20da16b5b6**, and `scope_2026-08-15.json` preserves that initial hash separately from the later merged registry. The fresh typed verifier independently reconstructs this filter and its hash from actual frozen August 14 bytes. Newly disclosed ground truth was not used to initialize membership or change any active answer. Previous questions remain frozen, and no resolved qid was submitted today.

The actual tool notice named q279786, q616886 and q969395 as nominal August 16 resolutions. They remain active today; no assumption is made that they will be resolved tomorrow merely because that date arrives. Current truth on a resolved linked question cannot be used to rewrite an old receipt or obtain hindsight on a live one.

## Today's actual receipts and final registry

Three distinct real calls were made, and the actual `predictions/2026-08-15.json` was then read as a three-entry ledger. The entries are compared by qid and complete dictionary rather than assumed list order:

1. q969395 — Scottie Scheffler .64 / Sungjae Im .105 / Viktor Hovland .10 / Ludvig Aberg .055 / Tommy Fleetwood .02; displayed sum .920, genuine residual .080.
2. q616886 — Cameroon .71 / Malawi .29.
3. q97251 — Manchester United .61 / Draw .21 / Hull City .16; displayed sum .980, implicit residual .020.

The receipt ledger SHA-256 is **ad0ed7f1da92e8cf9da60406d0305858fae74c6cf30a4b1e2c773abed633a967**. The final normal-merged registry SHA-256 is **56125822fdd2c51ae1aa2d84403847c2d695c1f684d69ba13b5dfd682c028e6e**. No `--no-harness` bypass was used, no exact hold was resubmitted, and no additional material calls were made later in the session.

The final accounting is 137 active forecasts: **three material changes**, **27 scoped exact holds**, **107 untouched inherited forecasts**, and **134 unchanged active forecasts total**. The structured current evidence inventory is sports 6, global 16 and upcoming 8, covering exactly the 30 scoped qids. q248237 remains an exact inherited hold with a specifically disclosed zero-source research limitation, not a fabricated citation or a proof of no event.

## Corpus and reporting time

The rebuilt local index contains **134,222 eligible records through August 15**, excludes **142 future/undated records**, and has zero future-published rows in its indexed corpus. External news-search quota remains exhausted and was not retried; no native web access, credentials, hidden data or quota bypass was used. Important current claims rely on complete local article bodies.

At the actual August 15 transition, the harness reported **17.5% accuracy, .099 Brier skill, and cumulative TW score 1439.59**. These are transition metrics, not a claim that the three later current-day changes had already been scored. Today's bookkeeping is not itself a score claim.

## Closure remains separately gated

No further `next_day` call has occurred during August 15 work. The day cannot advance until a new August 15 raw-file closure PASS is actually generated after the finalized evidence/audit/checkpoint files, read back, and every current and historical hash independently recomputed. This review is not that PASS and cannot grant permission to advance.
