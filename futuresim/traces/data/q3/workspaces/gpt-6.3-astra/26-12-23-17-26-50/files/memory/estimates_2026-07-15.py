"""July 15. MacDailyNews July 13 caps rolled forward by TradingKey close returns.
Allow for an intraday Al Jazeera article or the July 17 closing market caps.
"""
import numpy as np
rng=np.random.default_rng(20260715)
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([4.930,4.660,4.302])*[1.0406,.9923,1.0199]*[1.0033,1.0401,1.0317]
# Independently reported by MacDailyNews July 15 after market close.
direct=np.array([5.147,4.810,4.526])
assert np.max(abs(cap-direct))<.001
print('Estimated caps in trillions',cap)
r=rng.multivariate_normal(np.zeros(3),corr*np.outer(s,s),400000)
p=np.zeros(3)
for t,weight in [(1,.16),(2,.84)]:
 for f,pr in [(1,.72),(1.3,.22),(.8,.06)]:
  sim=np.bincount(np.argmax(cap*np.exp(r*f*t**.5),axis=1),minlength=3)/len(r)
  p+=sim*pr*weight
  print(t,f,sim)
print('July 17 leaders',p)
