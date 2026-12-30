# July 13 to July 14, 2026 transition

Sole transition agent `a7234ce2e82f74ee7` called next_day exactly once, with no news searches, forecasts, file edits or errors. The transition output gave titles rather than qids; subsequent exact fresh-market mapping verified:

| qid | Ground truth | Reported Brier | Reported TW |
|---|---|---:|---:|
| 607314 | Cody Bellinger | -0.02 | -1.35 |
| 666563 | Wang Huning | -0.44 | -44.25 |
| 803035 | New York | +0.76 | +76.39 |
| 935518 | Spain | +0.33 | +30.22 |

The transitions tool displayed rounded loss distributions (e.g. .04 for .045, .04 for .035, .58/.42 for .578/.422); accepted July13 logs/export retain exact values. Four-event TW delta +61.01. Cumulative **accuracy 5.6%, Brier Skill Score 0.039, TW-score +509.23**; 29 resolved, 223 active, total predictions 252.

All four are permanently excluded from subsequent forecasts. Spain is the first finalist; France is the first third-place-match participant. No Spain-side scorer or assist is inferred without a current source. Argentina–England (q439898) and Tour stage 11 (q24813) resolve July15. The World Cup title, third-place, Boot, Ball and final-referee questions remain active and require independent causal updates, not transplanting known ground truth. Local state initializes July14 separately; next_day is prohibited to every reviewer and allowed only after the next exact audit.
