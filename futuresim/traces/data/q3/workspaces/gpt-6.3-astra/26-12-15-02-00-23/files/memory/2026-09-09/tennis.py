"""US Open form and matchup scenarios as of the Sept 9 snapshot.
Conditional probabilities of each result. Compute both final paths including
the one open quarterfinal. No new estimates assigned to completed matches.
"""
import numpy as np
from collections import Counter
def bracket(left,right,probs):
    out=Counter()
    for i,(a,pa) in enumerate(left.items()):
        for j,(b,pb) in enumerate(right.items()):
            w=probs[i][j]
            out[a]+=w*pa*pb
            out[b]+=(1-w)*pa*pb
    assert abs(sum(out.values())-1)<1e-8
    return out
def men(zq,zk,vk,sh,zs,zt,vs,vt,ks,kt):
    first=bracket({'Alexander Zverev':zq,'Botic van de Zandschulp':1-zq},{'Karen Khachanov':1},[[zk],[vk]])
    second={'Ben Shelton':sh,'Frances Tiafoe':1-sh}
    return bracket(first,second,[[zs,zt],[ks,kt],[vs,vt]]),second
def women(sab,ryb,sr,sg,pr,pg):
    return bracket({'Aryna Sabalenka':sab,'Jessica Pegula':1-sab},
                   {'Elena Rybakina':ryb,'Coco Gauff':1-ryb},[[sr,sg],[pr,pg]])
def mix(counters,weights):
    result=Counter()
    for c,w in zip(counters,weights):
        for k,v in c.items():result[k]+=v*w
    print([(a,round(b,5)) for a,b in result.most_common()])
# Zverev two long early matches, then two straight-set wins. Khachanov
# has the lighter QF after Blockx retired. Both US players played 5 sets.
# Compare scenarios of momentum after beating Alcaraz and the toll
# of the 03:33 finish, alongside uncertainty about Zverev's level.
mpaths=[[.763,.604,.392,.496,.519,.565,.284,.307,.378,.431],
        [.828,.686,.348,.568,.577,.615,.299,.348,.413,.456],
        [.881,.743,.316,.618,.625,.675,.319,.367,.456,.501]]
m=[men(*r) for r in mpaths]
mix([p[1] for p in m],[.22,.55,.23])
mix([p[0] for p in m],[.22,.55,.23])
# Sabalenka leads Pegula in recent US Open matches. Gauff won Cincinnati
# but had serving issues today. Rybakina took the last H2H in Toronto.
# Model alternative strength of the defending champion and injury risk.
wpaths=[[.589,.615,.423,.453,.374,.414],
        [.657,.551,.493,.525,.416,.452],
        [.711,.496,.559,.574,.466,.489]]
mix([women(*r) for r in wpaths],[.22,.55,.23])
