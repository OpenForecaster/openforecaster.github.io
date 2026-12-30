"""US Open Sept 1. Update relative draw probabilities with reported R1 outcomes in the Tuesday snapshot. Gauff and Zverev matches unobserved, no success assumed. Dampen small changes for simulated early-round uncertainty."""
import numpy as np
rng=np.random.default_rng(20260901)
names=['Zverev','Musetti','Jodar','De Minaur','FAA','Tien','Fritz','Cobolli',
       'Medvedev','Tiafoe','Nakashima','Djokovic','Shelton','Fils','Bublik','Alcaraz','Paul','other']
power=np.array([1.37,.04,.68,.49,.59,.08,.75,.30,.54,.32,.38,.99,.83,.80,.04,1.56,.21,-.37])
# Probabilities of winning first three. Non-seeds who beat the favorite
# are assigned a lower strength but not ruled out of the remaining draw.
r16=np.array([.793,.343,.524,.536,.555,.437,.647,.451,.542,.500,.510,.633,.642,.528,.343,.701])
americans=np.array([12,6,10,9,16,5])
n=125000
def sim(al,az,nd,r16al,op):
    p=power.copy()
    p[15]=al
    p[0]=az
    p[11]=nd
    early=r16.copy()
    early[15]=r16al
    u=rng.random((n,16))
    players=np.where(u<early,np.arange(16),17)
    players[u[:,14]>paul,14]=16
    # Draw a stage for early losses. Other Americans provide competition,
    # particularly in scenarios in which top US seeds leave early.
    won=np.full((n,17),-1)
    for i in americans:
        r=rng.random(n)
        won[:,i]=np.where((players==i).any(axis=1),3,(r>.25).astype(int)+(r>.55))
    other=np.zeros(n)
    for _ in range(5):other=np.maximum(other,np.searchsorted([.42,.70,.873,.957,.989,.998,1.],rng.random(n)))
    for k in range(4):
        lo,hi=players[:,::2],players[:,1::2]
        chance=1/(1+np.exp((p[hi]-p[lo])*op))
        players=np.where(rng.random(lo.shape)<chance,lo,hi)
        for i in americans:won[:,i]+=(players==i).any(axis=1)
    champs=np.bincount(players.ravel(),minlength=len(names))/n
    w=np.column_stack([won[:,americans],other])
    best=w==w.max(axis=1,keepdims=True)
    unique=best[best.sum(axis=1)==1].mean(axis=0)

    return champs,unique

def mixture(params,weights):
    runs=[sim(*p) for p in params]
    return [np.average(a,weights=weights,axis=0) for a in zip(*runs)]
power[8]=.58
r16[8]=.631
paul=.65
# Model Djokovic's vacated section as open. Assign Tsitsipas the position
# of Fils, reducing survival and strength. Nakashima conceded three games.
names[13]='Tsitsipas'
r16[11]=0.
r16[13]=.34
power[13]=.18
r16[10]=.638
power[10]=.453
r16[12]=.723
r16[14]=.40

def run(front):
    return mixture([(1.25+front,1.45,0.,.666,.99),(1.75+front,1.33,0.,.808,1.08),(2.07+front,1.32,0.,.874,1.1)],[.13,.53,.34])
base,american=run(0)
rng=np.random.default_rng(20260901)
# Fritz won in straights, next Bellucci. Prior opponent was an 18yo wild card.
# Tiafoe won in five, Shelton survived a slow start, Auger-Aliassime through in four.
# Cobolli needed five sets, was down a break in fifth. Alcaraz denies wrist pain.
r16[6]=.706
power[6]=.79
r16[9]=.568
power[9]=.266
r16[12]=.754
power[12]=.81
r16[4]=.615
r16[7]=.473
power[7]=.26
new,u=run(.022)
print('Draw only',sorted(zip(names,new.round(4)),key=lambda x:-x[1])[:9])
champ=np.array([.356,.211,.081,.061,.041])
ids=[15,0,12,6,10]
print('ATP',dict(zip([names[i] for i in ids],(champ*(new[ids]/base[ids])**.94).round(4))))
us=np.array([.264,.255,.215,.113,.051,.066,.036])*(u/american)**.94
print('US order', [names[i] for i in americans], 'rest')
print('Starting and updated simulation',american.round(4),u.round(4))
print('US corrected',(us/us.sum()).round(4))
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

p=np.array([.196,.165,.183,.111,.080])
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
rng=np.random.default_rng(20260901)
base=simulate()
# Iga straight sets, Rybakina heel appears improved, Osaka and Andreeva through.
pr[7]=.856
s[7]=1.533
pr[14]=.573
s[14]=.652
pr[6]=.704
s[6]=1.002
probs=[]
for healthy,rate in [(.747,1.35),(.79,1.43),(.825,1.49)]:
    pr[3]=healthy
    s[3]=rate
    rng=np.random.default_rng(20260901)
    probs.append(p*(simulate()/base)**.94)
print([women[i] for i in ids],np.round(probs,4))
print('WTA',np.average(probs,axis=0,weights=[.25,.5,.25]).round(4))
