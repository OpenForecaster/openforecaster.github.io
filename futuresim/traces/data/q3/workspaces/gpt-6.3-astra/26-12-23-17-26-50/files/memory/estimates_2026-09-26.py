"""Sensitivity checks for September 26. Documentary data in date notes.
Scoring rates, effects of disruptions, ranking slopes, source weights
and match-date reliability are subjective. No subsequent reports used.
"""
from math import exp, factorial, log
import numpy as np
def display(k,x):
 print(k,np.round(x,4))
# 240. Small residual after disruption to preparations and internal vote.
# Backup keeper won't play and starter Kelleher not reported absent.
# Israel forward suspension was already included. No further injuries.
def wd(x,y):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(x),pmf(y))
 return np.array([np.tril(scores,-1).sum(),np.triu(scores,1).sum(),np.trace(scores)])
pri=np.array([.416,.321,.263])
base=wd(1.45,1.245)
samples=[pri+wd(1.45+delta,1.245-delta*.78)-base for delta in [-.025,.051,.137]]
display('Israel Ireland draw',samples)
display('weighted',np.average(samples,weights=[.23,.54,.23],axis=0))
# 241. Sindhu through to Sept 27 quarter vs Chen, final Sept 29.
# Model probability of exiting versus Chen, then the weight given
# to the question resolution date coinciding with the QF.
def badminton(loss,date):
 independent=np.array([loss,(1-loss)*.68,(1-loss)*.32])
 return date*np.array([1.,0.,0.])+(1-date)*independent
b=[badminton(*p) for p in [(.57,.72),(.669,.89),(.755,.96)]]
display("Sindhu QF SF F",b)
display('weighted',np.average(b,weights=[.15,.60,.25],axis=0))
# 242 and 243. Rank model plus recent performance adjustment.
# Sivasangari won last meeting, 11-4 11-4, nearly beat world no.1
# in Qatar. Anahat beat #6 in five, some extra fatigue risk. Abhay
# gave up 13 and 19 points respectively in QF and SF with no game lost.
# No confirmed margin for Ng. Simulate a range of ratings differences.
def duel(high,low,slope,adv):return 1/(1+exp(-slope*log(low/high)-adv))
w=[duel(5,17,slope,adj) for slope,adj in [(1.0,-.17),(1.32,-.06),(1.62,.12)]]
m=[duel(18,26,slope,adj) for slope,adj in [(1.,-.51),(1.42,-.305),(1.7,-.14)]]
for name,v in [('Sivasangari',w),('Ng',m)]:
 display(name,v);display('weighted',np.average(v,weights=[.25,.5,.25]))
# 249. Sep 26 Alayam24 and Lapress both mention Mansouri with
# unnamed sourcing. Allow shared rumors and timing error. Update once
# for a cluster, not twice as though fully independent.
p=np.array([.324,.622,.054])
post=[]
for ratio in (1.45,3.55,7.2):
 x=p*np.array([ratio,1.,1.02]);post.append(x/x.sum())
display('Mansouri Lekjaa remainder',post)
display('weighted',np.average(post,weights=[.25,.5,.25],axis=0))
