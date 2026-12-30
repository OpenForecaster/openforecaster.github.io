"""Estimate Pan Pacific gold chances with plausible entry rates and distributions for a single race.
Times in seconds are forecasts for finals. Entry probabilities account for scheduling and selection.
The remaining field has a distribution for its best finisher.
"""
import numpy as np
rng=np.random.default_rng(726)
def race(names,means,spreads,starts,changed,probs,N=250000):
    times=np.array(means)+np.array(spreads)*rng.standard_normal((N,len(names)))
    uniforms=rng.random(times.shape)
    for p in probs:
        starts[changed]=p
        winners=np.argmin(times+1000*(uniforms>starts),axis=1)
        print(names[changed],'entry',p,dict(zip(names,(np.bincount(winners,minlength=len(names))/N).round(4))))
race(['Ledecky','Pallister','McIntosh','Fairweather','remaining field'],
     [486.5,488.72,487.35,498,498.3],[2.25,2.52,2.9,3.8,3.28],[.991,.945,.34,.86,1],2,[.13,.34,.65])
