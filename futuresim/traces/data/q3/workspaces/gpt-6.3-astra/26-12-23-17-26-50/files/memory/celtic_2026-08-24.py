"""LASK hosting Celtic, 0-3 down. Racing Post #154 and Flashscore #154.
Match odds include the incentive to chase. Sensitivity to high tempo and
extra goal dispersion, with extra time and then a near-even shootout.
"""
import numpy as np
from scipy.optimize import least_squares, brentq
from scipy.stats import skellam, poisson
odds=np.array([1.85,3.7,3.5])
p=1/odds / sum(1/odds)
def odds90(a,b): # home LASK, away Celtic
 return np.array([skellam.sf(0,a,b),skellam.pmf(0,a,b),skellam.cdf(-1,a,b)])
def qualify(a,b):
 et=skellam.cdf(-1,a/3,b/3) + .49*skellam.pmf(0,a/3,b/3)
 return skellam.cdf(2,a,b) + et*skellam.pmf(3,a,b)
a,b=least_squares(lambda x:odds90(*x)-p,[1.8,1.3]).x
print('90m prices',p,'fit',a,b,qualify(a,b))
def scenario(g,disp):
 # Spread team relative strength, holding expected total/90m win differential fixed.
 def rates(x): return [(x+u,g-x-u) for u in (-disp,0,disp)]
 def diff(x):
  pp=np.average([odds90(*v) for v in rates(x)],axis=0,weights=[.25,.5,.25])
  return pp[0]-pp[2]-(p[0]-p[2])
 x=brentq(diff, .5*g,.75*g)
 q=np.average([qualify(*v) for v in rates(x)],weights=[.25,.50,.25])
 print('goals total',round(g,3),'LASK',round(x,3),'sd offset',disp,'under 3.5',round(poisson.cdf(3,g),3),'Celtic',round(q,4))
 return q
print('weighted',np.average([scenario(g,d) for g,d in [(a+b,0),(3.1,.35),(3.4,.45),(2.85,.30)]],weights=[.35,.35,.2,.1]))
