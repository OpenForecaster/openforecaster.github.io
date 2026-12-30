"""Rocket Classic 36-hole leaderboard from GolfMagic 72 #3.
Opening prices in 72o #1 where available, rough price estimates otherwise.
Approximate opening win odds as exponential in skill, 1.65-1.95 log units per stroke/round,
and remaining shots as continuous Gaussian. Average over variance and skill uncertainty.
"""
import numpy as np
from scipy.special import ndtr
leaders=[
 ('Cameron Young',10,10),('Patrick Cantlay',10,27),('Patrick Fishburn',10,225),
 ('Matt Wallace',9,135),('Rickie Fowler',9,40),('Michael Brennan',8,55),
 ('Michael Kim',8,70),('Peter Malnati',8,410),('Chris Kirk',8,110),('Xander Schauffele',8,16),
 ('Davis Riley',8,105),('Ryan Gerard',8,35),('Doug Ghim',8,135),('Justin Lower',7,170),
 ('Michael Thorbjornsen',7,40),('Jacob Bridgeman',7,50),('Luke Clanton',7,70),
 ('Emiliano Grillo',7,115),('Keegan Bradley',7,45),('Stephan Jaeger',7,85)]
names,scores,odds=zip(*leaders)
# Unlisted golfers clustered just above the cut, with a handful of strong contenders.
score=np.r_[scores,np.repeat([6,5,4,3],[11,14,16,12])]
prices=np.r_[odds,[25,45,65,75,85,110,110,135,150,230,320],
 [16,20,40,65,80,85,100,120,125,155,205,225,250,375],
 [20,30,35,55,60,65,75,85,100,105,135,150,170,200,260,400],
 [22,30,35,55,65,70,100,105,130,165,240,350]]
results=[]
for sd,elasticity in [(3.38,1.65),(3.68,1.8),(3.96,1.95)]:
 strength=np.log(100/(1+prices))/elasticity
 # Partially incorporate strong first two rounds and course record for Fowler (2023).
 strength[:5]+=[.075,.055,.12,.08,.105]
 mu=score+2*strength
 t=(np.arange(-13,40,.05)[:,None]-mu)/sd
 cdf=ndtr(t)
 win=(np.exp(-.5*t*t)*np.prod(cdf,axis=1)[:,None]/np.maximum(cdf,1e-22)).sum(axis=0)
 results.append(win/win.sum())
for r in results+[np.mean(results,axis=0)]:
 print([(names[i],round(float(r[i]),4)) for i in np.argsort(-r[:20])[:9]],'outside top20',round(float(sum(r[20:])),4))
