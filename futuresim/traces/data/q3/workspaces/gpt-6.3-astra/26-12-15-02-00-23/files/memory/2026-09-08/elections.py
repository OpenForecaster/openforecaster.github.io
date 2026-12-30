"""Infratest dimap Sep 2, INSA Sep 4, late Aug Civey, Forsa and previous.
CDU 20-21 in two latest surveys, Linke 19 in both. Uncertain effects of
Saxony-Anhalt on Berlin and local incumbent effects. Retain two older polls
at substantial weight given overlapping Aug 26-Sep 2 fieldwork."""
import numpy as np
rng=np.random.default_rng(20260908)
n=180000
parties=['CDU','Die Linke','AfD','Greens','SPD']
polls=np.array([[21,19,18,18,11],[20,19,18,15,15],[19,20,18,15,13],[18,22,18,16,12],
                 [20,19,17,16,15],[19,21,18,17,12],[20,22,16,17,12],[18,18,19,16,13]])
mu=np.average(polls,axis=0,weights=[.312,.282,.183,.148,.026,.022,.015,.012])
print('Berlin weighted mean',mu)
v=[]
for transfer in [0,.055,.137]:
    shifts=np.array([-4.5,0.,4.25,.2,-.15])*transfer
    results=[]
    for drift in [[0,0,0,0,0],[.45,-.1,-.15,0,.4],[.9,-.35,-.3,0,.5]]:
        x=rng.normal(mu+shifts+drift,[2.39,2.5,2.33,2.36,2.39],(n,5))
        results.append(np.bincount(x.argmax(axis=1),minlength=5)/n)
    v.append(np.average(results,axis=0,weights=[.3,.45,.25]))
print('Berlin',parties,'no transfer',v[0].round(4),'combined',np.average(v,axis=0,weights=[.36,.41,.23]).round(4))
