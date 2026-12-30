"""Leading 10 after 54 holes, CBS Sports (72 #2), Kalshi quotes at the time.
Use July 31 model parameters with one round left and partially weight prices.
Group the remainder using approximate scores and odds. Variance includes weather.
"""
import numpy as np
from scipy.special import ndtr
players=['Davis Riley','Michael Brennan','Cameron Young','Chris Kirk','Rasmus Højgaard','Rickie Fowler','Xander Schauffele','Kristoffer Ventura','Michael Thorbjornsen','Michael Kim']
prices=np.array([.21,.22,.16,.054,.047,.077,.06,.022,.043,.025])
score=np.repeat([15,14,12,11,10,9,8,7,5,3],[1,1,4,4,7,9,10,11,14,12])
odds=np.r_[105,55,10,110,75,40,16,175,40,70, [27,38,45,65,84,150,180],
 [22,34,41,66,79,86,120,125,195], np.tile([25,40,50,80,95,115,135,150,180,350],5)[:47]]
results=[]
for sd,elasticity in [(2.27,1.66),(2.55,1.8),(2.8,1.94)]:
 strength=np.log(100/(1+odds))/elasticity
 strength[:10]+=[-.11,.14,.08,.08,.08,.09,.04,.05,.04,.09]
 mu=score+strength
 t=(np.arange(-6,35,.05)[:,None]-mu)/sd
 cdf=ndtr(t)
 win=(np.exp(-.5*t*t)*np.prod(cdf,axis=1)[:,None]/np.maximum(cdf,1e-22)).sum(axis=0)
 results.append(win/win.sum())
r=np.mean(results,axis=0)[:10]
blend=.4*r+.6*prices*.96
print([(x,round(a,4),round(b,4)) for x,a,b in zip(players,r,blend)])
