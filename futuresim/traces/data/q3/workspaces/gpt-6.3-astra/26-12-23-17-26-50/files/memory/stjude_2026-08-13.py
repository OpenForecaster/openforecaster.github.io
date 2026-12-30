"""2026 St Jude, partial round one leaderboard from PGA Tour and CBS.
Odds from FanDuel before play (117p), estimates if unavailable.
Reported leaderboard slots are fixed. Randomly allocate unobserved scores
within standings constraints. Use prior win prices to estimate ability."""
import numpy as np
from scipy.special import ndtr
players=['Jordan Spieth','Michael Thorbjornsen','Jake Knapp','Michael Kim','Kurt Kitayama',
 'Tommy Fleetwood','Hideki Matsuyama','Adam Scott','Gary Woodland','Scottie Scheffler','Rory McIlroy']
odds=np.r_[100,45,80,120,65, 20,25,80,140,4.8,13,
 18,22,22,25,27,27,27,30,33,33,33,35,40,45,45,45,45,50,50,50,55,60,60,60,65,65,65,65,70,70,80,80,80,80,100,100,100,110,110,120,120,125,
 130,130,140,145,150,155,160,165,170,175,180,185,190,195,200,230]
assert len(odds)==69
rng=np.random.default_rng(1178)
def prob(mu,sd):
 t=(np.arange(-12,39,.1)[:,None]-mu)/sd
 cdf=ndtr(t)
 win=(np.exp(-.5*t*t)*np.prod(cdf,axis=1)[:,None]/np.maximum(cdf,1e-22)).sum(axis=0)
 return win/win.sum()
results=[]
for sd,elasticity in [(2.25,1.77),(2.55,1.61),(2.8,1.5)]:
 strength=np.log(100/(1+odds))/elasticity
 print('Pre-round 1 estimated',np.round(prob(4*strength,2*sd)[:11],3))
 for _ in range(60):
  score=np.r_[5,5,5,5,5,4,4,4,4,2,-4,np.zeros(58)]
  score[11+np.argsort(rng.normal(strength[11:],sd))]=np.repeat([-6,-5,-4,-3,-2,-1,0,1,2,3,4],[1,1,1,4,6,6,9,11,12,4,3])
  mu=score+3*strength+.055*(score-strength)
  results.append(prob(mu,sd*np.sqrt(3)))
r=np.mean(results,axis=0)
print('Post-round 1',sorted(zip(players,r[:11].round(4)),key=lambda x:-x[1]))
print('Strongest anonymous entry',r[11:].max())
