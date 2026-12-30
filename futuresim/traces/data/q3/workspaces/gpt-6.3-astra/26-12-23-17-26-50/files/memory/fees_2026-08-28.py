"""172. Both transfers are resolved, but their final fees are still uncertain.
Morgan Rogers at £117m per Al Jazeera Sport July 22 #555. Liverpool package
reported to be £100m plus £20m add-ons. Enzo target c.£130m per Mirror vs TyC €140m or about £120m.
Sensitivity to whether add-ons enter the respective headline values.
Prices in GBP millions. Model ties as a split between the joint leaders.
"""
import numpy as np
rng=np.random.default_rng(20260828)
names=['Morgan Rogers','Bradley Barcola','Enzo Fernández']
n=250000
def sample(full_b,full_e):
 # Reporting conventions correlated, add-ons on Barcola unusually large.
 shared=rng.random(n)
 b=np.where(shared<full_b,120.,100.)
 gross=rng.choice([110,115,118,120,122,125,130,135,140],size=n,p=[.025,.045,.07,.29,.10,.20,.205,.045,.02])
 extra=np.where(rng.random(n)<.38,0.,rng.choice([5,10,15,20],size=n,p=[.22,.42,.27,.09]))
 enzo=np.where(.5>rng.random(n),shared,rng.random(n))
 e=gross-(enzo>=full_e)*extra
 fees=np.stack((np.full(n,117.),b,e))
 wins=fees==fees.max(axis=0)
 return (wins/wins.sum(axis=0)).mean(axis=1)
if __name__=='__main__':
 scenarios=[(.38,.47),(.67,.69),(.86,.87)]
 out=np.array([sample(p,t) for p,t in scenarios])
 print(names,out.round(3),np.average(out,weights=[.2,.6,.2],axis=0).round(3))
