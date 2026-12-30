"""Sensitivity checks using provisional form and event assumptions on Sep 20.
Correlations and odds multipliers are judgments. These are not reported prices.
"""
import numpy as np
rng=np.random.default_rng(20260920)
def swim(prior,times,sd,entry,zidi,alternate=None):
 n=250000
 noise=rng.normal(size=(n,len(times)))
 u=rng.random(noise.shape)
 def meet(rho,surprise,load,confirmed):
  x=np.array(times)+noise*sd
  # The 200 fly was 0.63s inside her PB. Test differing prior expectations
  # in SD units and in cross-event correlation, plus possible fatigue.
  x[:,zidi]=times[zidi]+sd[zidi]*(np.sqrt(1-rho*rho)*noise[:,zidi]-rho*surprise)+load
  miss=u>entry
  if alternate:
   a,b=alternate
   miss[:,b]=~miss[:,a]
  if confirmed and zidi==1:miss[:,0]=u[:,0]>.993
  x[miss]+=1000
  return np.bincount(x.argmin(1),minlength=len(times))/n
 p=meet(0,0,0,False)
 print('Before form',p.round(3))
 estimates=[]
 for rho,signal,tired in [(.29,.83,.10),(.45,1.14,.051),(.6,1.43,0)]:
  q=meet(rho,signal,tired if zidi==1 else 2*tired,True)
  # Use a relative update on meaningful starting probabilities.
  # Apply an additive shift on rare outcomes to avoid unstable ratios.
  v=np.asarray(prior)
  adj=np.where(p>.01,v*q/p,np.maximum(0,v+q-p))
  adj/=adj.sum()
  estimates.append(adj)
  print(rho,signal,'change from prior',(adj-v).round(3))
 print('Revised',np.average(estimates,weights=[.27,.50,.23],axis=0).round(4))
# Use Sep 17 method to adjust priors for the change in race outlook.
swim([.72,.247,.023,.005,.005],[127.63,128.61,130.23,131.45,132.14],[.83,1.04,1.05,1.,1.1],[.979,.99,.954,.962,1],1)
swim([.756,.082,.039,.107,.011,.005],[271.4,274.59,273.41,275.85,278.33,280.6],[2.13,2.4,2.13,2.45,2.35,2.75],[.99,.72,.28,.96,.8,1],0,(1,2))
# Tunisia. Al Jazeera now identifies all four and leads with Naouar
# at day 35, specific health deterioration. Some already anticipated.
for factor in [1.15,1.55,2.1]:
 v=np.array([.8*factor,.073,.067,.06]);print('Naouar / Henchiri / Boughdiri / Channoufi',factor,(v/v.sum()).round(4))
# 231. Türkiye eliminated as already 71st. Keep broad residual.
print('Accords',np.round(np.array([.054,.044,.039,.033])/(1-.038),3))
# 232. Texas case reached ruling against TikTok on liability, with trial
# pending on penalty. Test a modest to strong increase in settlement odds
# given similarly worded claims and proximity to trial. Preserve open field.
for factor in [1.6,2.8,4.0]:
 v=np.array([.066*factor,.145,.103,.089,.071,.526]);print('TX/UT/KY/IN/IA and unassigned',factor,(v/v.sum()).round(4))
