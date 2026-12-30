"""MLS current through July 25. July 20 fixture list with score updates via teams and Sportscore.
Remaining match rates are estimates, with Nashville injuries and Casemiro debut factored in.
"""
import numpy as np
rng=np.random.default_rng(20260801)
n=180000
def matchday_mls(miami_bonus=0):
    # Higher values favor Miami (sensitivity test). Start after July 25 matches.
    clubs=['Nashville SC','Inter Miami CF','Chicago Fire FC','New England Revolution','New York Red Bulls']
    points=np.tile([39,37,26,29,22],(n,1))
    wins=np.tile([12,11,8,9,6],(n,1))
    form=rng.normal(0,.15,(n,5))
    form[:,1]+=miami_bonus
    # Match winning chances and draw rates. Each row is from the perspective of club i.
    # Messi has returned to training as of July 29. Aug 1 -- Messi on bench, De Paul starts, 2 others suspended. -1 denotes a club outside this race.
    fixtures=[(0,-1,.49,.263), (1,-1,.699,.180), (2,-1,.59,.22), (3,-1,.48,.25), (4,-1,.60,.21),
              (3,-1,.57,.23),
              (0,1,.387,.242), (2,-1,.575,.23), (3,-1,.46,.26), (4,-1,.39,.27),
              (0,4,.40,.26), (1,-1,.651,.204), (2,-1,.41,.27), (3,-1,.39,.28)]
    for i,j,w,d in fixtures:
        effect=form[:,i]-(form[:,j] if j>=0 else 0)
        wp=w*np.exp(effect)
        lp=(1-w-d)*np.exp(-effect)
        u=rng.random(n)*(wp+d+lp)
        W=(u<wp)
        L=(u>=wp+d)
        D=~(W|L)
        points[:,i]+=3*W+D
        wins[:,i]+=W
        if j>=0:
            points[:,j]+=3*L+D
            wins[:,j]+=L
    # MLS ties go to total wins, with remaining tie-breaks approximated.
    outcome=np.argmax(points*100+wins*2+rng.random((n,5)),axis=1)
    print(miami_bonus,dict(zip(clubs,(np.bincount(outcome,minlength=5)/n).round(5).tolist())))
for b in (0,-.12,.15):matchday_mls(b)
