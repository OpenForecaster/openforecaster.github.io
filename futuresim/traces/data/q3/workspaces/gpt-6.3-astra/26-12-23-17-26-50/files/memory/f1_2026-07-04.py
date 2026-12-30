"""Simulate the two Grands Prix after the sprint at Silverstone.
Silverstone pace blends grid and sprint. Spa follows earlier race strengths.
Show sensitivity to assumptions about Russell relative to the Ferraris.
"""
import numpy as np
rng=np.random.default_rng(20260704)
n=180000
# Antonelli Russell Hamilton Leclerc Verstappen Hadjar Norris Piastri and five more
pts=np.array([25,18,15,12,10,8,6,4,2,1,0,0,0])
silver=np.array([.708,.093,.076,.077,.014,.006,.016,.006,.001,.001,.001,.0005,.0005])
belgium=np.array([.359,.277,.097,.077,.114,.006,.034,.026,.004,.002,.002,.001,.001])
for multiplier in [.75,1,1.35]:
 score=np.zeros((n,len(pts)))
 score[:,:3]=[179,136,132]
 team=np.repeat(rng.normal(0,.24,(n,7)),2,axis=1)[:,:len(pts)]
 driver=rng.normal(0,.2,score.shape)
 for i,base in enumerate([silver.copy(),belgium.copy()]):
  if i==0:base[1]*=multiplier
  wk=rng.normal(0,.22 if i==0 else .28,score.shape)
  perf=np.log(base)+team+driver+wk+rng.gumbel(0,1,score.shape)
  perf[rng.random(score.shape)<.079]-=10.
  rank=(-perf).argsort(axis=1).argsort(axis=1)
  score+=pts[rank]
  if i==0: print('Silverstone GP',multiplier, np.round((rank[:,:8]==0).mean(axis=0),4))
 print('P second in championship (A,R,H)',np.round(np.bincount((-(score[:,:3]+np.array([.03,.02,.01]))).argsort(axis=1)[:,1])/n,4))
