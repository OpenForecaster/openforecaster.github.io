"""July 10 markets. Update only with evidence up to end of simulation day."""
import numpy as np
from scipy.stats import norm
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([4.89657083,4.65531205,4.36706107])*[1.0403,.9972,.9952]
r=np.random.default_rng(20260710).multivariate_normal(np.zeros(3),corr*np.outer(s,s)*5,400000)
print('Nvidia, Apple, Alphabet',cap,np.bincount(np.argmax(cap*np.exp(r),axis=1))/len(r))
def bet(a,b):
 x=a/(100+a);y=100/(100+b)
 return x/(x+y)

def bothmin(a,b):
 x=a/(100+a);y=b/(100+b)
 return x/(x+y)
print('Wimbledon WTA',np.mean([bet(122,102),bothmin(114,106),bet(118,100),2.10/(2.10+1.84)]))
print('ATP',bet(500,400))
# Increase dispersion for technology repricing and a possible shock.
for fac in [1.25,1.5]:
 print('cap volatility scenario',fac,np.bincount(np.argmax(cap*np.exp(fac*r),axis=1))/len(r))
