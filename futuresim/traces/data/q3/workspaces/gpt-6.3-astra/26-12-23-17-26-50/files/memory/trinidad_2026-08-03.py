"""West Indies v Pakistan, Queen's Park Oval, after day two.
WI 344, Pakistan 266/2. Means are assumed future runs for remaining innings.
Projected overs vary across weather scenarios. A flatter surface is shared
by both sides. Pakistan will likely declare with a sufficiently large lead.
"""
import numpy as np
def simulate(means,overs,seed=20260803,n=160000):
 rng=np.random.default_rng(seed)
 pitch=rng.lognormal(-.5*.155**2,.155,(n,1))
 shape=np.array([7.1,10.0,9.3])
 runs=np.floor(.5+pitch*rng.gamma(shape,np.array(means)/shape,(n,3)))
 rates=np.clip(rng.normal([3.68,3.16,3.42],[.46,.425,.56],(n,3))*pitch**.28,1.9,5.25)
 wkbudget=np.clip(rng.normal(overs,14,n)-rng.exponential(15,n),105,281)
 a,b,c=runs.T
 x,y,z=rates.T
 a=np.minimum(a,78+np.clip(rng.normal(261,26,n),184,350))
 lead=a-78
 left=wkbudget-a/x
 # Rare WI declaration if Pakistan collapse and WI bat very well.
 b=np.minimum(b,np.maximum(lead+335, (4.1*left+50+lead)/(1+4.1/y)))
 left-=b/y
 target=1+b-lead
 chase=np.maximum(target,0)
 # Preserve draw chances if target rate excessive. Allow acceleration in a short chase.
 z=np.where((chase>z*left)&(chase<=4.45*left),np.maximum(z,chase/np.maximum(left,1)),z)
 pak=(c>=chase)&(left+.001>=chase/z)
 wi=(c<chase)&(left>=c/z)
 return np.round([pak.mean(),wi.mean(),1-wi.mean()-pak.mean()],4)
if __name__=='__main__':
 for m in [(209,283,215),(238,263,231),(264,240,234),(254,298,252)]:
  print(m,[simulate(m,v) for v in (220,249,272)])
