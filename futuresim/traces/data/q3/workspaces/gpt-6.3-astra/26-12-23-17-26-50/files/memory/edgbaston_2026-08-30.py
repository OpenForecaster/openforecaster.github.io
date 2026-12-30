"""186. Forecast most England wickets in Pakistan's first innings in the third Test.
Wickets in first two matches, from Aug 19 #228, Aug 21 #342, Aug 28 #465,
Aug 30 #239. At most one other wicket came from outside the leading three.
Model four primary bowlers plus occasional relief. Use an illustrative equal-ish
prior, with a large effective sample to shrink a series of only four innings.
Includes selection uncertainty at 2-0 and gives equal weight to leaders in ties.
"""
import numpy as np
rng=np.random.default_rng(20260830)
names=['Robinson','Tongue','Archer','Atkinson','Bashir','replacements','support']
def simulate(prior_size, n=100000):
 w=np.array([16,13,8,1])
 expected=(prior_size*np.array([.255,.256,.264,.225])+w)/(prior_size+w.sum())
 # Up to two replacements, role per absent quick, spin most likely for fourth seamer
 available=rng.random((n,4))<np.array([.948,.882,.765,.626])
 sel=available.copy()
 spin=(~available[:,3])&(rng.random(n)<.66)
 # rows of relative strengths. Integrate match-level random effects
 # before allocating wickets, with an extra column per new selection.
 p=np.c_[expected*sel,spin*.153,.202*(~sel[:,:3]),.195*((~sel[:,3])&~spin),np.full(n,.034)]
 p*=rng.lognormal(0,.29,size=p.shape)
 cp=np.cumsum(p,axis=1)
 cp/=cp[:,[-1]]
 ct=np.zeros_like(p)
 for k in range(10):
  bowler=(rng.random((n,1))>cp).sum(axis=1)
  ct[np.arange(n),bowler]+=1 if k!=9 else rng.random(n)<.81
 winners=ct==ct.max(axis=1,keepdims=True)
 share=(winners/winners.sum(axis=1,keepdims=True)).mean(axis=0)
 return np.r_[share[:5],share[5:-1].sum(),share[-1]]
for k in (64,96,144):print(k,dict(zip(names,simulate(k).round(3))))
