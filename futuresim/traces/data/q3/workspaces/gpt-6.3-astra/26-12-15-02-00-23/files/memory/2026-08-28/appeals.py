"""Sensitivity to time since oral argument and to the public reports of skepticism.
One consolidated Sixth Circuit proceeding, one in the Fourth. Already known
to be pending August 28. Assumptions only. Age is measured from May 7 and
July 30 respectively. No Nevada opinion eligible following the August ruling.
"""
import numpy as np
rng=np.random.default_rng(20260828)
n=250000
for median,sigma in [(67,.78),(95,.66),(125,.76)]:
    sample=rng.lognormal(np.log(median),sigma,(n,2))-[29,113]
    sample=sample[(sample>3).all(axis=1)]
    for state_odds in [[.69,.55],[.76,.46]]:
        dates=np.where(rng.random(sample.shape)<state_odds,sample,np.inf)
        first=dates.min(axis=1)
        print(median,state_odds,'Sixth vs Fourth, relative likelihood by horizon',np.round([np.mean(dates[first<=days,0]<dates[first<=days,1]) for days in [28,42,90]],3))
