"""Pakistan 199/3 at stumps. Condition on a five-wicket haul this innings.
Vary whether shared wicket-taking rates favor pace as strongly as day 2.
Pace bowlers Seales, Shamar Joseph and Roach start at 1 each. Model uncertainty
by a Dirichlet distribution across wicket shares, incl. run-outs etc."""
import numpy as np
rng=np.random.default_rng(20260726)
for shares in [[.275,.245,.224,.135,.065,.037,.019],[.25,.224,.202,.221,.053,.035,.015]]:
 for total in (12,30,60):
  n=160000
  c=rng.dirichlet(np.array(shares)*total,n)
  wickets=np.zeros(c.shape,dtype=int)
  cuts=np.cumsum(c,axis=1)
  for _ in range(7):
   wickets[np.arange(n),(rng.random((n,1))>cuts).sum(1)]+=1
  wickets[:,:3]+=1
  five=(wickets[:,:6]>=5)
  print('5wi',shares[3],total,round(five.any(1).mean(),3), 'conditional',np.round(five.sum(0)/five.sum(),3))
