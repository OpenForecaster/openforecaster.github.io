"""Port of Spain after day three. WI 344 and 103/6, Pakistan 387.
Greaves with tail, Brandon King questionable with back spasms. Last day
produced 14 wickets for just 224 runs. Vary pitch, tail, King and weather.
"""
import numpy as np
def sim(remaining,chase,king_fraction,seed=20260804,n=240000):
 rng=np.random.default_rng(seed)
 # Surface and playing conditions shared by both teams. King may be
 # limited even if he bats. He did not open the second innings.
 pitch=rng.lognormal(-.5*.177**2,.177,(n,1))
 runs=rng.gamma([2.35,1,8.35],[remaining/2.35,18,chase/8.35],(n,3))*pitch
 tail,king,pak=runs.T
 more=np.floor(tail+king*(rng.random(n)<king_fraction))
 target=61+more
 # Conservative slow rates on spinning surface and right tail for lost overs.
 rates=np.maximum(1.7,rng.normal([2.95,2.95],[.58,.53],(n,2))*pitch**.28)
 overs=np.clip(rng.normal(175,9,n)-rng.exponential(15,n),0,188)
 overs*=np.where(rng.random(n)<.025,rng.uniform(.1,.62,n),1.)
 complete=more/rates[:,0]+np.minimum(target,pak)/rates[:,1] <= overs
 wi=complete&(pak<target-1)
 tie=complete&(np.floor(pak)==target-1)
 pk=complete&(pak>=target)
 assert np.all((wi|tie|pk)==complete)
 return np.round([target.mean(),pk.mean(),wi.mean(),1-complete.mean(),tie.mean()],4)
if __name__=='__main__':
 print('target, Pakistan, West Indies, draw, tie')
 for r,b in [(39,137),(45,160),(50,179),(54,198)]:
  for k in [.25,.72]:
   print(r,b,k,sim(r,b,k))
