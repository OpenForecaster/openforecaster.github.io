"""Model leading first innings wicket share using the four innings of the series,
reducing the effect of 38 wickets with priors. Selection not official.
186 #1,2,3,4,186x #1–5. Separate cases from unchanged to two quicks rested.
"""
import numpy as np
rng=np.random.default_rng(20260908)
names=['Robinson','Tongue','Archer','Atkinson','Cook','Baker','Bashir','relief']
def simulate(prior_size,changes,n=140000):
 w=np.array([16,13,8,1])
 expected=(prior_size*np.array([.255,.256,.264,.225])+w)/(prior_size+w.sum())
 p=np.tile(np.r_[expected,[.20,.193,.159,.036]],(n,1))
 # Weighted samples without replacement, separately by type
 count=rng.choice([0,1,2],size=n,p=changes)
 rest=rng.exponential(size=(n,4))/np.array([.042,.413,.321,.224])
 add=rng.exponential(size=(n,3))/np.array([.38,.29,.33])
 p[:,:4]*=rest.argsort(axis=1).argsort(axis=1)>=count[:,None]
 p[:,4:7]*=add.argsort(axis=1).argsort(axis=1)<count[:,None]
 p*=rng.lognormal(0,.29,size=p.shape)
 cp=np.cumsum(p,axis=1)
 cp/=cp[:,[-1]]
 ct=np.zeros_like(p)
 for k in range(10):
  bowler=(rng.random((n,1))>cp).sum(axis=1)
  ct[np.arange(n),bowler]+=1 if k!=9 else rng.random(n)<.81
 winners=ct==ct.max(axis=1,keepdims=True)
 share=(winners/winners.sum(axis=1,keepdims=True)).mean(axis=0)
 return share
for k in (64,96,144):
 for roster in [(.74,.22,.04),(.56,.34,.10),(.32,.44,.24)]:
  print(k,roster,dict(zip(names,simulate(k,roster).round(3))))
