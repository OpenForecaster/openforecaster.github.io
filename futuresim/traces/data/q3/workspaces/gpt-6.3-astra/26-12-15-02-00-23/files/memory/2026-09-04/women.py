"""September 4. Use relative changes in estimated chance to advance,
including the observed round-three results. Opponent slot strengths
approximate the range of possible survivors in that section."""
import numpy as np
rng=np.random.default_rng(20260904)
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

p=np.array([.208,.163,.171,.121,.092])
def simulate():return np.mean([wta(True) for i in range(12)],axis=0)[ids]
pr[3]=.71
s[3]=1.34
pr[1]=.81
s[1]=1.12
pr[0]=.854
s[0]=1.535
pr[5]=.664
s[5]=.84
pr[7]=.809
pr[13]=.619
s[13]=.80
rng=np.random.default_rng(20260904)
# Iga straight sets, Rybakina heel appears improved, Osaka and Andreeva through.
pr[7]=.856
s[7]=1.533
pr[14]=.573
s[14]=.652
pr[6]=.704
s[6]=1.002

pr[3]=.79
s[3]=1.43

pr[1]=.856
s[1]=1.174
pr[2]=.849
s[2]=1.619
pr[8]=.615
women[15]='Bencic/Keys'
pr[15]=.49

# Sabalenka and Swiatek dominated. R3 Rakhimova and Bouzkova respectively.
pr[0]=.927
s[0]=1.626
pr[7]=.886
s[7]=1.566
# Noskova won and next faces Li, Muchova 6-1 6-0, Anisimova won in three
pr[4]=.761
s[4]=.798
pr[5]=.768
s[5]=.911
pr[13]=.73
s[13]=.805
# Osaka plays Mertens. Keys saved 5 match points.
pr[14]=.673
s[14]=.645
pr[15]=.583
s[15]=.634
# Eala through in fine form, seeded to play Jovic.
women[12]='Jovic/Eala'
pr[12]=.891
s[12]=.43

pr[2]=.752
rng=np.random.default_rng(20260904)
base=simulate()
p=np.array([.173,.171,.195,.112,.089])
# Sabalenka vs Townsend, Noskova vs Kostyuk, Pegula vs Cirstea, Navarro through.
pr[[0,8,4,9,1,10,5]]=1.
women[8],women[9],women[5]='Townsend','Kostyuk','Navarro'
s[8],s[9],s[5],s[10]=.39,.78,.64,.40
s[0]+=.03
s[1]-=.03
s[6]+=.026
pr[6]=.84
pr[2]=.895
pr[3]=.855
s[3]+=.02
rng=np.random.default_rng(20260904)
ratios=simulate()/base
print('New/old',ratios.round(4))
print(dict(zip([women[i] for i in ids],(p*ratios**.8).round(4))))
