"""Simulate the Silverstone sprint and GP, followed by Spa.
Subtract the estimated margin of the July 3 Racing Post sprint board.
Silverstone main race blends the odds before practice with Friday pace.
Spa still mostly follows results across the eight rounds so far.
"""
import numpy as np
rng=np.random.default_rng(20260703)
n=180000
# Antonelli Russell Hamilton Leclerc Verstappen Hadjar Norris Piastri and five more
pts=np.array([25,18,15,12,10,8,6,4,2,1,0,0,0])
spts=np.maximum(0,8-np.arange(13))
sprint=1/np.array([3,17,5/3,21,8,251,67,81,501,501,800,800,1000])
before=np.array([.323,.286,.143,.064,.128,.004,.027,.02,.002,.001,.001,.0005,.0005])
late=np.array([.325,.105,.341,.074,.112,.008,.017,.013,.002,.001,.001,.0005,.0005])
belgium=np.array([.335,.292,.097,.077,.124,.006,.033,.026,.004,.002,.002,.001,.001])
for weight in [.55,.8,1]:
 score=np.zeros((n,len(pts)))
 score[:,:3]=[171,131,125]
 team=np.repeat(rng.normal(0,.24,(n,7)),2,axis=1)[:,:len(pts)]
 driver=rng.normal(0,.2,score.shape)
 for i,base in enumerate([sprint,(1-weight)*before+weight*late,belgium]):
  if i!=1: wk=rng.normal(0,.28,score.shape)
  perf=np.log(base)+team+driver+wk+rng.gumbel(0,1,score.shape)
  perf[rng.random(score.shape)<(.031 if i==0 else .079)]-=10.
  rank=(-perf).argsort(axis=1).argsort(axis=1)
  score+=(spts if i==0 else pts)[rank]
  if i==1: print('Silverstone GP',weight, np.round((rank[:,:8]==0).mean(axis=0),3))
 print('P second in championship (A,R,H)',np.round(np.bincount((-(score[:,:3]+np.array([.03,.02,.01]))).argsort(axis=1)[:,1])/n,4))
