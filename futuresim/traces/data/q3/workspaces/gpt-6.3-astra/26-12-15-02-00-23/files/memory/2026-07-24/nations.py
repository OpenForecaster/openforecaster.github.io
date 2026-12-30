import numpy as np
rng=np.random.default_rng(20260724)
n=180000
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
for exposure in (0,15,30):
    print('Italy coaching delay penalty',exposure)
    for r in ([2115,1870,1900-exposure,1960],[2135,1895,1910-exposure,1950],[2070,1870,1910-exposure,1965]):uefa(r)
