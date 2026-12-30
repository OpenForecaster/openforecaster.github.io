"""Sensitivity check for second in the F1 championship after Spa, starting June 27.
Focus on Antonelli, Russell, Hamilton, in that order. Other competitors count in
race rankings only. Three levels of relative advantage for Mercedes.
"""
import numpy as np
rng=np.random.default_rng(20260627)
n=120000
for delta in [0,.16,.29]:
 base=np.array([1.37,1.30,1.05-delta,.82-delta,.95-delta,.72-delta,.76-delta,.18,-.3,-.4,-.54,-.58,-.68])
 score=np.zeros((n,len(base)))
 score[:,0:3]=[156,106,115]
 team=np.repeat(rng.normal(0,.15,(n,7)),2,axis=1)[:,:len(base)]
 for i in [0,1,2,3]:
  # Austria GP, Great Britain sprint, Great Britain GP, Belgium GP
  if i!=2: wk=np.repeat(rng.normal(0,.23,(n,7)),2,axis=1)[:,:len(base)]
  mu=base+team+.8*wk
  if i==0:mu+=np.array([-.12,.53,.18,.27,-.28,-.38,-.24,-.2,0,0,0,0,0])
  ut=mu+rng.normal(0,.61,mu.shape)
  ut[rng.random(mu.shape)<(.044 if i==1 else .093)]-=4.
  rank=(-ut).argsort(axis=1).argsort(axis=1)
  pts=np.array([25,18,15,12,10,8,6,4,2,1,0,0,0]) if i!=1 else np.maximum(0,8-np.arange(len(base)))
  score+=pts[rank]
  if i==0 or i==2:print(i,'p1',np.round(np.mean(rank[:,:7]==0,axis=0),3))
 print('P second of top three',np.bincount((-(score[:,:3]+rng.uniform(0,.1,(n,3)))).argsort(axis=1)[:,1])/n)
