"""Sensitivity checks, September 19, 2026. Scenario inputs are estimates."""
import numpy as np
from math import exp,factorial
rng=np.random.default_rng(20260919)
# 218. Real's recent results and Osasuna win already in Sep 16 forecast.
# Alvarez cleared for at least some minutes by Simeone, Silva expected back.
# Sorloth, Barrios doubts, Militao, Rodrygo and Mendy out. Allow for a lower
# possession share for Real at this ground. Test estimated changes in goals.
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for a,b in [(.02,.04),(-.012,.075),(-.035,.10)]:
 p=[.411,.263,.326]+wd(1.592+a,1.38+b)-wd(1.592,1.38)
 print('Real draw Atletico',a,b,p.round(3))
# 219. No official figures found. The drop in exports is not itself a
# measure of lost extraction. Output can be stored. Stress alternative
# scenarios for oil vs broad factory stoppages and fixed investment weakness.
# Normalized relative declines are illustrative, not reported levels.
sim=[]
for oil,factory,construction,transport in [(24,17,17,12),(16,22,18,14),(14,17,23,13)]:
 z=rng.normal([oil,factory,construction,transport],[7.,7.,8.5,8.],(140000,4))
 sim.append(np.bincount(z.argmax(1),minlength=4)/len(z))
print('GDP contraction scenarios',np.round(sim,3))
p=np.average(sim,weights=[.37,.35,.28],axis=0)
print('GDP if these four sectors',p.round(3))
print('blend with prior, reserving mass for other labels and sectors',(.62*p*.814+.38*np.array([.405,.19,.111,.072])).round(3))
# 227. Conditional on the reporting of one specific activist suspending.
# 33 days and named in calls to suspend vs three others 8 days each.
for health,attention in [(3,2),(4,3),(6,3)]:
 p=health*attention
 print('Naouar vs each other',round(p/(p+3),3),round(1/(p+3),3))
# 242. Watanabe and Singh in same half. Sivasangari beat Singh 11-4 11-4
# in London. Vary finalist chances, win rate in final vs either opponent.
for s,w,a,sw,sa in [(.88,.63,.305,.60,.77),(.92,.60,.335,.626,.79),(.95,.55,.37,.65,.82)]:
 # s = Sivasangari finalist; w = Watanabe finalist; a = Singh finalist
 print('Sivasangari Watanabe Anahat',np.round([s*(w*sw+a*sa+(1-w-a)*.86),
     w*(s*(1-sw)+(1-s)*.725),a*(s*(1-sa)+(1-s)*.59)],3))
# 251. Update Sep 15 simulation with China 2-1 DPRK (600), allowing for the
# latter having 19 shots to 10 and hitting woodwork twice. SF order unknown.
def asiad(boost=25,n=120000,china_form=0):
 from itertools import combinations
 team=['Japan','Thailand','Kyrgyzstan','Hong Kong','China','United Arab Emirates','Iran','North Korea','Vietnam','Uzbekistan','Philippines','Kuwait','South Korea','Saudi Arabia','Qatar']
 rating=np.array([1790,1490,1440,1380,1625+china_form,1540,1610,1550-china_form,1565,1710+boost*.7,1350,1495,1825+boost,1675,1565-boost*.7])
 r=rating+rng.normal(0,55,(n,len(rating)))
 x=np.arange(n)
 actual={(4,7):(2,1),(8,11):(1,1),(9,10):(5,1),(12,14):(4,1)}
 def group(teams):
  table=np.zeros((n,len(teams)))
  for i,j in combinations(range(len(teams)),2):
   pair=teams[i],teams[j]
   if pair in actual:
    a,b=actual[pair];a=np.full(n,a);b=np.full(n,b)
   else:
    d=(r[:,teams[i]]-r[:,teams[j]])/550
    a=rng.poisson(1.25*np.exp(d)); b=rng.poisson(1.25*np.exp(-d))
   table[:,i]+=3*(a>b)+(a==b)+.02*(a-b)+.001*a
   table[:,j]+=3*(a<b)+(a==b)+.02*(b-a)+.001*b
  order=np.argsort(-(table+.0001*rng.random(table.shape)),axis=1)
  return [np.array(teams)[order[:,k]] for k in (0,1)]
 def simulate(a,b):return np.where(rng.random(n)<1/(1+10**((r[x,b]-r[x,a])/440)),a,b)
 a,b,c,d=[group(range(i,min(i+4,15))) for i in [0,4,8,12]]
 print("China first/second",china_form,[(u==4).mean().round(3) for u in b])
 china=np.full(n,4)
 viable=(b[0]==4)|(b[1]==4)
 q=simulate(china,np.where(b[0]==4,a[1],a[0]))
 def hist(w,mask):
  return np.bincount(w[mask],minlength=len(team))/mask.sum()
 def top(w):return {team[k]:round(w[k],3) for k in w.argsort()[::-1][:6]}
 qloss=hist(q,(q!=4)&viable)
 cd=simulate(c[0],d[1]);dc=simulate(d[0],c[1])
 for same in [.35,.5,.65]:
  semi=simulate(china,np.where((b[0]==4)==(rng.random(n)<same),dc,cd))
  sloss=hist(semi,(semi!=4)&viable&(q==4))
  print('B1 meets D1 path',same,'SF',top(sloss),'weighted',top(.8*sloss+.15*qloss))
for change in [-35,-12,10]:asiad(china_form=change)

