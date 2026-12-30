"""US Open, September 5. All R3 outcomes on the bottom half are known.
Top half modeled where results unavailable. H2H and form adjustments
for the next matches. Use multiple public-information strength scenarios.
The market requires a unique best US finish, so reweight on that event."""
import numpy as np
from itertools import chain
# First player's probability to win this R3 match, conditional on results so far.
draw=[('Zverev','Tabilo',.81),('Darderi','Sweeny',1),
      ('Zheng','Gea',.356),('Bergs','Van de Zandschulp',.526),
      ('Khachanov','Bonzi',1),('Mensik','Tien',.486),
      ('Fritz','Cerundolo',0),('Blockx','Cobolli',1),
      ('Medvedev','Rinderknech',1),('Vacherot','Tiafoe',0),
      ('Michelsen','Merida',1),('Etcheverry','Navone',1),
      ('Shelton','Shapovalov',1),('Lehecka','Tsitsipas',0),
      ('Bublik','Paul',0),('Wu','Alcaraz',0)]
names=list(chain.from_iterable((a,b) for a,b,p in draw))
ix={k:i for i,k in enumerate(names)}
us=['Shelton','Michelsen','Tiafoe','Paul','Tien','Zheng']
usa=[ix[s] for s in us]
base={'Tabilo':-.19,'Darderi':-.06,'Gea':-.36,'Zheng':-.175,'Bergs':.024,'Van de Zandschulp':-.08,
      'Khachanov':.539,'Mensik':.228,'Tien':.254,'Cerundolo':.112,'Blockx':.239,
      'Medvedev':.842,'Tiafoe':.488,'Michelsen':.359,'Etcheverry':.024,'Shelton':.796,
      'Tsitsipas':.388,'Paul':.214}
def run(al,az,modifier,med,sh,mi,n=140000,seed=20260905):
    rng=np.random.default_rng(seed)
    strength=dict(base,Alcaraz=al,Zverev=az)
    vals=np.array([strength.get(t,-5.) for t in names])
    prob=np.array([v for a,b,v in draw])
    prob[0]+= (az-1.11)*.18
    entrants=2*np.arange(16)[None,:]+(rng.random((n,len(draw)))>=prob)
    counts=np.zeros((n,len(us)),dtype=np.int8)
    for k in range(4):
        lo,hi=entrants[:,::2],entrants[:,1::2]
        p=1/(1+np.exp((vals[hi]-vals[lo])*modifier))
        if k==0:
            # Fatigue for Cerundolo after two consecutive five-setters.
            p[:,3]=.429
            # 6–1 Medvedev vs Tiafoe. Shelton drops a set in each round.
            p[:,4:7]=[med,mi,sh]
            p[:,7]=.132-.095*(al-1.89)
        entrants=np.where(rng.random(p.shape)<p,lo,hi)
        for j,z in enumerate(usa):counts[:,j]+=(entrants==z).any(axis=1)
    # At least one American reached the last 16. If no one advances beyond,
    # four or more are tied and no unique best finisher is identified.
    champs=np.bincount(entrants.ravel(),minlength=len(names))/n
    best=counts==counts.max(axis=1,keepdims=True)
    solo=best[best.sum(axis=1)==1]
    return champs,solo.sum(axis=0)/n
if __name__=='__main__':
    runs=[run(*t) for t in [(1.425,.975,1.01,.611,.556,.554),(1.89,1.123,1.095,.668,.611,.606),(2.15,1.276,1.133,.73,.664,.667)]]
    c,u=[np.average(a,weights=[.15,.53,.32],axis=0) for a in zip(*runs)]
    for el in [c,*(r[0] for r in runs)]:print('Champions',dict(sorted(zip(names,el.round(4)),key=lambda t:-t[1])[:9]))
    for el in [u,*(r[1] for r in runs)]:print('US',round(el.sum(),4),dict(zip(us,(el/el.sum()).round(4))))
