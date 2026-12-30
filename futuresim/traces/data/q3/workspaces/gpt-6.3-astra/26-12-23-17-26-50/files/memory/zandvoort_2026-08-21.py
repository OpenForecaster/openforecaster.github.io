"""Simulate qualifying and race for the Dutch GP, not the sprint.
Reuters local 780,914, topic 149 #2–5. Prior based on Aug 18 prices,
sprint errors shrunk towards practice form. Times in seconds.
"""
import numpy as np
rng=np.random.default_rng(20260821)
n=120000
names=['Russell','Antonelli','Norris','Piastri','Leclerc','Hamilton','Verstappen']
prior=np.array([.102,.278,.173,.066,.129,.158,.068])
cost=-.157*np.log(prior/prior.max())
# Adjust for damaged Mercedes floor. Partly discount Hamilton soft tyre outlier.
# Verstappen estimated gap from position 6 between .227 and .624.
sq=np.array([0,.075,.041,.099,.055,.32,.37])
# FP1 ordering beyond fourth only, use rank estimates with low weight.
fp=np.array([.125,0,.121,.32,.24,.190,.72])
# Long runs on medium. Approximate tyre offset for Verstappen on hard.
lr=np.array([.573,.569,.288,.893,.193,0,.94])
q=.43*cost+.43*sq+.14*fp
r=.49*cost+.27*sq+.24*lr
print('Qual and race gap estimates',q,r)
for variation in [.85,1,1.22]:
 team=np.repeat(rng.normal(0,.074*variation,(n,4)),2,axis=1)[:,:7]
 car=team+rng.normal(0,.056*variation,(n,7))
 quali=q+car+rng.normal(0,.12*variation,(n,7))
 grid=quali.argsort(1).argsort(1)
 # Grid position strongly matters, especially the first row. Include starts,
 # strategy, safety cars, contact and reliability.
 race=r+car+rng.normal(0,.22*variation,(n,7))+.109*grid+.07*(grid>0)
 race[rng.random(race.shape)<.082]+=9
 win=race.argmin(1)
 print(variation,'P(winner started first)',round((win==quali.argmin(1)).mean(),3))
 for prob in [quali.argmin(1),win]:
  print(' '.join(f'{name} {p:.3f}' for name,p in zip(names,.98*np.bincount(prob,minlength=7)/n)))
