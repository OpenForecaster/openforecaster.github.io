"""Rybakina heel injury update. Vary her R16 survival and head-to-head strength on the Aug 27 draw."""
import numpy as np
rng=np.random.default_rng(20260829)
women=['Sabalenka','Pegula','Gauff','Rybakina','Noskova','Muchova','Andreeva','Swiatek',
       'Shnaider','Q1','Cirstea','Svitolina','Jovic','Anisimova','Osaka','Bencic','unseeded']
s=np.array([1.48,1.08,1.58,1.20,.76,.81,.94,1.51,.49,.28,.32,.70,.22,.76,.68,.65,-.16])
pr=np.array([.779,.743,.788,.665,.56,.58,.619,.782,.4,.43,.472,.597,.37,.548,.503,.451])
def wta(actual):
    order=np.arange(16)
    if not actual:
        order[4:8]=rng.permutation(order[4:8])
        order[8:16]=rng.permutation(order[8:16])
    pairs=order[np.array([0,8,4,9,1,10,5,11,2,12,6,13,3,14,7,15])]
    players=np.where(rng.random((35000,16))<pr[pairs],pairs,16)
    for k in range(4):
        lo,hi=players[:,::2],players[:,1::2]
        chance=1/(1+np.exp(s[hi]-s[lo]))
        if actual:
            chance[(lo==2)&(hi==6)]+=.06
        players=np.where(rng.random(lo.shape)<chance,lo,hi)
    return np.bincount(players.ravel(),minlength=len(s))/len(players)

ids=[2,7,0,1,3]
p=np.array([.209,.171,.162,.105,.068])
def simulate():return np.mean([wta(True) for i in range(10)],axis=0)[ids]
base=simulate()
print([women[i] for i in ids])
for early,power in [(.69,1.25),(.71,1.34),(.745,1.45)]:
    pr[3]=early
    s[3]=power
    ratio=(simulate()/base)**.76
    print(early,power, (p*ratio).round(4))
