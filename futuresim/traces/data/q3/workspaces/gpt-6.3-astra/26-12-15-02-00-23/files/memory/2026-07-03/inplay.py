"""Estimate Argentina advancement conditional on 1-1 in the 84th minute.
Per-90 means reflect the large prematch gap and shot volume. Extra time at lower rates.
"""
import numpy as np
rng=np.random.default_rng(703)
for a,b in [(1.85,.75),(2.3,.62),(2.65,.55)]:
 N=250000
 left=rng.uniform(10,15,N)
 x=rng.poisson(a*left/90)-rng.poisson(b*left/90)
 t=x==0
 x[t]=rng.poisson(a*.285,t.sum())-rng.poisson(b*.285,t.sum())
 print(a,b,'chance of ET',t.mean(),'expected minutes',left.mean()+30*t.mean(),'p Argentina wins with 57% shootout chance', (x>0).mean()+.57*(x==0).mean())
