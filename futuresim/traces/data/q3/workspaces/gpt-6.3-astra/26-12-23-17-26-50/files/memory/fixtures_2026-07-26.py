"""July 26 estimates. Fixtures from 111f, 102k. All team strengths, probabilities,
and margins below are forecasting assumptions. Future results can replace draws."""
import numpy as np
from itertools import product,combinations
from math import prod
from collections import Counter

def mls():
 def points(win,draw):return [(3,win),(1,draw),(0,1-win-draw)]
 for w in (-.06,0,.06):
  # Nashville at DC, Miami vs Columbus, Nashville vs Miami,
  # Nashville at Red Bulls, Miami at Philadelphia. Include a shared strength shock.
  games=[points(.535-w/3,.245),points(.665+w,.195),points(.401-.7*w,.243),points(.43-w/3,.245),points(.59+w,.22)]
  leads=ties=wins_tied=rev=0.
  for draw in product(*games):
   p,pr=zip(*draw)
   n=(p[0],p[2],p[3])
   m=(p[1],{0:3,3:0,1:1}[p[2]],p[4])
   a=(39+sum(n),12+n.count(3));b=(37+sum(m),11+m.count(3))
   # League uses wins followed by goal difference (+21 vs +13).
   leads+=prod(pr)*((a>b)+.97*(a==b))
   ties+=prod(pr)*(a[0]==b[0])
   wins_tied+=prod(pr)*(a==b)
   # NE 29, only a perfect 4 wins can beat 39 and 37 with a head-to-head to play.
   # 41 points and 13 wins must edge both. Chicago max 35.
   c=(41,13)
   rev+=prod(pr)*(.47*.54*.44*.39)*(c>max(a,b))
  print('Nashville leads Miami',w,round(leads,4),'tie',round(ties,4),'tied after wins',round(wins_tied,4),'NE est',round(rev,5))

def leagues(n=120000):
 # Miami's three home opponents with shootout in a tie. Model 17 MLS rivals
 # with a range of team and opponent strengths. Randomized goal differential.
 rng=np.random.default_rng(20260726)
 for delta in [-.06,0,.06]:
  edge=rng.normal(0,.095,(n,18))
  pts=np.zeros((n,18)); gd=np.zeros_like(pts)
  for win,draw in [(.62,.205),(.44,.24),(.545,.235)]:
   w=np.clip(.425+edge+rng.normal(0,.08,(n,18)),.09,.73)
   w[:,0]=np.clip(win+delta+edge[:,0]*.63,.18,.78)
   d=np.full_like(w,.24)
   d[:,0]=draw
   chance=rng.random(w.shape)
   s=(chance<w).astype(int)-(chance>w+d)
   pts+=np.where(s==1,3,np.where(s==0,1+(rng.random(s.shape)<.5).astype(int),0))
   gd+=s*(1+rng.poisson(.7,size=s.shape))
  table=pts+.015*gd+.001*rng.random(pts.shape)
  print('Miami Leagues Cup advance',delta,round(((table>table[:,0:1]).sum(1)<4).mean(),4))

def wafcon(n=100000):
 team=['Morocco','Algeria','Senegal','Kenya','South Africa','Ivory Coast','Tanzania','Burkina Faso','Nigeria','Zambia','Egypt','Malawi','Ghana','Cameroon','Mali','Cape Verde']
 # Prior relative strengths, including Morocco hosting. Two scales to vary uncertainty.
 strength=np.array([1795,1560,1550,1370,1725,1510,1470,1430,1870,1700,1480,1485,1685,1580,1525,1360])
 for scale in [.9,1.1]:
  rng=np.random.default_rng(26072026)
  r=(strength+rng.normal(0,43,(n,16)))*scale
  x=np.arange(n)
  def group(start):
   teams=np.arange(start,start+4)
   table=np.zeros((n,4))
   for i,j in combinations(range(4),2):
    d=(r[:,start+i]-r[:,start+j])/450
    a=rng.poisson(1.23*np.exp(d)); b=rng.poisson(1.23*np.exp(-d))
    if (start,i,j)==(0,0,3):a[:]=4;b[:]=0
    if (start,i,j)==(0,1,2):a[:]=2;b[:]=0
    table[:,i]+=3*(a>b)+(a==b)+.02*(a-b)+.001*a
    table[:,j]+=3*(a<b)+(a==b)+.02*(b-a)+.001*b
   # GD approximates the head to head rule for group ties.
   order=np.argsort(-(table+.0001*rng.random(table.shape)),axis=1)
   return [teams[order[:,k]] for k in (0,1)]
  def ko(a,b):return np.where(rng.random(n)<1/(1+10**((r[x,b]-r[x,a])/375)),a,b)
  a,b,c,d=[group(i) for i in [0,4,8,12]]
  left=ko(ko(a[0],b[1]),ko(d[0],c[1]))
  right=ko(ko(b[0],a[1]),ko(c[0],d[1]))
  print('WAFCON scale',scale,'Group A won by Morocco',(a[0]==0).mean())
  print([(team[k],round(j/n,4)) for k,j in Counter(ko(left,right)).most_common(8)])
  print([(', '.join(sorted([team[k//16],team[k%16]])),round(j/n,4)) for k,j in Counter(np.minimum(left,right)*16+np.maximum(left,right)).most_common(9)])
if __name__=='__main__':mls();leagues();wafcon()
