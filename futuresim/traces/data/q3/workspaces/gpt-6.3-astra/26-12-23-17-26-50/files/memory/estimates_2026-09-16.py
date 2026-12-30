"""Sensitivity checks using results published by September 16, 2026.
Individual ratings, progression probabilities and goal changes are estimates."""
import numpy as np
from math import exp, factorial
rng=np.random.default_rng(20260916)
# 218. Apply only the incremental impact of the 4-0 over Osasuna.
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for d in [.03,.065,.10]:
 p=[.429,.264,.307]+wd(1.61-d*.28,1.315+d)-wd(1.61,1.315)
 print('Real draw Atletico',d,p.round(3))
# 220. Asian Games SF China vs Japan, Korea vs Iran. Apply same team
# strength to the two matches, then simulate game-specific variation.
names=['China','Japan','South Korea','Iran']
def bronze(strength,n=240000):
 form=rng.normal(strength,[4,4,4,6],(n,4))
 x=np.arange(n)
 def game(a,b):
  won=form[x,a]-form[x,b]>rng.normal(0,12.7,n)
  return np.where(won,a,b),np.where(won,b,a)
 _,loser1=game(0,1)
 _,loser2=game(2,3)
 winner,_=game(loser1,loser2)
 result=np.bincount(winner,minlength=4)/n
 print(strength,'P(China, Korea in final)',round((loser1==1).mean(),3),round((loser2==3).mean(),3),'bronze by team',result.round(3))
 return result
print(names)
rates=[[16.5,8.5,16,2.1],[19,8,14,3],[13,9,18,1.5],[17,10,16,5.5]]
print('weighted', np.average([bronze(s) for s in rates],weights=[.55,.18,.17,.1],axis=0).round(4))
# 241. No official draw yet. An is 10-0 vs Sindhu, article suggests possible QF.
# Reaching R16, QF, SF, F. Each is conditional on reaching preceding round.
for an in [.15,.3,.45]:
 reach=np.cumprod([1,.96,.836,an*.065+(1-an)*.55,.35])
 print('An prob in QF',an,'R32 R16 QF SF F',(-np.diff(np.r_[reach,0])).round(3))
# 249. Parliamentary plurality and conditional appointment probabilities.
print('Lekjaa El Mansouri Baraka Chouki Benkirane')
for pam_lead in [.435,.473,.497]:
 p=np.array([.704*pam_lead,.289*pam_lead,*((1-pam_lead)*np.array([.43*.87,.35*.86,.19*.89]))])
 print(p.round(3))
