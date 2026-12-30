"""Leagues Cup Phase One proxy simulation. 18 MLS entrants ranked on 3 games,
3/2/1/0 points, goal difference then goals and random tie-breaking.
No direct matchups among MLS teams. Rates are judgmental, with margin for injuries.
"""
import numpy as np
def phase_one(shift):
    n=68000
    rng=np.random.default_rng(803)
    # Opponents vary in quality, home advantage included.
    strength=rng.normal(.085,.17,(n,18,1))+rng.normal(0,.15,(n,18,3))
    strength[:,0,:]=rng.normal([.42,.155,.33],.09,(n,3))+shift
    ours=rng.poisson(1.43*np.exp(strength))
    opp=rng.poisson(1.32*np.exp(-strength))
    points=np.where(ours>opp,3,np.where(ours==opp,1+(rng.random(ours.shape)<.5),0))
    score=points.sum(axis=2)*1000+(ours-opp).sum(axis=2)*30+ours.sum(axis=2)+rng.random((n,18))
    q=(score>score[:,:1]).sum(axis=1)<=3
    print('offset',shift,'win rates',np.round(np.mean(ours[:,0,:]>opp[:,0,:],axis=0),3),'reaching QF',round(q.mean(),4))
for shift in [0,-.08,.08]:phase_one(shift)
