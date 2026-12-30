# 2026-07-14 q918398 circuit follow-up — UPDATED

The exact current `market.csv` row and prior rotation review were checked. The official-announcement criterion does not prohibit adding reported candidate circuits to the forecast, and the accepted format is the name of the circuit. `Baku City Circuit` and `Marina Bay Street Circuit` are proper circuit names and genuine alternatives in the July 14 nextgen-auto/Motorsport contingency report; neither is presented as an official selection. There is no exact-format or substantive criterion conflict.

Accepted payload:
```json
{"question_id":"918398","outcomes":{"Istanbul Park":0.12,"Algarve International Circuit":0.06,"Imola Circuit":0.02,"Baku City Circuit":0.06,"Marina Bay Street Circuit":0.04}}
```

Exact accepted response:
```text
Prediction recorded for question 918398: {'Istanbul Park': 0.12, 'Algarve International Circuit': 0.06, 'Imola Circuit': 0.02, 'Baku City Circuit': 0.06, 'Marina Bay Street Circuit': 0.04}
```

Rationale: preserve Istanbul Park .12, Algarve International Circuit .06 and Imola Circuit .02, while adding Baku City Circuit .06 and Marina Bay Street Circuit .04 for broader coverage of the specifically reported existing-venue alternatives. This is candidate-set coverage, not a claim that Formula One has chosen a host. The named probabilities sum to .30, leaving a legitimate .70 residual for other hosts or no qualifying announcement. No other qid was touched; no research search or `next_day` call was made.
