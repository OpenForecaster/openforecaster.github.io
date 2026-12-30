"""Small changes in outcome chances due to football news.
247. Poisson model, see 716,1208 and UEFA 247. Hold pre-existing forecast
as baseline. Vary effect of Courtois absence given uncertainty about new
coach's first-choice keeper. For now split any ties remaining after away
goals (cards and post-tournament ranking not modeled).
218. Alvarez started and supplied goal, 554,903,1268.
198. BetRivers & LetsBetMD prices per RG, 198 #5.
"""
import numpy as np
from math import exp,factorial
def p(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
def wd(a,b):
 scores=np.outer(p(a),p(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
def group(delta,n=220000):
 rng=np.random.default_rng(20260909)
 # France, Italy, Belgium, Turkey
 fixtures=[(1,2,1.58,1.19),(3,0,1.06,1.87),(3,1,1.34,1.38),(2,0,1.15,1.81)]
 pts,gf,ga,away=[np.zeros((n,4),dtype='int16') for _ in range(4)]
 duels=[]
 for i,j,x,y in fixtures:
  a=rng.poisson(x,n)
  b=rng.poisson(y,n)
  if i==2:b+=rng.poisson(delta,n)
  if j==2:a+=rng.poisson(delta,n)
  gf[:,i]+=a;gf[:,j]+=b;ga[:,i]+=b;ga[:,j]+=a;away[:,j]+=b
  pi=(a>b)*3+(a==b);pj=(a<b)*3+(a==b)
  pts[:,i]+=pi;pts[:,j]+=pj
  duels.append((i,j,a,b,pi,pj))
 tied=pts==pts.max(axis=1,keepdims=True)
 # Rank head-to-head where tied teams have actually met.
 hp,hd,hf=[np.zeros_like(pts) for _ in range(3)]
 for i,j,a,b,pi,pj in duels:
  valid=tied[:,i]&tied[:,j]
  hp[:,i]+=valid*pi;hp[:,j]+=valid*pj
  hd[:,i]+=valid*(a-b);hd[:,j]+=valid*(b-a)
  hf[:,i]+=valid*a;hf[:,j]+=valid*b
 for metric in (hp,hd,hf,gf-ga,gf,away):
  tied&=metric==np.where(tied,metric,-100).max(axis=1,keepdims=True)
 return (tied/tied.sum(axis=1,keepdims=True)).mean(axis=0)
prior=np.array([.482,.222,.155,.141])
base=group(0.)
print('Group A1 simulation at baseline',base.round(4))
for d in [.03,.06,.10]:
 print('Group A1 incremental',d,(prior+group(d)-base).round(4))
for d in [.02,.04,.06]:
 print('Real draw Atletico',d,([.432,.271,.297]+wd(1.55,1.235+d)-wd(1.55,1.235)).round(4))
def f1(odds):
 ip=1/(1+np.array(odds)/100)
 return ip/sum(ip)*.972
print('F1 top 7 before practice, allowing 2.8% elsewhere')
print((.5*f1([175,350,450,800,800,900,1000])+.5*f1([190,350,500,900,900,1200,1200])).round(3))
