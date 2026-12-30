"""Darwin at stumps. Conditional probability of first century scored on day two.
Wicket and scoring rates are estimates with field conditions, batting order and start taken into account.
Two batters work in parallel, an incoming batter replaces the player dismissed first.
"""
import numpy as np
rng=np.random.default_rng(20260813)
n=180000
names=['Mominul Haque','Tanzid Hasan','Najmul Hossain Shanto','Mushfiqur Rahim','Litton Das','Mehidy Hasan Miraz','tail 1','tail 2','tail 3','tail 4']
def test(mom=37,tan=33,pitch=1):
    ability=np.array([mom,tan,35,33,32,28,12,10,9,7])*pitch
    need=np.array([65,68]+[100]*8)
    rate=np.array([.56,.54,.52,.47,.55,.55,.48,.41,.42,.4])
    env=rng.lognormal(-.014,.166,(n,1))
    pace=rng.lognormal(-.009,.135,(n,len(names)))*rate
    # Early wickets slightly more likely after arriving than for a batter resuming on 30+.
    capacity=rng.exponential(ability*env)-np.array([1.5,1.5,6,6,6,6,2,2,2,2])
    duration=(np.minimum(np.maximum(0,capacity),need)+1)*2/pace
    t=np.zeros((n,10))
    ends=duration[:,:2].copy()
    for i in range(2,len(names)):
        lane=ends.argmin(1)
        ix=(np.arange(n),lane)
        t[:,i]=ends[ix]
        ends[ix]+=duration[:,i]
    finish=np.where(capacity>=need,t+duration,1e6)
    valid=np.min(finish,axis=1)<=540
    first=finish.argmin(axis=1)
    print(mom,tan,pitch,'chance any on day two',round(valid.mean(),3),{k:round(p,4) for k,p in zip(names,np.bincount(first[valid],minlength=10)/sum(valid))})
for args in [(37,33,1),(35,35,1),(39,31,1),(37,33,.88),(37,33,1.1)]:test(*args)
