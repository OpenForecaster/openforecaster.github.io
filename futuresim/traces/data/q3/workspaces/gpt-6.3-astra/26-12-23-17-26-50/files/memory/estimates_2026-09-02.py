"""Sensitivity checks, not submissions. See September 2 source index for prices."""
import numpy as np
rng=np.random.default_rng(20260902)
# Q177. Goal.com quotes Mbappe 1.65 to score at any time. Adjust for margin
# and minutes missed after the first goal. Team rates from La Liga model.
for p_any,minutes in [(.515,86),(.55,83),(.58,82)]:
    first90=-np.log1p(-p_any)*90/minutes
    print('Mbappe',p_any,round((1-np.exp(-3.33))*first90/3.33,3))
# Q182. TABtouch Sep 2. Residual bookmaker probabilities for drivers outside
# the quoted six are inferred. Vary this from .07 to .15. Compare with
# Aug 25 forecast. Give 2/3 weight to the market.
monza=np.array([.281,.233,.151,.146,.060])
odds=np.array([2.50,3.25,8.,8.,11.,15.])
for rest in [.07,.11,.15]:
    nv=(1/odds)/(np.sum(1/odds)+rest)
    print('Norris, Russell, Hamilton, Leclerc, Antonelli, Piastri',nv.round(3))
    print('blend',((monza+nv[:5]*2)/3).round(3))
# Q201. Approximate medal race, no official entry list until after Brussels.
# Use a distribution of expected times rather than treating SB as typical.
# Season-leading 19.62 Zurich by Bednarek with Dambile 19.82. Lyles
# defending world champ and Tebogo Olympic champ. Uncertainty around
# entries and doubling, particularly for the 100m entrants. "pool" models
# variability among everybody else. No pool labels used in submissions.
n=180000
names=['Noah Lyles','Kenny Bednarek','Letsile Tebogo','Sinesipho Dambile','Jaiden Reid','Garrett Kaalund']
for lyle,ken in [(19.68,19.77),(19.72,19.75),(19.76,19.72)]:
    means=np.array([lyle,ken,19.84,19.91,19.91,19.99]+[20.035]*6)
    sd=np.array([.149,.128,.145,.116,.147,.122]+[.137]*6)
    start=np.array([.917,.94,.88,.907,.74,.62]+[1.]*6)
    times=rng.normal(means,sd,(n,len(sd)))
    times[rng.random(times.shape)>start]=30
    p=np.bincount(times.argmin(1),minlength=len(sd))/n
    print('200m',lyle,ken,dict(zip(names,p.round(3))))
