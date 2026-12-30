"""Estimate Celtic progression from first leg market. Aug 18 topic 154.
Use independent Poisson goals. Vary home edge in goals about 0.4 per match.
Allow LASK slight extra-time edge as hosts and some common team uncertainty.
"""
import numpy as np
from scipy.stats import skellam
from scipy.optimize import least_squares
def win(x,y):return np.array([skellam.sf(0,x,y),skellam.pmf(0,x,y),skellam.cdf(-1,x,y)])
prices=np.array([[1.61,4.2,5.25],[1.60,4.05,5.5],[1.65,3.75,4.5],[1.60,4,5.35],[1.52,4.17,5.38]])
target=(1/prices/(1/prices).sum(1)[:,None]).mean(0)
a,b=least_squares(lambda z: win(*z)-target,[1.9,1],bounds=(.05,5)).x
print('1X2',target,'goals',a,b)
rng=np.random.default_rng(20260818)
z=rng.normal(0,.27,130000)
for h in [.32,.43,.54]:
 al,be=a-h,b+h
 scores=(rng.poisson(a+z/2)+rng.poisson(al+z/2)-rng.poisson(b-z/2)-rng.poisson(be-z/2))
 pr=win(al/3,be/3)
 print('HFA',h,'advance',round((scores>0).mean()+(scores==0).mean()*(pr[0]+pr[1]*.49),4))
