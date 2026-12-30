"""Simulate Spa with 17 July prices adjusted for Friday practice.
Antonelli leads Russell by 25 with five wins, and cannot be passed.
Leclerc is 46 behind Russell. Hamilton needs at least 8 more points than Russell.
If Hamilton wins and Russell is second, both have two wins, and Russell has
more second places. If both finish lower, Russell wins a tie by victories.
"""
import numpy as np
rng=np.random.default_rng(20260717)
n=250000
# Antonelli Russell Hamilton Leclerc Verstappen Hadjar Norris Piastri and five more
pts=np.array([25,18,15,12,10,8,6,4,2,1,0,0,0])
# July 17 Total Motorsport prices from Bet365, Ladbrokes, Sky Bet and BetMGM. Sharpen to account
# for shared team effect, longshot bias and DNF risk flattening win probabilities.
odds=np.array([2.47,3.94,4.55,6.45,11.5,92,24,39,351,401,501,751,1001])
# FP1 and FP2 Hamilton P2/P4 vs Russell P8 twice. One bad lap,
# team expects overnight correction. FP2 long runs cut by red flag.
# Antonelli fastest. Verstappen P1/P3. Hadjar back of grid, Norris -10.
shift=np.array([1.23,.67,1,.91,1.52,.23,1.23,1.03,1,1,1,1,1])
spa=(shift/odds)**1.17
spa/=spa.sum()
print('Raw prices',np.round((1/odds)/np.sum(1/odds),3))
for multiplier in [.8,1,1.3]:
 grid=np.repeat(rng.normal(0,.35,(n,7)),2,axis=1)[:,:len(pts)]
 driver=rng.normal(0,.36,grid.shape)
 base=spa.copy()
 base[2:4]*=multiplier
 perf=np.log(base)+grid+driver+rng.gumbel(0,1,grid.shape)
 perf[rng.random(grid.shape)<.096]-=10.
 rank=(-perf).argsort(axis=1).argsort(axis=1)
 print('Spa GP',multiplier, np.round((rank[:,:8]==0).mean(axis=0),3))
 standings=pts[rank[:,:4]]+np.array([179,154,147,108])
 assert np.all(standings[:,0]>=standings[:,1:4].max(axis=1))
 p=(standings[:,1]>=standings[:,2]).mean()
 print('Russell 2nd',p, 'Hamilton 2nd',1-p,'tie',np.mean(standings[:,1]==standings[:,2]))
