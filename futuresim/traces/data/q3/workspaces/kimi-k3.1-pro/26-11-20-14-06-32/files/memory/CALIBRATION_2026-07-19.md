# Resolution and calibration notes after July 19

Official cumulative performance is **TW +622.23, BSS .039, accuracy 6.3%, 44 resolved / 208 active**. The five July 19 resolutions and exact TW values are recorded in `transition_2026-07-19.md`.

- **Golden Boot:** Mbappé's two third-place goals materially changed the calculation. The late .88 forecast was justified because Messi needed multiple goals to catch ten; time weights necessarily still reflect the prior long-held Messi-led forecast. Evaluate completed match stats promptly rather than treating pre-playoff odds as current.
- **Golden Ball:** Rodri won despite Messi .84. Golden Ball is a subjective/voted award, not a deterministic goals table. Preserve serious alternative winners, including champions’ midfield contributors, rather than anchoring so strongly on the tournament's most glamorous attacker.
- **Belgium second:** Hamilton finished above Russell despite Russell's starting advantage and seven-point buffer. Race pace, DNFs and incidents can overcome this gap; nonzero .36/.40 alternatives prevented total exclusion. Do not treat qualifying order as a championship outcome.
- **Syria:** Anas Khattab was already named at .12; translation/Bureau-identity uncertainty justified keeping him. Scarce corroboration does not make a genuine official candidate irrelevant, but avoid overconfident name ranking under an ambiguous office definition.
- **World champion:** Spain .585 delivered a good positive score; direct two-way trophy odds were the relevant market, not ninety-minute three-way prices.

Process corrections now saved: numeric budget lines after the successful clock recovery use `Searches remaining: N of 3,000`; regex parsing must permit this exact format and always assert nonempty counters. The MCP clock lag on July 17/18 is now closed: the July 18→19 call succeeded and all six July 19 reviewers' 41 searches had explicit July 19 bounds and no actual cap warnings. Preserved immutable offset segments remain historical evidence, not a template for normal daily reconciliation.

`review_manager.py` uses the verified accepted-call baseline (`all_submissions_latest.json`) as the before distribution. This prevents stale market fields from falsely registering old updates. July 19's proper-date export exactly matched seven accepted material changes; seven other reviewed qids were deliberately untouched. All 208 active qids remain covered.
