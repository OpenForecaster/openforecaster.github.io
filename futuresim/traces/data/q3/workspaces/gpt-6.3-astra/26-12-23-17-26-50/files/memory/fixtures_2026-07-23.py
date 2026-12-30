"""Schedules and standings for questions 111 and 251. All match strengths are estimates.
The Asian Games simulation varies the semifinal bracket pairing since fixtures beyond groups
are provisional. Keep earlier rounds visible separately from the listed September 30 date.
"""
import numpy as np
from itertools import product,combinations
from math import prod
from collections import Counter

def mls():
 def points(win,draw):return [(3,win),(1,draw),(0,1-win-draw)]
 for w in (-.06,0,.06):
  for extra in (0,1):
   # Orlando vs Nashville, DC vs Nashville, Montreal vs Miami, Miami vs Columbus, Nashville vs Miami.
   games=[points(.51,.23),points(.54,.24),points(.51+w,.24),points(.63+w,.20),points(.44-w/2,.24)]
   if extra:games+=[points(.53,.24),points(.57+w,.22)]
   score=0.
   for draw in product(*games):
    p,pr=zip(*draw)
    n=p[:2]+(p[4],)+p[5:6]
    m=p[2:4]+({0:3,3:0,1:1}[p[4]],)+p[6:]
    a=(39+sum(n),12+n.count(3));b=(34+sum(m),10+m.count(3))
    score+=prod(pr)*((a>b)+.6*(a==b))
   print('Nashville ahead',w,extra,round(score,4))

def asiad(n=120000):
 rng=np.random.default_rng(20260723)
 team=['Japan','Thailand','Kyrgyzstan','Hong Kong','China','United Arab Emirates','Iran','North Korea','Vietnam','Uzbekistan','Philippines','Kuwait','South Korea','Saudi Arabia','Qatar']
 rating=np.array([1810,1490,1440,1380,1625,1540,1610,1550,1570,1710,1350,1490,1810,1675,1565])
 r=rating+rng.normal(0,55,(n,len(rating)))
 x=np.arange(n)
 def group(teams):
  table=np.zeros((n,len(teams)))
  for i,j in combinations(range(len(teams)),2):
   d=(r[:,teams[i]]-r[:,teams[j]])/550
   a=rng.poisson(1.25*np.exp(d)); b=rng.poisson(1.25*np.exp(-d))
   table[:,i]+=3*(a>b)+(a==b)+.02*(a-b)+.001*a
   table[:,j]+=3*(a<b)+(a==b)+.02*(b-a)+.001*b
  order=np.argsort(-(table+.0001*rng.random(table.shape)),axis=1)
  return [np.array(teams)[order[:,k]] for k in (0,1)]
 def ko(a,b,stage):
  win=rng.random(n)<1/(1+10**((r[x,b]-r[x,a])/440))
  winner=np.where(win,a,b);loser=np.where(win,b,a)
  print(stage,round((loser==4).mean(),4),[(team[k],round(j/(loser==4).sum(),3)) for k,j in Counter(winner[loser==4]).most_common(6)])
  return winner
 a,b,c,d=[group(range(i,min(i+4,15))) for i in [0,4,8,12]]
 print("China 1st & 2nd",[(u==4).mean() for u in b])
 q=ko(np.where(b[0]==4,b[0],b[1]),np.where(b[0]==4,a[1],a[0]),"QF A crossover")
 # D1-C2 and C1-D2 are possible semifinal matches in the two different configurations.
 def simulate(a,b):return np.where(rng.random(n)<1/(1+10**((r[x,b]-r[x,a])/440)),a,b)
 cd=simulate(c[0],d[1]);dc=simulate(d[0],c[1])
 ko(q,np.where(b[0]==4,dc,cd),"SF B1 vs D1 path")
 ko(q,np.where(b[0]==4,cd,dc),"SF B1 vs C1 path")
if __name__=='__main__':mls();asiad()
