"""West Indies v Pakistan, Queen's Park Oval, 239/5 at stumps on day 1.
The four means are assumptions for future runs only. Shared pitch factor.
Gamma variation across innings. Allow for a West Indies declaration with
a big lead and Pakistan chasing with some urgency. Time budget after Sunday.
"""
import numpy as np
rng=np.random.default_rng(20260802)
def simulate(means,overs,seed=20260802,n=200000):
 rng=np.random.default_rng(seed)
 # A flatter pitch helps both teams. Greaves and Chase in, injury risk to Greaves.
 pitch=rng.lognormal(-.5*.138**2,.138,(n,1))
 shape=np.array([4.1,10.8,10.0,9.3])
 runs=np.floor(.5+pitch*rng.gamma(shape,np.array(means)/shape,(n,4)))
 # Correlate pace of scoring slightly with pitch and batting depth.
 rates=np.clip(rng.normal([3.44,3.15,3.30,3.08],[.50,.36,.45,.47],(n,4))*pitch**.28,1.9,5.25)
 wkbudget=np.clip(rng.normal(overs,22,n)-rng.exponential(16,n),170,366)
 a,b,c,d=runs.T
 x,y,z,t=rates.T
 lead=239+a-b
 # No follow-on at these totals assumed, set up a declaration with 4 runs per over.
 left=wkbudget-a/x-b/y
 declaration=np.clip((4.0*left+60-lead)/(1+4.0/z),np.maximum(380-lead,10),np.maximum(460-lead,10))
 c=np.minimum(c,declaration)
 left-=c/z
 target=lead+c+1
 # If Pakistan led by an innings, or complete the chase, the winning runs alone use time.
 chase=np.maximum(target,0)
 t=np.where((chase>t*left)&(chase<=4.2*left),np.maximum(t,chase/np.maximum(left,1)),t)
 pak=(d>=chase)&(left>=chase/t)
 wi=(d<chase)&(left>=d/t)
 return np.round([wi.mean(),pak.mean(),1-wi.mean()-pak.mean()],4)
if __name__=='__main__':
 for m in [(108,300,234,225),(112,285,249,215),(117,268,255,209)]:
  print(m,[simulate(m,v) for v in (301,331,356)])
