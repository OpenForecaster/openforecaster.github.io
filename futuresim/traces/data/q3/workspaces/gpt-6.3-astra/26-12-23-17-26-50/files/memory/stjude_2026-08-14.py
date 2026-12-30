"""Memphis round two. BBC and AFP (117 #1,3) for standings. Use Aug 13 method.
Known players ordered by 36-hole score. Pre-event net odds taken or estimated from
FanDuel Aug 12. Assign draws from remaining score distribution for unobserved slots."""
import numpy as np
from scipy.special import ndtr
players=['Scottie Scheffler','Viktor Hovland','Sungjae Im','Ludvig Åberg','Tommy Fleetwood',
         'Jordan Spieth','Brian Harman','Nico Echavarria','Matt Fitzpatrick','Justin Thomas',
         'Aaron Rai','Harry Hall','Shane Lowry','Justin Rose','Rory McIlroy','Jordan Smith','Alex Fitzpatrick']
odds=np.r_[4.8,33,70,27,20,100,100,150,27,27,65,125,65,65,13,170,65,
 18,22,22,25,25,30,33,33,35,40,45,45,45,45,50,50,50,55,60,60,60,65,70,80,80,
 80,80,80,80,100,100,100,110,110,120,120,120,125,130,130,140,145,150,155,160,165,175,180,185,190,230]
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
 for _ in range(90):
  score=np.r_[11,8,8,7,6,6,6,6,3,3,2,0,-1,-3,-4,-4,-5,np.zeros(51)]
  score[17+np.argsort(rng.normal(2*strength[17:],sd*np.sqrt(2)))]=np.repeat([-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5],[1,1,1,2,3,3,4,4,5,6,7,7,7])
  mu=score+2*strength+.035*(score-2*strength)
  results.append(prob(mu,sd*np.sqrt(2)))
 print(sd,np.round(np.mean(results[-90:],axis=0)[:8],4))
r=np.mean(results,axis=0)
print('Post-round 2',sorted(zip(players,r[:17].round(4)),key=lambda x:-x[1]))
print('Strongest anonymous entry',r[17:].max())
