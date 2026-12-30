"""Finals as at the rain delay. Pegula serving at 6-4 1-2, WTA and Heavy. Fritz–Jodar yet to start."""
from functools import lru_cache
import numpy as np
prices=[(1.72,2.09),(1.70,2.10),(1.74,2.05),(1.73,2.1),(1.73,2.05),(1.67,2.18),(1.74,2.2)]
print('Fritz consensus',np.mean([b/(a+b) for a,b in prices]))
def peg(h,e,t):
 @lru_cache(None)
 def setwin(i,j,serve):
  if i==j==6:return t
  if max(i,j)>=6 and abs(i-j)>1:return float(i>j)
  p=h if serve else 1-e
  return p*setwin(i+1,j,not serve)+(1-p)*setwin(i,j+1,not serve)
 second=setwin(1,2,True)
 third=(setwin(0,0,False)+setwin(0,0,True))/2
 match=second+(1-second)*third
 return third**2*(3-2*third),second,third,match
for z in [(.65,.61,.535),(.695,.625,.56),(.735,.63,.58)]:
 print(z,'before, set 2, set 3, win',np.round(peg(*z),4))
