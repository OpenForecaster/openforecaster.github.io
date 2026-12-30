"""Sensitivity checks, September 25. Data in date notes. Scenario weights and
other numerical assumptions are judgmental and intended to model uncertainty."""
import numpy as np
from math import exp,factorial
rng=np.random.default_rng(20260925)
def show(label,arr): print(label,np.round(arr,4))
# 236. Baku has ample overtaking and many safety cars. Russell 1-1-2
# over three practices, .837 clear of Leclerc in qualifying. Normalise
# that advantage to an uncertain two or three tenths in race trim.
# Account for possible superior race pace of McLaren and 8-win Antonelli.
n=180000
def baku(gap,sd,cost0,attrition,comeback):
 # Russell Leclerc Piastri Hadjar Norris Hamilton Verstappen Antonelli
 grid=np.array([0,1,2,3,4,5,7,15])
 team=rng.normal(0,.122,(n,4))[:,[0,1,2,3,2,1,3,0]]
 pace=np.array([0,gap,gap+.05,gap+.31,gap+.02,gap+.082,gap-.005,.023])+team+rng.normal(0,sd,(n,8))
 # Vary cost of traffic and compensating strategy upside for P16.
 cost=cost0*rng.uniform(.52,1.30,(n,1))
 loss=cost*(np.minimum(5,grid)+np.maximum(0,grid-5)*.202)+.047*(grid>0)
 base=pace+loss
 recovery=rng.random(n)
 base[:,7]-=np.select([recovery<.092,recovery<.408],[.46,.222],.033)*comeback
 # Sometimes the running order gets disrupted by pit windows or restarts.
 change=(rng.random((n,1))<.32)*rng.normal(0,.16,(n,8))
 base+=change
 base[rng.random(base.shape)<attrition]+=13
 return .979*np.bincount(base.argmin(1),minlength=8)/n
a=[baku(*v) for v in [(.14,.269,.079,.140,1.25),(.235,.228,.088,.115,1.),(.35,.207,.097,.098,.84)]]
show('Russell Leclerc Piastri Hadjar Norris Hamilton Verstappen Antonelli',a)
show('blend',np.average(a,weights=[.27,.50,.23],axis=0))
# 238. 7 winter federations (6 based in Bavaria), 35 summer ones,
# 10 DOSB board members and 8 personal members. Federations 3-vote blocks.
# Association ratings by delegates favor Munich 83.57 vs 72.98.
def dosb(w,s,b,p):
 common=rng.normal(0,.083,n)
 def count(size,mean):return rng.binomial(size,np.clip(mean+common,.03,.97))
 total=3*(count(7,w)+count(35,s))+count(10,b)+count(8,p)
 return ((total>72).mean()+.5*(total==72).mean(),total.mean())
show('Munich P and mean votes', [dosb(*x) for x in [(.78,.525,.34,.47),(.87,.575,.412,.53),(.94,.64,.50,.59)]])
# 239. Yuki won every match in A, Kang now confirmed in quarters
# against Paritosh. Group cross-over likely puts Kang on opposite half.
for p in [.845,.917,.965]:
 print('Kurihara Kang',np.round([.996*.977*(.80*p+.20*.954),.8*(.973*(1-p)+.027*.65)],3))
# 241. R32 is Chiu Pin-chian. Less of a mismatch than R64 byes
# might suggest. Second source confirms Sep 29 final so most likely
# R16/QF on Sep 27. Allow disruption and date-coincidence risk.
for r32,r16,qf,sf in [(.78,.785,.26,.23),(.86,.85,.33,.32),(.936,.93,.404,.37)]:
 p=-np.diff(np.r_[np.cumprod([1.,r32,r16,qf,sf]),0])
 x=p*np.array([.15,.85,1,.20,.10])
 show("Sindhu R32 R16 QF SF F, schedule",x/x.sum())
# 242. Watanabe versus Singh confirmed. Last match went five games.
# Heavier weighting for home crowd and rankings than for that match.
# Sivasangari PSAs: rank 5, beat Anahat easily, almost beat Orfi's
# predecessor El Hammamy. No report yet on the other quarterfinals.
def w_squash(fav,top,vj,vs):
 vsbottom=fav*vj+(1-fav)*vs
 return np.array([top*vsbottom,fav*(top*(1-vj)+(1-top)*.81),
                  (1-fav)*(top*(1-vs)+(1-top)*.69),(1-top)*(1-(fav*.81+(1-fav)*.69))])
w=[w_squash(*x) for x in [(.61,.81,.55,.72),(.71,.875,.62,.81),(.78,.93,.7,.87)]]
show('Sivasangari Watanabe Anahat rest',w);show('mean',np.mean(w,axis=0))
# 243. Abhay allowed a total of 13 points vs Tsukue, through to SF vs Irfan.
# Use evidence of form to push up Singh vs baseline. Upper half unreported.
def m_squash(power,bump,n=120000):
 # Ng Singh Zaman Irfan Lau Leung 4 lower seeds
 rank=np.array([18.,26.,29.,44.,48.,58.,72.,85.,122.,143.])
 merit=power*(-np.log(rank))+np.array([.07,bump,.055,.145,0,0,.1,0,0,0])
 m=merit+rng.normal(0,.2,(n,len(rank)))
 x=np.arange(n)
 def duel(a,b):
  ta=m[x,a];tb=m[x,b]
  return np.where(rng.random(n)<1/(1+np.exp(tb-ta)),a,b)
 opp=np.where(rng.random(n)<.5,4,5)
 q1=duel(duel(0,8),duel(opp,6))
 q2=duel(duel(2,9),duel(9-opp,7))
 return np.bincount(duel(duel(q1,q2),duel(1,3)),minlength=len(rank))/n
y=[m_squash(p,d) for p,d in [(1.05,.14),(1.42,.235),(1.72,.34)]]
show('Ng Singh Zaman Irfan Lau Leung',np.array(y)[:,:6])
show('mean',np.mean(y,axis=0))
# 247. France 1–0 in Turkey, Belgium 2–0 at Italy. They meet next.
# Belgium leads on a draw (goal difference). France without Mbappe,
# Belgium coming off an impressive away win, no Courtois.
def group(fr,be):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(fr),pmf(be))
 # Small shift to drawn scores in closely matched games.
 delta=.06*scores[1,1]
 return [np.tril(scores,-1).sum()-delta,np.triu(scores,1).sum()-delta,np.trace(scores)+2*delta]
res=[group(*x) for x in [(1.41,1.35),(1.59,1.225),(1.78,1.132)]]
show('France Belgium draw',res);show('central',np.average(res,weights=[.23,.56,.21],axis=0))
