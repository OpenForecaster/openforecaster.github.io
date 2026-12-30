"""July 16. MacDailyNews market capitalizations, Thursday after close.
Estimate chance of Apple leading at the close or some time on Friday.
A zero-drift log spread is a first approximation over one trading day.
"""
import numpy as np
from scipy.special import ndtr
rng=np.random.default_rng(20260716)
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([5.023,4.895,4.325])
print("Caps in trillions",cap, "Gap NV / AAPL", cap[0]/cap[1]-1)
cov=corr*np.outer(s,s)
r=rng.multivariate_normal(np.zeros(3),cov,400000)
p=np.zeros(3)
hit=0
for f,pr in [(1,.69),(1.3,.24),(.8,.07)]:
 sim=np.bincount(np.argmax(cap*np.exp(r*f),axis=1),minlength=3)/len(r)
 p+=sim*pr
 diff_sd=np.sqrt(cov[0,0]+cov[1,1]-2*cov[0,1])
 touch=2*ndtr(-np.log(cap[0]/cap[1])/f/diff_sd)
 hit+=touch*pr
 print(f,sim,touch)
print("July 17 close",p,"intraday crossover, Brownian estimate",hit)
# Publication depends on whether a story is deemed newsworthy.
# Model as weighted likelihood of reporting the crossover vs a routine update.
base=.72*p[1]+.28*hit
for ratio in (1,1.3,1.65,2,2.5):
 print("Relative reporting weight for a change",ratio,"Pr Apple reported",ratio*base/(1-base+base*ratio))
