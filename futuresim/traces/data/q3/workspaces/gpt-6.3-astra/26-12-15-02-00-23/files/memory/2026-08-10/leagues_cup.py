"""Leagues Cup Phase One proxy simulation. 18 MLS entrants ranked on 3 games,
3/2/1/0 points, goal difference then goals and random tie-breaking.
No direct matchups among MLS teams. Rates are judgmental, with margin for injuries.
"""
import numpy as np
def phase_one(shift):
    n=170000
    rng=np.random.default_rng(810)
    # Opponents vary in quality, home advantage included.
    strength=rng.normal(.085,.17,(n,18,1))+rng.normal(0,.15,(n,18,3))
    # Messi out vs Monterrey, potential absence / interrupted preparation in last fixture
    strength[:,0,:]=rng.normal([.42,-.036,.259],.09,(n,3))+shift
    ours=rng.poisson(1.43*np.exp(strength))
    opp=rng.poisson(1.32*np.exp(-strength))
    # Day 1 final MLS scores in order Cincinnati, Columbus, Charlotte, Minnesota, RSL, Vancouver.
    ours[:,1:7,0]=[3,3,3,1,1,0]
    opp[:,1:7,0]=[1,1,0,2,1,1]
    # Day 2, Miami, Orlando, Nashville, Dallas, Seattle, LAFC. Penalties only affect points.
    ours[:,[0,7,8,9,10,11],0]=[4,2,0,2,0,1]
    opp[:,[0,7,8,9,10,11],0]=[2,1,1,0,3,1]
    # Day 3 NYCFC, Philadelphia, Chicago, Austin, San Diego, Portland.
    ours[:,12:18,0]=[2,0,2,2,1,5]
    opp[:,12:18,0]=[0,1,0,0,3,2]
    # Day 4 Cincinnati, Columbus, Charlotte, Minnesota and Vancouver.
    ours[:,[1,2,3,4,6],1]=[2,2,2,0,1]
    opp[:,[1,2,3,4,6],1]=[0,1,0,0,3]
    # Day 5 Miami, Orlando, Dallas, RSL, LAFC. Day 6 Seattle.
    ours[:,[0,7,9,5,11,10],1]=[1,1,1,4,1,3]
    opp[:,[0,7,9,5,11,10],1]=[2,2,0,0,0,0]
    # Day 6 Nashville, NYC, Philadelphia, Chicago, Austin, San Diego, Portland.
    ours[:,[8,12,13,14,15,16,17],1]=[4,1,3,3,3,1,1]
    opp[:,[8,12,13,14,15,16,17],1]=[1,2,1,1,0,0,3]
    assert list((ours[0,:,:2]-opp[0,:,:2]).sum(axis=1))==[1,4,3,5,-1,4,-3,0,2,3,0,1,1,1,4,5,-1,1]
    points=np.where(ours>opp,3,np.where(ours==opp,1+(rng.random(ours.shape)<.5),0))
    points[:,4,1]=1
    points[:,5,0]=1
    points[:,11,0]=2
    score=points.sum(axis=2)*1000+(ours-opp).sum(axis=2)*30+ours.sum(axis=2)+rng.random((n,18))
    q=(score>score[:,:1]).sum(axis=1)<=3
    print('offset',shift,'win rates',np.round(np.mean(ours[:,0,:]>opp[:,0,:],axis=0),3),'reaching QF',round(q.mean(),4))
    print('final match winning margin and qualification probability if outcome achieved',[(i,round(q[(ours[:,0,2]-opp[:,0,2])==i].mean(),4)) for i in range(1,5)])
for shift in [0,-.08,.08]:phase_one(shift)
