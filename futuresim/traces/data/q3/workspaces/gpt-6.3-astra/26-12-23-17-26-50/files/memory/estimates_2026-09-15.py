"""Sensitivity checks, September 15. Inputs are judgmental unless noted."""
import numpy as np
from math import exp, factorial
from pathlib import Path
rng=np.random.default_rng(20260915)
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
# 211. 211 #4 Sportiumbet. Shootouts close to 50/50.
q=1/np.array([2.35,3.85,2.9])
q=q/q.sum()
for p in (.46,.5,.54):
 # Three Cruz Azul wins in a row vs three Miami draws, new coach.
 goals=wd(1.61,1.56)
 own=.533+(goals-wd(1.619,1.509))@np.array([1,.5,0])
 print('Miami',q,q[0]+p*q[1],.75*(q[0]+p*q[1])+.25*own)
# 218. Two goals conceded to bottom side Elche, Bellingham rested at start.
for a in [.02,.05,.08]:
 print('Real draw Atletico', (np.array([.439,.266,.295])+wd(1.61,1.265+a)-wd(1.605,1.265)).round(3))
# 246. See model from Sept 13. Equipment loss may matter, likely replacements in time.
ns={'__name__':'javelin'}
exec(Path(__file__).with_name('javelin_2026-08-29.py').read_text(),ns)
ns['rng']=rng
def ability(shift):
 names,p=ns['meet'](False,shift,100000)
 q=p.copy()
 q[0]=0
 return .96*p+.04*q/q.sum()
for effect in [.25,.5,.75]:
 print('Pathirage Rohit Nadeem Yashvir + field',effect,(.55*ability(.55)+.35*ability(.55-effect)+.1*ability(.55-2*effect)).round(3))
# 251. Actual scores from Korea Times 612 and 251 #1, calendar 251 #2.
# Revisit after China plays North Korea on Sept 16. Use strength scenarios
# centered on Korea's four senior World Cup players, under-21 Japan, and
# new Group C and D results. Team ratings are subjective.
def asiad(boost=25,n=120000):
 from itertools import combinations
 team=['Japan','Thailand','Kyrgyzstan','Hong Kong','China','United Arab Emirates','Iran','North Korea','Vietnam','Uzbekistan','Philippines','Kuwait','South Korea','Saudi Arabia','Qatar']
 rating=np.array([1790,1490,1440,1380,1625,1540,1610,1550,1565,1710+boost*.7,1350,1495,1825+boost,1675,1565-boost*.7])
 r=rating+rng.normal(0,55,(n,len(rating)))
 x=np.arange(n)
 actual={(8,11):(1,1),(9,10):(5,1),(12,14):(4,1)}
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
 print("Korea first/second, Uzbekistan first/second",[(u==12).mean().round(3) for u in d],[(u==9).mean().round(3) for u in c])
 china=np.full(n,4)
 viable=(b[0]==4)|(b[1]==4)
 q=simulate(china,np.where(b[0]==4,a[1],a[0]))
 def hist(w,mask):
  return np.bincount(w[mask],minlength=len(team))/mask.sum()
 def top(w):return {team[k]:round(w[k],3) for k in w.argsort()[::-1][:6]}
 qloss=hist(q,(q!=4)&viable)
 cd=simulate(c[0],d[1]);dc=simulate(d[0],c[1])
 for same in [.25,.5,.75]:
  semi=simulate(china,np.where((b[0]==4)==(rng.random(n)<same),dc,cd))
  sloss=hist(semi,(semi!=4)&viable&(q==4))
  print('B1 meets D1 path',same,'SF',top(sloss),'weighted',top(.8*sloss+.15*qloss))
for boost in [0,25,55]:asiad(boost)
