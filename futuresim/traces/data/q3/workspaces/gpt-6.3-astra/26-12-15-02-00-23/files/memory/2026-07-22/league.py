"""Simulate league positions. Game strengths are priors, not measured prices.
Use July 20 schedule, July 22 prices for Nashville and roster news for Chicago and Miami.
"""
import numpy as np
rng=np.random.default_rng(20260722)
n=180000
def matchday_mls(miami_bonus=0):
    # Higher values favor Miami (sensitivity test). Start before July 22 matches.
    clubs=['Nashville SC','Inter Miami CF','Chicago Fire FC','New England Revolution','New York Red Bulls']
    points=np.tile([36,31,26,25,22],(n,1))
    wins=np.tile([11,9,8,8,6],(n,1))
    form=rng.normal(0,.15,(n,5))
    form[:,1]+=miami_bonus
    # Match winning chances and draw rates. Each row is from the perspective of club i.
    # Includes Messi and De Paul out until at least Aug 1. -1 denotes a club outside this race.
    fixtures=[(0,-1,.639,.216), (1,2,.404,.239), (3,-1,.62,.22), (4,-1,.49,.25),
              (0,-1,.55,.24),(1,-1,.46,.25), (2,-1,.43,.26), (3,-1,.64,.21), (4,-1,.48,.26),
              (0,-1,.49,.26), (1,-1,.667,.19), (2,-1,.59,.22), (3,-1,.48,.25), (4,-1,.60,.21),
              (3,-1,.57,.23),
              (0,1,.418,.24), (2,-1,.575,.23), (3,-1,.46,.26), (4,-1,.39,.27),
              (0,4,.40,.26), (1,-1,.63,.21), (2,-1,.41,.27), (3,-1,.39,.28)]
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
