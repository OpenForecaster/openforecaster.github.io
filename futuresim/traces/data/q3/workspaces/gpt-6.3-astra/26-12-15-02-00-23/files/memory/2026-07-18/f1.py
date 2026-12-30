"""Simulate second in the drivers' championship after Spa from a dated points table.
Use actual points for completed rounds on later days, then remove them from schedule.
The input weights are relative log strengths, with shared team form and retirement risk.
"""
import numpy as np
labels=['Kimi Antonelli','George Russell','Lewis Hamilton','Charles Leclerc','Lando Norris','Oscar Piastri','Max Verstappen','Isack Hadjar','Field 1','Field 2','Field 3','Field 4']
prior=[179,154,147,108,97,82,76,52,42,39,20,18]
# July 18 grid after Norris penalty. Russell third, Hamilton fifth.
schedule={
 'Belgium':[1.92,1.31,.98,1.05,-.25,.62,1.45,-1.27,-.55,-.75,-1.03,-1.17]}
pay=np.array([25,18,15,12,10,8,6,4,2,1,0,0])
def simulate(n=130000,offset=0,wet=False):
 rng=np.random.default_rng(627)
 team=np.array([0,0,1,1,2,2,3,3,4,5,6,7])
 form=rng.normal(0,.15,(n,8))[:,team]+rng.normal(0,.09,(n,12))
 form[:,1]+=offset
 form[:,2]-=offset
 points=np.tile(np.array(prior,dtype=float),(n,1))
 # Countback. Russell leads Hamilton 2–1 on wins and 3–2 on second places before Spa.
 # If Hamilton wins and Russell is second, Russell wins countback 4–2 on seconds.
 tb=np.tile(np.array([5.,2+.07*3,1+.07*2,1,0,0,0,0,0,0,0,0]),(n,1))
 for name,w in schedule.items():
  weekend=form+rng.normal(0,.19,(n,8))[:,team]+rng.normal(0,.13,(n,12))
  pace=w+weekend+rng.normal(0,.92 if wet else .70,(n,12))
  sprint='sprint' in name
  dnf=rng.random((n,12)) < (.034 if sprint else (.16 if wet else .099))
  order=(-pace+dnf*30).argsort(axis=1).argsort(axis=1)
  if not sprint:tb+=(order==0)+.07*(order==1)+.005*(order==2)
  scores=np.where(dnf,0,np.maximum(0,8-order) if sprint else pay[order])
  points+=scores
  if not offset:print(name,'win probabilities',np.mean(order==0,axis=0).round(3)[:7],'mean points',scores.mean(axis=0).round(2)[:7])
 second=(-points-tb*.01-rng.random(points.shape)*.00001).argsort(axis=1)[:,1]
 assert np.array_equal(second==2,points[:,2]>points[:,1])
 print('Wet', wet, 'Russell edge adjustment',offset,dict(zip(labels[:7],(np.bincount(second,minlength=7)/n).round(4))))
if __name__=='__main__':
 for wet in (False,True):
  for shift in (-.11,0,.11):simulate(offset=shift,wet=wet)
