"""Leagues Cup Phase One proxy simulation. 18 MLS entrants ranked on 3 games,
3/2/1/0 points, goal difference then goals and random tie-breaking.
No direct matchups among MLS teams. Rates are judgmental, with margin for injuries.
"""
import numpy as np
def phase_one(shift):
    n=68000
    rng=np.random.default_rng(805)
    # Opponents vary in quality, home advantage included.
    strength=rng.normal(.085,.17,(n,18,1))+rng.normal(0,.15,(n,18,3))
    strength[:,0,:]=rng.normal([.42,.155,.33],.09,(n,3))+shift
    ours=rng.poisson(1.43*np.exp(strength))
    opp=rng.poisson(1.32*np.exp(-strength))
    # Day 1 final MLS scores in order Cincinnati, Columbus, Charlotte, Minnesota, RSL, Vancouver.
    ours[:,1:7,0]=[3,3,3,1,1,0]
    opp[:,1:7,0]=[1,1,0,2,1,1]
    # San Luis leading 1-0 in early first half, kickoff 20:40 Argentina, last report 20:49.
    ours[:,0,0]=rng.poisson(.9*1.43*np.exp(strength[:,0,0]))
    opp[:,0,0]=1+rng.poisson(.9*1.32*np.exp(-strength[:,0,0]))
    points=np.where(ours>opp,3,np.where(ours==opp,1+(rng.random(ours.shape)<.5),0))
    points[:,5,0]=1
    score=points.sum(axis=2)*1000+(ours-opp).sum(axis=2)*30+ours.sum(axis=2)+rng.random((n,18))
    q=(score>score[:,:1]).sum(axis=1)<=3
    print('offset',shift,'win rates',np.round(np.mean(ours[:,0,:]>opp[:,0,:],axis=0),3),'reaching QF',round(q.mean(),4))
    print('opening points, probability, conditional qualification probability', [(i,round((points[:,0,0]==i).mean(),3),round(q[points[:,0,0]==i].mean(),3)) for i in range(4)])
for shift in [0,-.08,.08]:phase_one(shift)
