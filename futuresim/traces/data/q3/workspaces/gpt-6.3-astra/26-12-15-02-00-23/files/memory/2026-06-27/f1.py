"""Simulate second in the drivers' championship after Spa from a dated points table.
Use actual points for completed rounds on later days, then remove them from schedule.
The input weights are relative log strengths, with shared team form and retirement risk.
"""
import numpy as np
labels=['Kimi Antonelli','George Russell','Lewis Hamilton','Charles Leclerc','Lando Norris','Oscar Piastri','Max Verstappen','Isack Hadjar','Field 1','Field 2','Field 3','Field 4']
prior=[156,106,115,75,73,68,55,18,41,20,20,20]
schedule={
 'Austria':[1.00,1.76,1.03,1.14,.42,.29,.45,-.58,-.91,-1.05,-1.23,-1.37],
 'British sprint':[1.47,1.36,1.03,.68,.78,.53,.42,-.58,-.91,-1.05,-1.23,-1.37],
 'Britain':[1.47,1.36,1.03,.68,.78,.53,.42,-.58,-.91,-1.05,-1.23,-1.37],
 'Belgium':[1.50,1.33,.89,.76,.56,.45,.58,-.58,-.91,-1.05,-1.23,-1.37]}
pay=np.array([25,18,15,12,10,8,6,4,2,1,0,0])
def simulate(n=130000,offset=0):
 rng=np.random.default_rng(627)
 team=np.array([0,0,1,1,2,2,3,3,4,5,6,7])
 form=rng.normal(0,.15,(n,8))[:,team]+rng.normal(0,.09,(n,12))
 form[:,1]+=offset
 form[:,2]-=offset
 points=np.tile(np.array(prior,dtype=float),(n,1))
 # Approximate best-result countback. Antonelli has five wins, Russell and Hamilton one apiece.
 tb=np.tile(np.array([5.,1,1,0,0,0,0,0,0,0,0,0]),(n,1))
 for name,w in schedule.items():
  if name!='Britain':weekend=form+rng.normal(0,.19,(n,8))[:,team]+rng.normal(0,.13,(n,12))
  pace=w+weekend+rng.normal(0,.715 if name=='Austria' else .83,(n,12))
  sprint='sprint' in name
  dnf=rng.random((n,12)) < (.034 if sprint else .099)
  order=(-pace+dnf*30).argsort(axis=1).argsort(axis=1)
  if not sprint:tb+=(order==0)+.07*(order==1)+.005*(order==2)
  scores=np.where(dnf,0,np.maximum(0,8-order) if sprint else pay[order])
  points+=scores
  if not offset:print(name,'win probabilities',np.mean(order==0,axis=0).round(3)[:7],'mean points',scores.mean(axis=0).round(2)[:7])
 second=(-points-tb*.01-rng.random(points.shape)*.00001).argsort(axis=1)[:,1]
 print('Russell edge adjustment',offset,dict(zip(labels[:7],(np.bincount(second,minlength=7)/n).round(4))))
if __name__=='__main__':
 for shift in (-.11,0,.11):simulate(offset=shift)
