"""Sensitivity of the Pike estimate to selection of the question.
All weights are judgment calls, not observed legal frequencies."""
import csv
import numpy as np
resolved=[r for r in csv.DictReader(open('market.csv')) if r['is_resolved']=='True']
print('Prior questions using "if any"',[(r["qid"],r["ground_truth"]) for r in resolved if "if any" in r['title'].lower()])
# USA Today reported that her final appeal had been denied. No pending
# application found. The only event which counts is a NEW Sep 30 stay.
# Forecast from the reporting alone vs conditioning on the market's strong
# tendency to select affirmative events, with a middle scenario.
# Order: no court, TN Supreme, US Supreme, MD Tenn, Sixth, unlisted.
scenarios=np.array([
 [.975,.007,.005,.007,.004,.002],
 [.490,.168,.135,.107,.079,.021],
 [.035,.318,.288,.175,.149,.035]])
assert np.allclose(scenarios.sum(axis=1),1)
for w in [[.12,.21,.67],[.25,.25,.50],[.46,.24,.30]]:
 print(w, np.round(w@scenarios,4))
