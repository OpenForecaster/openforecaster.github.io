"""US Open Wednesday. Split between form and fatigue interpretations of the Zverev match. 
Give Michelsen the same vacated quarter path as Nakashima with a lower power rating.
R16 reach estimates reflect new round, no assumption about late games still missing.
Probabilities of the title for the surviving four favorites and the six US players
adjusted relative to the prior simulation. The US comparison conditions on a unique
deepest finish. Prior weights for Michelsen are based on the US simulation after
his win, without extrapolating Nakashima's form premium. See notes for news sources.
"""
import numpy as np
rng=np.random.default_rng(20260902)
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

rng=np.random.default_rng(20260902)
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

rng=np.random.default_rng(20260902)
base,american=run(.022)
print('Prior model',dict(zip(names,base.round(4))))
print('Prior US',american.round(4))
names[10]='Michelsen'
r16[2]=0. # Jodar out in straight sets, de Minaur is through R1
r16[3]=.636
power[3]=.521
r16[8]=.76
power[8]=.676
r16[5]=.492
# Estimated probability of winning their one remaining match before fourth round
r16[12]=.848
power[12]=.84
ids=[15,0,12,6]
champ=np.array([.36,.207,.08,.07])
us=np.array([.259,.279,.205,.117,.048,.060,.032])
simulations=[]
for strain,az,michelsen,power_mich in [(.02,.847,.70,.34),(.112,.80,.642,.235),(.228,.73,.589,.139)]:
    rng=np.random.default_rng(20260902)
    r16[0]=az
    r16[10]=michelsen
    power[10]=power_mich
    new,u=mixture([(1.272,1.45-strain,0.,.666,.99),(1.772,1.33-strain,0.,.808,1.08),(2.092,1.32-strain,0.,.874,1.1)],[.13,.53,.34])
    print('Draw model',dict(sorted(zip(names,new.round(4)),key=lambda x:-x[1])[:10]))
    # Half of the prior relative tilt of Nakashima's chances inferred for Michelsen's section.
    us2=us*(u/american)**.97
    us2[2]=.50*u[2]+.50*us2[2]
    simulations.append((champ*(new[ids]/base[ids])**.94,us2/us2.sum(),new))
v,a,raw=[np.average(sel,weights=[.23,.56,.21],axis=0) for sel in zip(*simulations)]
print('Men',dict(zip([names[i] for i in ids],v.round(4))))
print('Next under model',dict(zip([names[i] for i in [3,4,8,9,10]], raw[[3,4,8,9,10]].round(4))))
print('US',dict(zip([names[i] for i in americans]+['field'],a.round(4))))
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

p=np.array([.187,.169,.180,.108,.095])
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
rng=np.random.default_rng(20260902)
# Iga straight sets, Rybakina heel appears improved, Osaka and Andreeva through.
pr[7]=.856
s[7]=1.533
pr[14]=.573
s[14]=.652
pr[6]=.704
s[6]=1.002

pr[3]=.79
s[3]=1.43
base=simulate()
results=[]
for pg,gg,ggs in [(.805,.814,1.594),(.856,.849,1.619),(.91,.88,1.641)]:
    rng=np.random.default_rng(20260902)
    pr[1]=pg
    s[1]=1.174
    pr[2]=gg
    s[2]=ggs
    # Sky Italia has Pegula facing Fernandez, which tempers her R16 chance.
    # WTOP/AP has Shnaider into R3. Keys adds strength to the Bencic section.
    pr[8]=.615
    women[15]='Bencic/Keys' 
    pr[15]=.49
    results.append(p*(simulate()/base)**.94)
print('Women',dict(zip([women[i] for i in ids],np.mean(results,axis=0).round(4))))
