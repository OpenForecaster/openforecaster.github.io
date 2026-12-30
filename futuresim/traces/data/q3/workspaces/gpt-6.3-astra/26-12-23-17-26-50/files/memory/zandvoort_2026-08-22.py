"""Dutch GP after Saturday sprint and qualifying. Grid and pace signals
from Reuters 185,497,586 and 149 #1,2. Independent grid model combined
with prices after removing the bookmaker margin. Estimates, not observations,
for points not measured in articles. Same ordering as Aug 21."""
import numpy as np
rng=np.random.default_rng(20260822)
n=180000
names=['Russell','Antonelli','Norris','Piastri','Leclerc','Hamilton','Verstappen']
grid=np.array([1,2,0,3,5,4,6])
prior=np.array([.102,.278,.173,.066,.129,.158,.068])
cost=-.157*np.log(prior/prior.max())
# Quali gaps, approximate for Ferrari and Red Bull. Sprint pace adjusted
# for running in traffic behind Norris and the Leclerc overtake.
q=np.array([.102,.133,0,.142,.25,.23,.39])
sprint=np.array([.02,.10,.197,.26,0,.32,.32])
# Secondary FP1 long run information centered at team level.
lr=np.array([.57,.57,.45,.65,.19,.04,.90])
pace=.31*cost+.19*q+.40*sprint+.10*lr
p=[]
for sd,penalty,dnf in [(.22,.105,.08),(.30,.085,.12),(.185,.126,.069)]:
 team=rng.normal(0,.085,(n,4)).repeat(2,axis=1)[:,:7]
 car=rng.normal(0,sd,(n,7))
 perf=pace+team+car+penalty*grid+.066*(grid>0)
 perf[rng.random(perf.shape)<dnf]+=9
 p.append(.98*np.bincount(perf.argmin(1),minlength=7)/n)
model=np.average(p,axis=0,weights=[.57,.28,.15])
decimal=np.array([[3,3.4,2.625,26,21,17,41],[3.25,3.50,2.60,21,17,15,41]])
market=(.98/decimal/(1/decimal).sum(1)[:,None]).mean(0)
final=.67*market+.33*model
for k,*l in zip(names,market,model,final):
 print(k,*[round(v,4) for v in l])
