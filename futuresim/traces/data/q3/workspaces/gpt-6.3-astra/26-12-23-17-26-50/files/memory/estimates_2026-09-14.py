"""Model sensitivity on September 14. Most inputs are judgmental.
For basketball, group records and the eight qualifiers are from 802.
Berlin survey figures from 222 #1, #3, #4. No duplicate wire reports.
"""
import numpy as np
from math import exp, factorial
rng=np.random.default_rng(20260914)
n=180000
def berlin():
 names=['CDU','Die Linke','AfD','Grüne','SPD']
 # INSA 14th, FGW 11th and Infratest 10th. Smaller weight for older surveys.
 polls=np.array([[20,20,18,16,12],[21,23,17,16,10],[20,21,18,16,12],
                 [20,19,18,15,15],[21,19,18,18,11]])
 recent=np.array([.34,.33,.33])@polls[:3]
 older=polls[3:].mean(0)
 runs=[]
 for recent_w in [.75,.88,1.0]:
  for move in [-.5,0,.5]:
   mu=recent_w*recent+(1-recent_w)*older+[.18,0,.14,0,.28]
   mu+=move*np.array([-.57,.63,.1,-.12,-.1])
   z=mu+rng.standard_t(9,(n,5))*[1.82,1.94,1.85,1.9,1.98]
   z+=rng.normal(0,1,(n,1))*[.55,-.62,.35,-.32,-.28]
   wins=np.bincount(z.argmax(1),minlength=5)/n
   runs.append(wins)
   if recent_w==.88: print('Berlin sensitivity',move,mu.round(2),wins.round(3))
 print('Berlin',dict(zip(names,np.mean(runs,axis=0).round(4))))
def basketball(china=18,korea=12,japan=8,iran=3,switch=.5):
 # Apply no same group QF rematches. Third/fourth Iran/Japan ranked
 # against fifth/sixth Chinese Taipei/Bahrain. Vary semifinal order.
 names=['China','Saudi Arabia','Japan','Chinese Taipei','South Korea','Jordan','Iran','Bahrain']
 skill=rng.normal([china,-5,japan,1,korea,0,iran,-3],[4,4,4,5,4,5,6,6],(n,8))
 e=np.arange(n)[:,None]
 def play(g):
  a,b=g[:,::2],g[:,1::2]
  result=skill[e,a]-skill[e,b]>rng.normal(0,12.7,a.shape)
  return np.where(result,a,b),np.where(result,b,a)
 sf,_=play(np.broadcast_to(np.arange(8),(n,8)))
 alt=rng.random(n)<switch
 sf[alt,1],sf[alt,3]=sf[alt,3],sf[alt,1]
 f,b=play(sf)
 bronze,_=play(b)
 def prob(g):return np.bincount(g.ravel(),minlength=8)/n
 print('SF',prob(sf).round(2),'F',prob(f).round(2))
 print('bronze',switch,dict(zip(names,prob(bronze).round(3))))
 return prob(bronze)
def football():
 # Check only. The fan allocation was incorporated on August 4. Do not apply twice.
 def wd(a,b):
  def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
  scores=np.outer(pmf(a),pmf(b))
  return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
 for adj in [.01,.03,.05]:
  p=[.372,.263,.365]+wd(1.371-adj*.65,1.357+adj)-wd(1.371,1.357)
  print('Ireland, draw, Israel',adj,p.round(3))
berlin()
p1=basketball(switch=.12)
p2=basketball(switch=.88)
p3=basketball(23,14,9,4)
p4=basketball(15,11,8,1)
print('average',np.mean([p1,p2,p3,p4],axis=0).round(3))
football()

# Korea starts Group D without Lee Young-jun. Compare their probability
# of finishing first and advancing, varying effect vs Qatar only. His club
# is expected to release him in time for the Saudi match.
def group_d():
 n=130000
 r=rng.normal([1810,1675,1565],55,(n,3))
 for lee_effect in [0,-25,-50]:
  table=np.zeros((n,3))
  for i,j in [(0,2),(0,1),(1,2)]:
   d=(r[:,i]-r[:,j]+lee_effect*((i,j)==(0,2)))/550
   a=rng.poisson(1.25*np.exp(d)); b=rng.poisson(1.25*np.exp(-d))
   table[:,i]+=3*(a>b)+(a==b)+.02*(a-b)+.001*a
   table[:,j]+=3*(a<b)+(a==b)+.02*(b-a)+.001*b
  order=np.argsort(-(table+.0001*rng.random(table.shape)),axis=1)
  print('Korea first/second/eliminated',lee_effect,(order==0).mean(axis=0).round(3))
group_d()
