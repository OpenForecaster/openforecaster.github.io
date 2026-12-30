"""Aug 11, first 36 from Aug 10 Infobae. Miami Herald 103 #1, schedules 103l #2. Messi doubtful vs Leon, return uncertain. Suarez banned all six games. Messi and De Paul played (111,111n). Fixtures from 111f, 102k. All team strengths, probabilities,
and margins below are forecasting assumptions. Future results can replace draws."""
import numpy as np
from itertools import product,combinations
from math import prod
from collections import Counter

def mls():
 def points(win,draw):return [(3,win),(1,draw),(0,1-win-draw)]
 for w in (-.10,-.04,0,.04):
  # Nashville at DC, Miami vs Columbus, Nashville vs Miami,
  # Nashville at Red Bulls, Miami at Philadelphia. Include a shared strength shock.
  games=[[(1,1.)],[(1,1.)],points(.395-.7*w,.243),points(.43-w/3,.245),points(.61+w,.22)]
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
 for delta in [-.155,-.095,-.025]:
  edge=rng.normal(0,.095,(n,18))
  pts=np.zeros((n,18)); gd=np.zeros_like(pts)
  pts[:]=[3,3,3,3,0,1,0,3,0,3,0,2,3,0,3,3,0,3]
  gd[:]=[2,2,2,3,-1,0,-1,1,-1,2,-3,0,2,-1,2,2,-2,3]
  # Cincinnati, Columbus, Charlotte, Minnesota, Salt Lake, Vancouver.
  edge[:,1:7]+=[.06,.045,.04,.025,.0,.035]
  # Orlando, Nashville, Dallas, Seattle, LAFC. Simulated opponents for others.
  edge[:,7:12]+=[-.03,.055,-.01,.04,.055]
  # New York City, Philadelphia, Chicago, Austin, San Diego, Portland.
  # Third game includes road matches at Toluca and Tigres for Dallas and Vancouver.
  edge[:,12:]+=[.02,-.025,.045,-.025,.005,-.015]
  for win,draw in [(.316,.253),(.456,.244)]:
   w=np.clip(.425+edge+rng.normal(0,.08,(n,18)),.09,.73)
   if win==.456:
    w[:,[6,9]]=np.maximum(.05,w[:,[6,9]]-.21)
    # Charlotte, Columbus and Cincinnati face eliminated teams. Chicago and
    # Austin face Cruz Azul and America. LAFC play eliminated Queretaro.
    w[:,[1,2,3,11]]+=.075
    w[:,[5,14,15]]-=.095
    w=np.clip(w,.05,.79)
   w[:,0]=np.clip(win+delta+edge[:,0]*.63,.18,.78)
   d=np.full_like(w,.24)
   d[:,0]=draw
   chance=rng.random(w.shape)
   s=(chance<w).astype(int)-(chance>w+d)
   pts+=np.where(s==1,3,np.where(s==0,1+(rng.random(s.shape)<.5).astype(int),0))
   gd+=s*(1+rng.poisson(.7,size=s.shape))
   if win==.316:
    # Standings ranked on points then goal difference.
    ix=list(range(18))
    pts[:,ix]=[3,6,6,6,1,4,0,3,3,6,3,5,3,3,6,6,3,3]
    gd[:,ix]=[1,4,3,5,-1,4,-3,0,2,3,0,1,1,1,4,5,-1,1]
  # Miami meets Leon, now fourth in Liga MX on 6pts. Report qualification with or without a heavy win.
  table=pts+.015*gd+.001*rng.random(pts.shape)
  table[:,0]+=.00032 # 5 GF so far, score advantage if tied on GD
  ok=(table>table[:,0:1]).sum(1)<4
  print('Miami Leagues Cup advance',delta,round(ok.mean(),4),'if 6pts',round(ok[pts[:,0]==6].mean(),4),'if winning by 2+',round(ok[gd[:,0]>=3].mean(),4))

if __name__=='__main__':mls();leagues()
