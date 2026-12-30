"""Individual ballot share projections, based on July post-Wegner polling.
Assume ~2.8pp combined polling/turnout and late swing uncertainty per party.
Differences in ratings matter, the simulated ordering is scale invariant.
"""
import numpy as np
rng=np.random.default_rng(804)
names=['Die Linke','CDU','AfD','Greens','SPD']
rbb=np.array([22,20,16,17,12])
insa=np.array([18,18,19,16,13])
n=200000
for weight,delta in [(.5,[0]*5),(.55,[-.2,.65,-.25,0,.4]),(.64,[-.5,1.3,0,-.4,.5])]:
    shares=rbb*weight+insa*(1-weight)+delta
    votes=shares+rng.normal(size=(n,5))*[2.95,2.85,2.35,2.6,2.6]
    print(shares, dict(zip(names,np.round(np.bincount(votes.argmax(axis=1))/n,4).tolist())))
