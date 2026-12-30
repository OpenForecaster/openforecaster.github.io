"""Sensitivity checks for September 17, 2026.
Event data from local articles and saved sources. Match odds, strength, form
uncertainty and selection probabilities are judgmental, not observed prices.
"""
from pathlib import Path
import numpy as np
from math import exp,factorial
rng=np.random.default_rng(20260917)
# 213. El Hammamy won in 87 minutes today. Orfi still needs to win the
# tournament. SF result missing from the snapshot. She won London and the
# world title, Hania the Tour Finals. Hutton is no.12, first platinum SF.
for hutton,final in [(.15,.53),(.09,.569),(.065,.605)]:
 print('Orfi to no.1',hutton,final,round((1-hutton)*final*.995,3))
# 214. Extension inferred from Nike signature product leak, no
# official announcement, only one day left, incumbent by default.
for factor in (2.,3.5,6.):
 print('Nike',factor,round(.772*factor/(.772*factor+.228),3))
# 223,226 and 229. Actual schedule for Yu Zidi and Ohashi now reported
# by AFP and Kyodo. Carry forward performance and prior eligibility assumptions.
# Simulate only the effect of replacing provisional event entry probabilities.
def sim(times,sd,old,new,alternate=None,shift=0):
 n=180000
 t=rng.normal(times,sd,(n,len(sd)))
 u=rng.random(t.shape)
 def meet(probs,s):
  miss=u>probs
  if alternate:
   a,b=alternate
   miss[:,b]=~miss[:,a]
  v=t+1000*miss
  v[:,0]-=s
  return np.bincount(v.argmin(1),minlength=len(sd))/n
 p=meet(old,0)
 q=meet(new,shift)
 print('old/new/delta',p.round(4),q.round(4),(q-p).round(4))
sim([127.63,128.61,130.23,131.45,132.14],[.83,1.04,1.05,1.,1.1],[.979,.948,.954,.962,1],[.979,.99,.954,.962,1])
sim([271.4,274.59,273.41,275.85,278.33,280.6],[2.13,2.4,2.13,2.45,2.35,2.75],[.968,.72,.28,.96,.8,1],[.99,.72,.28,.96,.8,1],(1,2))
for adj in (0,.05,.1):
 sim([127.54,128.88,129.30,130.32,130.51,130.14,130.69],[.85,.94,.87,1.12,1.12,1.01,1.14],[.978,.82,.18,.94,.94,.904,1],[.994,.82,.18,.94,.94,.904,1],(1,2),adj)
# 228. Four career head-to-head wins by Ri, including 14kg in 2025.
# New article quotes Chanu focusing on podium. Give most weight to recent
# totals and model a chance of an elite Chinese competitor, roster unclear.
n=200000
t=rng.normal([212.,199.,195.,193.,196.,210.,191.],[5.3,5.5,5.,5.3,6.,5.,5.6],(n,7))
u=rng.random(t.shape)
for ri,cn in [(.66,.22),(.78,.15),(.9,.08)]:
 ready=u<[ri*.92,.908,.77,.71,.55,cn*.89,1.]
 print('Ri Chanu Thai TPE Li eliteCN field',ri,cn,(np.bincount((t-500*(~ready)).argmax(1),minlength=7)/n).round(3))
# 239. Strong regional advantage for Japan. Model three knockout wins, 
# vary the strength of the toughest opponent. Roster not fully known.
for qf,sf,f in [(.96,.91,.80),(.987,.96,.87),(.994,.984,.942)]:
 print('Kurihara',round(qf*sf*f,3))
# 240. Collins already marked out. Add small impact of Coleman, Brady,
# Szmodics out, Lawal injured, Israel keeping Khalaili and Gloukh.
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for d in [.01,.03,.05]:
 print('Ireland draw Israel',d,([.372,.263,.365]+wd(1.371-.75*d,1.357+d)-wd(1.371,1.357)).round(3))
# 242. Very close vs world #1, qualifier and home factor for Watanabe.
# Update Sivasangari only and redistribute in proportion to previous field.
for multiplier in (1.15,1.28,1.38):
 x=np.array([.477*multiplier,.302,.139,.032,.02,.03])
 print('Sivasangari and rest',multiplier,(x/x.sum()).round(3))
