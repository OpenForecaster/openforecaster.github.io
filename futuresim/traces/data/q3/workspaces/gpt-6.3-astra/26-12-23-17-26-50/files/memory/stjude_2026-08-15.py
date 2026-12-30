"""Memphis third round, top five known, BBC and AP (117 #1,2), Golf Channel #3.
FanDuel pre-event net odds (Aug 13 sources) guide player strengths.
Forecast scores below the top five where missing. Continuous finish breaks ties."""
import numpy as np
from scipy.special import ndtr
players=['Scottie Scheffler','Sam Burns','Sungjae Im','Tommy Fleetwood','Jake Knapp',
         'Brian Harman','Viktor Hovland','Wyndham Clark','Matt Fitzpatrick','Jordan Spieth',
         'Ludvig Åberg','Harry Hall','Aaron Rai','Justin Rose']
odds=np.r_[4.8,22,70,20,80,100,33,50,27,100,27,125,65,65,13,170,65,
 18,150,22,25,25,30,27,33,33,35,40,45,45,45,45,50,50,55,60,60,60,65,65,70,80,80,80,
 80,80,100,100,100,110,110,120,120,120,125,130,130,140,145,150,155,160,165,175,180,185,190,230]
assert len(odds)==68
rng=np.random.default_rng(1178)
def prob(mu,sd):
 t=(np.arange(-12,39,.1)[:,None]-mu)/sd
 cdf=ndtr(t)
 win=(np.exp(-.5*t*t)*np.prod(cdf,axis=1)[:,None]/np.maximum(cdf,1e-22)).sum(axis=0)
 return win/win.sum()
results=[]
for sd,elasticity in [(2.25,1.77),(2.55,1.61),(2.8,1.5)]:
 strength=np.log(100/(1+odds))/elasticity
 for _ in range(60):
  score=np.r_[13,11,11,8,8,7,6,5,4,4,3,2,1,-6,np.zeros(54)]
  score[14+np.argsort(rng.normal(3*strength[14:],sd*np.sqrt(3)))]=np.repeat(np.arange(-8,8),[1,1,1,1,2,2,2,3,4,4,5,6,7,6,5,4])
  mu=score+strength+.018*(score-3*strength)
  results.append(prob(mu,sd))
 print(sd,np.round(np.mean(results[-60:],axis=0)[:7],4))
print('Model',list(zip(players[:7],np.mean(results,axis=0)[:7].round(4))))
