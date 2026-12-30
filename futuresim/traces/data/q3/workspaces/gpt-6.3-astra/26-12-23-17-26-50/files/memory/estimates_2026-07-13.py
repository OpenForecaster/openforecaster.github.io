"""July 13. MacDailyNews market caps at close, TradingKey change estimates.
Al Jazeera source could report intraday, allow for both three and four sessions.
"""
import numpy as np
rng=np.random.default_rng(20260713)
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([4.930,4.660,4.302])
print('Reported caps in trillions',cap)
print('Rolling caps through Monday, two leaders',np.array([4.89657083,4.65531205])*[1.0403,.9972]*[.9661,1.0063])
r=rng.multivariate_normal(np.zeros(3),corr*np.outer(s,s),400000)
p=np.zeros(3)
for t,weight in [(3,.16),(4,.84)]:
 for f,pr in [(1,.72),(1.3,.22),(.8,.06)]:
  sim=np.bincount(np.argmax(cap*np.exp(r*f*t**.5),axis=1))/len(r)
  p+=sim*pr*weight
  print(t,f,sim)
print('July 17 leaders',p)
