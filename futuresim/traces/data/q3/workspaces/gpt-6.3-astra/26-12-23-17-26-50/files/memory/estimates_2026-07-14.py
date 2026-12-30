"""July 14. MacDailyNews July 13 caps rolled forward by TradingKey close returns.
Allow for an intraday Al Jazeera article or the July 17 closing market caps.
"""
import numpy as np
rng=np.random.default_rng(20260714)
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([4.930,4.660,4.302])*[1.0406,.9923,1.0199]
print('Estimated caps in trillions',cap)
r=rng.multivariate_normal(np.zeros(3),corr*np.outer(s,s),400000)
p=np.zeros(3)
for t,weight in [(2,.16),(3,.84)]:
 for f,pr in [(1,.72),(1.3,.22),(.8,.06)]:
  sim=np.bincount(np.argmax(cap*np.exp(r*f*t**.5),axis=1),minlength=3)/len(r)
  p+=sim*pr*weight
  print(t,f,sim)
print('July 17 leaders',p)
