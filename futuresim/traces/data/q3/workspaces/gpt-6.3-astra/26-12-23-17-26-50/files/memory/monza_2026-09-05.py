"""Monza grid from Reuters Sep 5 #126,723, Sky and BBC 182 results #3,5.
Use BetMGM prices (#2) with allowance for outsiders, and secondary check on
Winbet top 3 (#4). Model uses approximate team performance from Friday and
Saturday, discounting qualifying after tows. Vary Alpine race pace, allowing
for straight-line advantage on low drag setup. Penalties already applied.
"""
import numpy as np
rng=np.random.default_rng(20260905)
names=['Russell','Antonelli','Leclerc','Hamilton','Norris','Piastri','Verstappen','Gasly']
n=200000
grid=np.array([1,21,2,3,7,5,4,0])
def sim(alpine,sd,penalty,attrition):
 team=rng.normal(0,.098,(n,5))[:,[0,0,1,1,2,2,3,4]]
 pace=np.array([0,-.013,.064,.115,.179,.159,.217,alpine])+team+rng.normal(0,sd,(n,8))
 cost=penalty*rng.uniform(.65,1.26,(n,1))
 running=pace+cost*(np.minimum(5,grid)+np.maximum(0,grid-5)*.212)+.037*(grid>0)
 recovery=rng.random(n)
 running[:,1]-=np.select([recovery<.09,recovery<.38],[.49,.22],.045)
 running[rng.random(running.shape)<attrition]+=15
 return .982*np.bincount(running.argmin(1),minlength=8)/n
if __name__=='__main__':
 model=np.array([sim(*v) for v in [(.436,.214,.086,.093),(.31,.245,.097,.123),(.52,.187,.076,.085)]])
 raw=np.array([118/218,1/21,.2,1/7.5,1/17,1/17,1/17,1/11])
 market=.982*raw/raw.sum()
 mix=.66*market+.34*np.average(model,axis=0,weights=[.5,.28,.22])
 print('3 models, market, blend')
 for s,m,q,x in zip(names,model.T,market,mix):print(s,m.round(3),round(q,3),round(x,3))
