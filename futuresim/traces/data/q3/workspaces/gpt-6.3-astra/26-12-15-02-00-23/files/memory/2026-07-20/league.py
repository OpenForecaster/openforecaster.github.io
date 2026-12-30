"""Simulate league positions. Game strengths are priors, not measured prices.
MLS schedule via sources 27c. UEFA schedule via 112. Seed fixed.
"""
import numpy as np
rng=np.random.default_rng(20260720)
n=180000
def matchday_mls(miami_bonus=0):
    # Higher values favor Miami (sensitivity test). Start on July 20.
    clubs=['Nashville SC','Inter Miami CF','Chicago Fire FC','New England Revolution','New York Red Bulls']
    points=np.tile([36,31,26,25,22],(n,1))
    wins=np.tile([11,9,8,8,6],(n,1))
    form=rng.normal(0,.15,(n,5))
    form[:,1]+=miami_bonus
    # Match winning chances and draw rates. Each row is from the perspective of club i.
    # Includes Messi and De Paul out until at least Aug 1. -1 denotes a club outside this race.
    fixtures=[(0,-1,.71,.18), (1,2,.42,.26), (3,-1,.62,.22), (4,-1,.49,.25),
              (0,-1,.55,.24),(1,-1,.45,.25), (2,-1,.41,.26), (3,-1,.64,.21), (4,-1,.48,.26),
              (0,-1,.49,.26), (1,-1,.65,.20), (2,-1,.57,.23), (3,-1,.48,.25), (4,-1,.60,.21),
              (3,-1,.57,.23),
              (0,1,.43,.24), (2,-1,.55,.24), (3,-1,.46,.26), (4,-1,.39,.27),
              (0,4,.40,.26), (1,-1,.62,.22), (2,-1,.41,.27), (3,-1,.39,.28)]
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
def uefa(elos):
    teams=['France','Turkey','Italy','Belgium']
    rating=elos+rng.normal(0,42,(n,4))
    pts=np.zeros((n,4),int)
    gf=pts.copy()
    gd=pts.copy()
    away=pts.copy()
    head=[]
    # Home advantage about 60 rating points. Poisson model centered on 2.64 total goals.
    for h,a in [(2,3),(1,0),(3,0),(1,2)]:
        diff=(rating[:,h]-rating[:,a]+(72 if h==1 else 57))*.00178
        hg=rng.poisson(1.32*np.exp(diff))
        ag=rng.poisson(1.32*np.exp(-diff))
        hp=(hg>ag)*3+(hg==ag)
        ap=(hg<ag)*3+(hg==ag)
        pts[:,h]+=hp
        pts[:,a]+=ap
        gf[:,h]+=hg
        gf[:,a]+=ag
        gd[:,h]+=hg-ag
        gd[:,a]+=ag-hg
        away[:,a]+=ag
        head.append((h,a,hp,ap,hg,ag))
    leader=pts==pts.max(axis=1,keepdims=True)
    hh=pts*0
    for h,a,hp,ap,hg,ag in head:
        tied=leader[:,h]&leader[:,a]
        hh[:,h]+=tied*(hp*10000+(hg-ag)*100+hg)
        hh[:,a]+=tied*(ap*10000+(ag-hg)*100+ag)
    # H2H then overall GD, goals scored, away goals. Approximate residual ties.
    raw=pts*1.e10+hh*1.e5+gd*1000+gf*30+away+rng.random(pts.shape)
    print(elos,dict(zip(teams,(np.bincount(raw.argmax(axis=1))/n).round(5).tolist())))
for b in (0,-.12,.15):matchday_mls(b)
for r in ([2115,1870,1900,1960],[2135,1895,1910,1950],[2070,1870,1910,1965]):uefa(r)
