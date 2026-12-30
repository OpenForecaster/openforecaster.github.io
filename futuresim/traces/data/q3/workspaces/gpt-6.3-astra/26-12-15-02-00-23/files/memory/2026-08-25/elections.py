"""Subjective error scales and drift assumptions for the two state elections."""
import numpy as np
rng=np.random.default_rng(20260825)
n=250000
# Okinawa. Reported LDP margin with an unknown methodology.
# Vary deterioration for Tamaki to allow for continued narrowing and uncertainty.
probs=[]
for remaining_loss in [0,2.5,5.0]:
    lead=rng.normal(4.4-remaining_loss,7.2,n)
    probs.append((lead>0).mean())
print('Okinawa Tamaki conditional vs Koja and mean',probs,np.mean(probs))
# Berlin Forsa August 22, INSA August 14, Civey through August 3 and two July polls.
parties=['CDU','Die Linke','AfD','Greens','SPD']
polls=np.array([[18,22,18,16,12],[20,19,17,16,15],[19,21,18,17,12],[20,22,16,17,12],[18,18,19,16,13]])
mu=np.average(polls,axis=0,weights=[.415,.32,.16,.07,.035])
print('Berlin weighted mean',mu)
for sd in [1.85,2.4,2.85]:
    x=rng.normal(mu,sd,(n,5))
    print(sd,dict(zip(parties,(np.bincount(x.argmax(axis=1))/n).round(4))))

# Allow for the late CDU recovery and a nominal SPD trend beyond the latest poll.
for drift in [[0,0,0,0,0],[.45,-.1,-.15,0,.4],[.9,-.35,-.3,0,.5]]:
    x=rng.normal(mu+drift,[2.65,2.75,2.4,2.55,2.55],(n,5))
    print(drift,dict(zip(parties,(np.bincount(x.argmax(axis=1))/n).round(4))))
