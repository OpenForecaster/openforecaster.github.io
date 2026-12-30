"""Sensitivity of September 13 Okinawa and September 20 Berlin estimates."""
from statistics import NormalDist
from pathlib import Path
import numpy as np
rng=np.random.default_rng(20260906)
n=180000
# Koja vs Tamaki, points. Kyodo/Ryukyu Shimpo/OTV is one common survey.
# Kyodo says tied, Yomiuri leads, JX and earlier lower-weight reports near tied.
# Model uncertainty of converting qualitative descriptions to vote gap, adding
# survey error shared across the phones + internet, and late movement.
for polling,drift in [(1.7,-.6),(3.25,.05),(4.9,.45)]:
    kyodo=rng.uniform(-1.6,1.6,n)
    yomiuri=rng.normal(polling,1.3,n)
    old=rng.normal(-.19,1.71,n)
    mu=kyodo*.44+yomiuri*.36+old*.2
    gap=mu+rng.normal(drift,4.14,n)
    print('Koja',polling,'mean gap',round(gap.mean(),2),'chance',round((gap>0).mean()*.998,4))
# Use the Sep 1 local Berlin surveys, update only slightly for Saxony-Anhalt.
src=(Path(__file__).parent.parent/'2026-09-01'/'elections.py').read_text()
exec(src[src.index('parties='):src.index('print(')])
v=[]
for transfer in [0,.055,.137]:
    shifts=np.array([-4.5,0.,4.25,.2,-.15])*transfer
    results=[]
    for drift in [[0,0,0,0,0],[.45,-.1,-.15,0,.4],[.9,-.35,-.3,0,.5]]:
        x=rng.normal(mu+shifts+drift,[2.55,2.65,2.40,2.5,2.5],(n,5))
        results.append(np.bincount(x.argmax(axis=1),minlength=5)/n)
    v.append(np.average(results,axis=0,weights=[.3,.45,.25]))
print('Berlin',parties,'no transfer',v[0].round(4),'combined',np.average(v,axis=0,weights=[.36,.41,.23]).round(4))
