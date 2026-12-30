"""Trinidad day 3, 60 ahead with four wickets left. Greaves and the tail.
King uncertain. Correlated pitch, last four partnerships and innings totals.
Rates over predominantly spin on a turning track, with sizable sensitivity in chase.
"""
import numpy as np
rng=np.random.default_rng(20260804)
n=300000
def match(wi_tail=57,pk=186,king=.48,rain=24):
    pitch=rng.normal(-.015,.17,n)
    overs=180-rng.gamma(1.45,rain/1.45,n)
    rem=np.floor(np.exp(pitch)*rng.gamma(2.85,wi_tail/2.85,n))
    rem+=np.floor(np.exp(pitch)*rng.gamma(1.2,17/1.2,n))*(rng.random(n)<king)
    req=rem+61
    score=np.floor(np.exp(pitch)*rng.gamma(8,pk/8,n))
    time=rem/(2.75*np.exp(.3*pitch+rng.normal(0,.14,n)))+np.minimum(score,req)/(3.02*np.exp(.35*pitch+rng.normal(0,.14,n)))
    end=time<overs
    print(wi_tail,pk,king,rain,'target quantiles',np.quantile(req,[.1,.5,.9]),'PAK, WI, Draw, Tie',np.round([((score>=req)&end).mean(),((score<req-1)&end).mean(),(~end).mean(),((score==req-1)&end).mean()],4))
for a in [(),(50,205,.3),(60,161,.3),(65,195,.8,45),(55,187,.5,13)]:match(*a)
