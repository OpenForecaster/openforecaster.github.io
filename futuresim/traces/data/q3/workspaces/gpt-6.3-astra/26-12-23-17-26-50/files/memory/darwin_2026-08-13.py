"""Bangladesh at 96 for one after 24 overs. Approximate day-two century race.
A batter draws an exponential dismissal clock measured in expected runs.
Split strike evenly by time, with variable individual strike rates. Include
settling-in cost, morning conditions and Australia's second new ball.
The last three slots pool small tail probabilities. All rates are estimates."""
import numpy as np
rng=np.random.default_rng(413)
names=['Mominul Haque','Tanzid Hasan','Najmul Hossain Shanto','Mushfiqur Rahim','Litton Das','Mehidy Hasan Miraz','seventh remaining batter','tail 1','tail 2','tail 3']
def sim(avg,n=120000):
 start=np.array([35,32,0,0,0,0,0,0,0,0])
 # Rates per ball faced for each incoming batter
 rate=np.array([.56,.66,.54,.49,.59,.56,.46,.43,.39,.33])*rng.lognormal(-.024,.22,(n,len(avg)))
 ability=rng.lognormal(-.025,.22,(n,1))*np.array(avg)
 clocks=rng.exponential(1,rate.shape)*ability
 balls=2*(100-start)/rate
 stumps=rng.integers(455,548,(n,)).astype(float)
 arrivals=np.zeros((n,2))
 winner=np.full(n,-1)
 rows=np.arange(n)
 for k in range(10):
  # Day balls run on a single clock. Each partnership uses two live clocks.
  if k<2:inn=np.full(n,k)
  else:inn=arrivals.argmin(axis=1)
  t=arrivals[rows,inn]
  # Assume slightly higher hazard first 20 balls faced by new batters
  extra=.14 if k<2 else .57
  r=rate[:,k]/2
  def risk(x):
   return x+extra*np.minimum(40,x)+.24*np.clip(55-t,0,x)+.42*np.clip(396-np.maximum(t,336),0,np.maximum(0,x-np.maximum(336-t,0)))
  life=clocks[:,k]/r
  dt=life
  for _ in range(5):dt=life-(risk(dt)-dt)
  # If the batter hits 100, save the first such time across the lineup.
  hit=(life>risk(balls[:,k]))&(t+balls[:,k]<stumps)
  winner[hit]=k
  stumps[hit]=t[hit]+balls[hit,k]
  arrivals[rows,inn]=t+np.maximum(1,dt)
 # Drop cases where both partners are dismissed before a last pair century
 winner[stumps>arrivals.min(axis=1)]=-1
 return np.bincount(winner[winner>=0],minlength=10)/n
if __name__=='__main__':
 scenarios=[[36,31,34,32,35,27,17,13,10,7],[39,34,31,33,37,29,17,12,10,7],[35,35,32,35,38,26,18,14,9,7],[39,30,37,37,36,32,17,12,9,7]]
 for v in scenarios:
  p=sim(v)
  print('Any',round(p.sum(),4),'Conditional shares',np.round(p/p.sum(),4))
