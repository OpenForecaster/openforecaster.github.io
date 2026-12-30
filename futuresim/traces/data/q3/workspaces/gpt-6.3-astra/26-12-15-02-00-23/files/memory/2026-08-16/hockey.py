"""Pool D on neutral ground. Sensitivity to translating the June 29 FIH points gap
into a scoring-rate ratio. Approximate residual ties after points, wins, GD and GF.
Wales rating approximate. Pakistan adjusted after coaching change and warmups, Tribune and The Bridge, Aug 14."""
import numpy as np
rng=np.random.default_rng(20260816)
n=150000
def simulate(scale,boost):
    ratings=np.array([3500,3134+boost,2355,2150])+rng.normal(0,115,(n,4))
    pts=np.zeros((n,4),int)
    wins=pts.copy()
    gf=pts.copy()
    gd=pts.copy()
    for i in range(3):
        for j in range(i+1,4):
            edge=(ratings[:,i]-ratings[:,j])/scale
            # Mean total 4.65 in balanced fixture, slightly higher if unequal
            goals=4.65+0.38*edge**2
            left=goals/(1+np.exp(-edge))
            x=rng.poisson(left)
            y=rng.poisson(goals-left)
            # Opening results via Tribune and BBC on Aug 15.
            if (i,j)==(0,2): x,y=np.full(n,4),np.full(n,1)
            if (i,j)==(1,3): x,y=np.full(n,3),np.full(n,1)
            # Two recent head-to-head regulation draws, so allow a little extra mass on a draw.
            if (i,j)==(0,1):
                both=rng.random(n)<.055
                y[both]=x[both]
            if (i,j)==(0,1): print('England win and draw',round(np.mean(x>y),3),round(np.mean(x==y),3))
            for a,h,l in [(i,x,y),(j,y,x)]:
                pts[:,a]+=3*(h>l)+(h==l)
                wins[:,a]+=h>l
                gf[:,a]+=h
                gd[:,a]+=h-l
    rank=1.e7*pts+1.e5*wins+100*gd+gf+rng.random((n,4))
    print(scale,boost,dict(zip(['ENG','IND','PAK','WAL'],np.round(np.bincount(rank.argmax(1),minlength=4)/n,4).tolist())))
for scale in (785,930,1075):
    for boost in (-30,25,75):simulate(scale,boost)
