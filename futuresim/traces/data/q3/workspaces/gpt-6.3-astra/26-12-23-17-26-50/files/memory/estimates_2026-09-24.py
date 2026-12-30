"""Sensitivity checks for 24 September. Inputs are judgmental, documentary sources in date notes."""
import numpy as np
from pathlib import Path
from math import exp,factorial
rng=np.random.default_rng(20260924)
def norm(x):return x/np.sum(x)
def show(label,arr):
 print(label, np.round(arr,4))
# 233. New 9.95 heat, 0.27 clear of second in heat. Allow for wind,
# when easing down, and unknown rivals. Include finalist and DQ risks.
n=180000
ss=[]
for time,sd,fail in [(10.042,.082,.041),(10.001,.071,.028),(9.975,.066,.021)]:
 t=rng.normal([time,10.155,10.168,10.181,10.17,10.188,10.186,10.219,10.21,10.222,10.20,10.227],sd,(n,12))
 t+=rng.exponential(.15,t.shape)*(rng.random(t.shape)<.055)
 m=rng.random(t.shape)<[1-fail,.94,.57,.84,.83,.3,.22,.59,.78,.64,.65,.76]
 t[~m]+=10
 ss.append(np.bincount(t.argmin(1),minlength=12)/n)
show('Boonson Tada Xie Zeng Nishioka Deng Yanagita Balushi field',ss)
show('weighted',np.average(ss,axis=0,weights=[.24,.54,.22]))
# 234. Latest docket tracking. Two appeals at Sixth court argued together,
# First and Ninth new opinion unlikely, Tenth at a very early stage.
for fh in [.93,1.08,1.23]:
 show("Sixth Fourth Second Tenth Ninth rest",norm(np.array([.523,fh*.398,.03,.017,.007,.012])))
# 236. Russell's tow, Antonelli fastest before hydraulics issue, no FP2.
for w in [.5,.8,1.1]:
 x=np.array([.303,.188,.151,.141,.10,.079,.038])
 show("ANT NOR LEC RUS VER HAM field",norm(x*np.array([.87,.67,1.13,1.68,1.47,1.13,.91])**w))
# 239. Kurihara won four of four, including at least one match
# against possible elite competition. Assume 3 sudden-death rounds.
for r in [[.987,.949,.87],[.996,.975,.916],[.999,.986,.953]]:
 print("champion chance",np.prod(r))
# 240. Ireland conceded 22 shots, Israel 1-1 until 90+ after red at 56'.
# Assess forward suspension and poor Irish form jointly.
def wd(x,y):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(x),pmf(y))
 return np.array([np.tril(scores,-1).sum(),np.triu(scores,1).sum(),np.trace(scores)])
for x,y in [(1.394,1.29),(1.45,1.245),(1.505,1.214)]:
 show('Israel Ireland draw',np.array([.388,.35,.262])+wd(x,y)-wd(1.414,1.332))
# 241. R64 bye, path described as easy until QF against fourth-ranked Chen.
# Womens gold listed Sep 29; QF is plausible Sep 27. Blend schedule signal
# with independent forecasts based on win probabilities for each match.
for q,r,c,s in [(.96,.835,.26,.23),(.98,.88,.33,.32),(.99,.925,.41,.38)]:
 p=-np.diff(np.r_[np.cumprod([1.,q,r,c,s]),0])
 show('R32 R16 QF SF F ignoring schedule',p)
 show('plus schedule',norm(p*np.array([.27,.62,1,.25,.13])))
# 242. Strong 3-0, known opponent Khanna 71. Estimate 92-95% vs earlier
# estimate 79-86%, also avoid small unseeded early-round loss risk.
for w in [1.12,1.27,1.39]:
 show("Sivasangari Watanabe Anahat Aira Chan field",norm(np.array([.611,.251,w*.097,.021,.010,.010])))
# 243. Account for R16 result and now confirmed quarter pairings. Use a
# ranking simulation, approximate weaker seeds in top half, no R16 upsets
# modeled for bottom half. Some adjustment for Chotrani's five-game match.
def squash(power,defense,n=100000):
 rank=np.array([18.,26.,29.,38.,44.,48.,51.,58.,65.,72.,85.,100.,122.,143.,172.,194.])
 merit=power*(-np.log(rank))+np.array([defense,.055,.03,-.08,.04,0,.18,0,0,.12,0,0,0,0,0,0])
 m=merit+rng.normal(0,.19,(n,len(rank)))
 x=np.arange(n)
 def duel(a,b):
  ta=m[x,a];tb=m[x,b]
  return np.where(rng.random(n)<1/(1+np.exp(tb-ta)),a,b)
 # QF Ng & Zaman against remaining field, coin flip on opponents
 opp=np.where(rng.random(n)<.5,5,7)
 q1=duel(duel(0,12),duel(opp,9))
 q2=duel(duel(2,13),duel(12-opp,10))
 q3=duel(1,6)
 q4=duel(3,4)
 return np.bincount(duel(duel(q1,q2),duel(q3,q4)),minlength=len(rank))/n
y=[squash(p,d) for p,d in [(1.05,0.),(1.42,.05),(1.72,.10)]]
show('Ng Singh Zaman Chotrani Irfan Lau Tsukue Leung',np.mean(y,axis=0)[:8])
# 244. Israeli trade official specifies Spain and the Netherlands,
# latter has a Ramallah representative office. Prior considered a S22 ban.
for f in [1.2,1.5,1.9]:
 show('Netherlands Ireland Slovenia Australia Canada rest',norm(np.array([.357*f,.192,.094*.8,.068*.8,.054*1.1,.235])))
# 247. Kökçü toe injury ahead of France. No Yildiz or Calhanoglu named.
# Reduced Mbappe absence risk in absence of illness mention at MD-1.
t=Path(__file__).with_name('estimates_2026-09-22.py').read_text()
t=t[t.index('def group('):t.index('base=group(0.)')]
t=t.replace('group(s,','group(s,z,').replace('1.126+.01*s,1.854-.108*s','1.126+.01*s-.075*z,1.854-.108*s+.04*z').replace('1.379,1.333','1.379-.049*z,1.333+.028*z')
exec(t)
base=group(1.,0.)
for s,z in [(.9,.6),(.6,1.),(.35,1.3)]:
 show('France Italy Belgium Turkey',np.array([.464,.228,.138,.17])+group(s,z)-base)
# 249. Condition on PAM and allow a small probability of a less-expected
# appointee than the two top contenders. Party leader is the usual choice.
for boost in [1,1.18,1.42]:
 print('Lekjaa vs Mansouri, unconditional leading two',norm(np.array([.30*boost,.186]))*.937)
