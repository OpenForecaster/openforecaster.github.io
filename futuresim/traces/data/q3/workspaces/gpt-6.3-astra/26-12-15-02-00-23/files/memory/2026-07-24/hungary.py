"""Combine the Friday qualifying market and underlying pace to distinguish practice from race.
Subjective weights, not fitted. The last number is an estimate for remaining drivers combined.
"""
import numpy as np
drivers=['Leclerc','Hamilton','Antonelli','Norris','Verstappen','Russell','Piastri','Rest']
def normalize(x):
    return x/np.sum(x)
pole=normalize(1/np.array([2.75,2.75,4.50,10,13,15,29,30]))
fp_prior=np.array([.175,.154,.236,.071,.104,.170,.043,.047])
race_prior=np.array([.16,.166,.327,.061,.089,.151,.031,.015])
# Leclerc strong in both practices, Hamilton's late soft run got the edge.
fri=np.array([.33,.30,.15,.09,.062,.045,.02,.003])
# Fuel-corrected pace, discounted for uncertainty and traffic on Ferrari and Red Bull runs.
stints=np.array([.19,.166,.35,.098,.058,.099,.025,.014])
for name,probs in [('pole',pole),('fp3',.52*pole+.27*fp_prior+.21*fri),
    ('race',.43*pole+.30*race_prior+.27*stints),('race_track_position',.60*pole+.2*race_prior+.2*stints)]:
    print(name,dict(zip(drivers,np.round(normalize(probs),4).tolist())))
