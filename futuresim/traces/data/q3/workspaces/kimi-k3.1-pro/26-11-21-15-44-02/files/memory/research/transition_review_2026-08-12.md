# Transition and semantic observations — August 12, 2026

**Open-day control note; not a closed-day signoff and not an authorization to advance.**

After the 147-active-row registry had been initialized and all six removed qids checked through actual membership, the read-only market supplied these raw outcome labels:

| qid | Exact ground truth | Frozen final forecast retained in the historical registry |
|---|---|---|
| 422179 | NextVision Stabilized Systems | ICL Group .210; NextVision Stabilized Systems .170; three smaller companies totaling .022 |
| 459381 | Inter Milan | Inter Milan .150; Juventus .080; Everton .035 |
| 604201 | Oman | Oman .530; Yemen .075; Somalia .025; Eritrea .010; Djibouti .005 |
| 628038 | Cameroon, Malawi | Algeria/Morocco .476; Algeria/Cameroon .224; Malawi/Morocco .204; Cameroon/Malawi .096 |
| 754377 | Group stage | Phase One .740; Quarterfinals .150; Semifinals .065; Final .045 |
| 882554 | Judiciary | Electoral branch .520; Judicial branch .090; Legislative branch .025; Executive branch .015; Citizen branch .005 |

The final `my_prediction` fields on the resolved rows were also read directly and retain those actual label spellings. No closed dictionary is being retroactively relabelled.

## Literal meaning and answer naming

- Miami's raw criterion asks only for a tournament stage, with no supplied option list, and resolves upon elimination or tournament completion. It credits the furthest stage played. The raw truth is **Group stage**. Although Phase One could be interpreted as a competition-era synonym, the displayed final stage label differs; no blanket alias scoring inference is made.
- Venezuela's criterion asks for the common name of the branch that both sides agreed to comprehensively overhaul, not an individual court or official. The raw truth is **Judiciary**. The frozen forecast's Electoral-branch lead reflected the electoral-council aim, while its smaller `Judicial branch` label was not the exact ground-truth string. For future unconstrained string answers, use the standard authoritative terminology rather than a self-created synonym when the administrative meaning is equivalent.
- The disclosed Cameroon–Malawi final-pair outcome is current information relevant to the separate still-active champion market. It eliminates Morocco and Algeria as champion candidates without inventing a missing scoreline. Today's q616886 revision explicitly conditions the prior champion weights on those two finalists. This is a cross-market field update, not retroactive editing of the prior finalist probabilities.
- For Toronto, the completed Rybakina–Osaka result and Bencic withdrawal are explicitly reported and materially change the live champion field. The normalized .665 surviving original mass supplies a transparent update. No semifinal winner is inferred from the semifinal schedule.

## Scoring caution

The transition's displayed final Brier values can be reconciled with the complete frozen outcome dictionaries. In particular, `1 - [(.09-1)^2 + .52^2 + .025^2 + .015^2 + .005^2] = -.099375`, rounding to the reported **-.10** for Venezuela. This is consistent with the semantic match **Judiciary = Judicial branch**, while treating them as unrelated would have produced −.279375, not the reported value. Miami's reported **-.58** matches `1 - [1 + .74^2 + .15^2 + .065^2 + .045^2] = -.57635`, which is the no-match case for **Group stage** versus **Phase One**.

These six reported outcomes are evidence of answer-label handling, not hidden truth about active questions or a general license to invent synonyms. The prudent prospective lesson is concrete: standard `Judicial branch` received the applicable semantic match for `Judiciary`, whereas the competition-specific `Phase One` did not receive a match for the disclosed `Group stage`. Use canonical standard event/stage wording in future unconstrained string forecasts. The earlier caution about residual mass and its lack of credit for an omitted true named answer remains in force; no implicit residual is reported as an actual named answer. Continue applying the stated maximum-five-real-outcome, positive-probability, sum-at-most-one rules, without investigating hidden test answers or scorer internals.

The disclosed outcomes are calibration evidence: NextVision, Inter Milan and Oman rewarded retaining genuine candidates at partial probabilities, while the low Cameroon–Malawi pair allocation and wrong/differently labelled stage/branch answers show the cost of uncertain wording and event interpretation. The near-certain Romania failure and the unfound stadium announcement source remain separate prior lessons, not rationales for arbitrary late probability changes today.
