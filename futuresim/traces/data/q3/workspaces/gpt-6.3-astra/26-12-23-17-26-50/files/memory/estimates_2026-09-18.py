"""Sensitivity checks, September 18. Ratings, time penalties, turnover and
squad changes are judgmental, prices and results from saved sources."""
import numpy as np
from math import erf,sqrt,factorial,exp
rng=np.random.default_rng(20260918)
# 216,217. US odds, proportional removal of the bookmaker margin.
def fair(a,b):
 x=a/(100+a)
 return x/(x+100/(100+b))
for quotes in [[(130,110),(140,115),(130,100),(136,114)],[(325,260),(290,235),(310,250)]]:
 p=[fair(a,b) for a,b in quotes]
 print('Van then Tsarukyan',np.round(p,3),round(np.mean(p),3))
# 220. Sep 16 strength scenarios, update each team on the Friday margin.
# Independently vary variance of a single game, allowing for location and
# motivation. The last case shrinks the gap for similarly ranked national sides.
def bronze(rating,sd=12.7):
 c,j,k,i=rating
 dc=-19-(c-j)
 di=-26-(i-k)
 gap=c-i+dc*16/(sd**2+32)-di*36/(sd**2+52)
 var=sd**2+16*(1-16/(sd**2+32))+36*(1-36/(sd**2+52))
 return .5+.5*erf(gap/sqrt(2*var))
rates=[[16.5,8.5,16,2.1],[19,8,14,3],[13,9,18,1.5],[17,10,16,5.5],[12,10,15,6]]
for sd in [12.7,14,16]:
 p=[bronze(s,sd) for s in rates]
 print('China bronze',sd,np.round(p,3),round(np.average(p,weights=[.43,.14,.13,.12,.18]),4))
# 221. Simulate fast and tactical races, including 2026 form before today.
# Model expected time above one hour, heavy downside tail (e.g. NYC fade).
n=200000
for compression in [.6,.85,1.]:
 mean=np.array([240,293,289,334,337,353,399,414,430,449,454,462])
 sd=np.array([53,67,48,54,54,56,52,55,54,59,57,58])
 pbad=np.array([.093,.115,.07,.07,.07,.07,.08,.08,.08,.08,.08,.08])
 t=mean*compression+rng.normal(0,sd,(n,len(sd)))
 t+=(rng.random(t.shape)<pbad)*rng.exponential(175,t.shape)
 wins=np.bincount(t.argmin(1),minlength=len(sd))/n
 print('Ngetich Rengeruk Gebreselama Zeray Jerono Loleo and rest',compression,wins.round(3))
# 222. Fresh INSA and FGW plus previous week Infratest, FGW, INSA.
# No multiplication of evidence for headlines referring to the same poll.
fresh=np.array([[20,21,18,15,12],[20,22,18,15,12]])
prev=np.array([[20,21,18,16,12],[21,23,17,16,10],[20,20,18,16,12]])
mu=.82*(np.array([.44,.56])@fresh)+.18*prev.mean(0)+[.18,0,.14,0,.28]
r=[]
for move in [-.5,0,.5]:
 center=mu+move*np.array([-.57,.63,.1,-.12,-.1])
 z=center+rng.standard_t(9,(n,5))*[1.82,1.94,1.85,1.9,1.98]
 z+=rng.normal(0,1,(n,1))*[.55,-.62,.35,-.32,-.28]
 r.append(np.bincount(z.argmax(1),minlength=5)/n)
 print('CDU Linke AfD Grüne SPD', center.round(2),r[-1].round(3))
print('Berlin',np.mean(r,axis=0).round(4))
# 230. Match winner is Portugal's (Wales total + 1)-th goal if Portugal win.
# Conditional on the score, that goal's clock percentile is an order statistic.
scored=rng.poisson(2.40,n)
allowed=rng.poisson(.71,n)
win=scored>allowed
times=rng.beta(allowed[win]+1,scored[win]-allowed[win])**.905
print('Portugal win draw',win.mean(),(scored==allowed).mean())
for start in [.75,.855,.94]:
 active=np.where(rng.random(times.size)<start,times<.82,times>.68)
 p=active.mean()
 print('CR starts, on for winner, scores, Fernandes, Ramos',start,round(p,3),np.round((np.array([.394,.149,.01])*p+(1-p)*np.array([0,.222,.263]))*win.mean(),3))
# 235. Kane and Palmer form vs stronger Spain continuity, reworked back line.
def wd(x,y):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(x),pmf(y))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for a,b in [(.02,.07),(.035,.05),(.06,.03)]:
 print('Spain England draw',([.414,.317,.269]+(wd(1.43+a,1.196+b)-wd(1.43,1.196))[[0,2,1]]).round(3))
# 242. Confirmed third seed. Trim risk of non-entry and early unfavorable matchup.
for likelihood in [1.08,1.16,1.25]:
 probs=np.array([.539,.266,.123*likelihood,.025,.021,.026])
 print('Sivasangari Watanabe Anahat rest',(probs/probs.sum()).round(3))
# 247. Adapt September 9 model for the September 18 squad announcements.
def group(scale,n=240000):
 rng=np.random.default_rng(20260918)
 # France, Italy, Belgium, Turkey
 # Includes prior .06 per game Courtois downgrade. New absences only.
 # Belgium thin at DM and in attack. France without Saliba and Tchouameni.
 fixtures=[(1,2,1.64+.047*scale,1.19-.091*scale),(3,0,1.06+.066*scale,1.87-.016*scale),
           (3,1,1.34,1.38),(2,0,1.15-.034*scale,1.87+.03*scale)]
 pts,gf,ga,away=[np.zeros((n,4),dtype='int16') for _ in range(4)]
 duels=[]
 for i,j,x,y in fixtures:
  a=rng.poisson(x,n)
  b=rng.poisson(y,n)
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
base=group(0)
for s in [.5,1.,1.5]:
 print("France Italy Belgium Turkey",s,([.487,.227,.146,.14]+group(s)-base).round(4))
