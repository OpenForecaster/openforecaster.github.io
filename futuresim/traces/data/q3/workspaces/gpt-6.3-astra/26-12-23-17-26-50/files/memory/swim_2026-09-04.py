"""Asian Games. Pan Pac results from #229, June times in september.md.
200 BR China event list per 223 #4, full CN team 223 #2. Keep selection
risk for JP second entry and CHN medley. Use expected championship final
performances in seconds, approximate variability, not PBs. Include a small
chance of missing the race. Results guide forecasts together with priors.
"""
import numpy as np
rng=np.random.default_rng(20260904)
n=180000
def sim(names,times,sd,p,replace=None):
 for scale in [.8,1.,1.24]:
  t=rng.normal(times,np.array(sd)*scale,(n,len(sd)))
  miss=rng.random(t.shape)>p
  if replace:
   a,b=replace
   miss[:,b]=~miss[:,a]
  t[miss]+=1000
  print(scale,dict(zip(names,(np.bincount(t.argmin(1),minlength=len(sd))/n).round(3))))
sim(['Yiting','Zidi','Narita','Japan2','rest'],[127.63,128.61,130.23,131.45,132.14],[.83,1.04,1.05,1.,1.1],[.979,.948,.954,.962,1])
sim(['Zidi','Wenxi','Yiting','Narita','Kobori','rest'],[271.4,274.59,273.41,275.85,278.33,280.6],[2.13,2.4,2.13,2.45,2.35,2.75],[.968,.72,.28,.96,.8,1],(1,2))
sim(['Ohashi','Watanabe','Fukasawa','Wang','Yu','Mak','rest'],[127.54,128.88,129.30,130.32,130.51,130.14,130.69],[.85,.94,.87,1.12,1.12,1.01,1.14],[.978,.82,.18,.94,.94,.904,1],(1,2))
