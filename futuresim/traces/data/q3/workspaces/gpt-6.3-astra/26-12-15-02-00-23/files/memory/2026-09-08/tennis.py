"""Simulate remaining US Open draw after Tiafoe and Sabalenka advanced.
The diagonal of the pairwise matrix does not enter the calculation.
Eighth slot in the men's draw is filled by the other bottom QF, with
Tiafoe already in the SF. The only possible US tie was eliminated with Tien.
"""
import numpy as np
from collections import Counter
import itertools
def matchup(x):
    return 1/(1+np.exp(-x))
def adv(a,b,win):
    out=Counter()
    for i,pi in a.items():
        for j,pj in b.items():
            w=win(i,j)
            out[i]+=pi*pj*w
            out[j]+=pi*pj*(1-w)
    return out
def point(p):return {p:1.}
def men(al,az,spread,sh,zv,kh):
    strength={'Zverev':az,'Van de Zandschulp':-.076,'Khachanov':.545,'Blockx':.408,'Tiafoe':.827,'Shelton':.971,'Alcaraz':al}
    def w(x,y):
        return matchup(spread*(strength[x]-strength[y]))
    top=adv({'Zverev':zv,'Van de Zandschulp':1-zv},{'Khachanov':kh,'Blockx':1-kh},w)
    bottom=adv(point('Tiafoe'),{'Shelton':sh,'Alcaraz':1-sh},w)
    return adv(top,bottom,w),1-bottom['Shelton']
def men_mix(args):
    p=Counter()
    us=0.
    for wt,*y in args:
        c,u=men(*y)
        for k,v in c.items():p[k]+=wt*v
        us+=wt*u
    assert abs(sum(p.values())-1)<1e-8
    print('Men',[(k,round(v,5)) for k,v in p.most_common()],'US Tiafoe',round(us,5))
# First use just player form. Then allow that the market's September 11 listed
# date for best American is consistent with a possible US vs US semi. Treat
# it as a noisy clue, as the reporting date may just reflect the SF recap.
paths=[[.16,1.58,1.173,1.01,.285,.772,.47],
       [.53,2.079,1.265,1.084,.2,.827,.506],
       [.31,2.273,1.346,1.113,.162,.879,.542]]
men_mix(paths)
for lr in [2.,4.]:
    alt=[x.copy() for x in paths]
    for x in alt:x[4]=x[4]*lr/(1-x[4]+lr*x[4])
    men_mix(alt)
# Gauff has taken 20 sets in a row and owns a 5-0 record against Andreeva.
# Rybakina 4-1 against Zheng, lost 25 games so far. The lowest case
# leaves room for a setback after her ankle injury. Sabalenka now has
# 18 successive singles wins at the US Open, her first top-10 win since March.
def women(sab,gauff,ryba,nav,ga,rz):
    s={'Sabalenka':sab,'Gauff':gauff,'Rybakina':ryba,'Pegula':1.26,
       'Navarro':.811,'Andreeva':1.106,'Zheng':.977}
    w=lambda a,b:matchup(s[a]-s[b])
    top=adv(point('Sabalenka'),{'Pegula':1-nav,'Navarro':nav},w)
    bottom=adv({'Gauff':ga,'Andreeva':1-ga},{'Rybakina':rz,'Zheng':1-rz},w)
    return adv(top,bottom,w)
mix=Counter()
for wt,*params in [[.21,1.55,1.572,1.48,.416,.653,.644],
                    [.53,1.705,1.697,1.705,.351,.731,.747],
                    [.26,1.89,1.75,1.825,.308,.768,.803]]:
    for k,v in women(*params).items():mix[k]+=wt*v
assert abs(sum(mix.values())-1)<1e-8
print('Women',[(k,round(v,5)) for k,v in mix.most_common()])
