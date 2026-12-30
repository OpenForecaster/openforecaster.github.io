"""US Open men, September 4. Model the reported draw with observed
Medvedev, Paul and Alcaraz wins fixed. A mixture over favorite strengths
captures uncertainty about recovery from injury and long matches."""
import numpy as np
slots=['Zverev','Tabilo','Darderi','Sweeny','Zheng','Gea','Bergs','Van de Zandschulp',
       'Khachanov','Bonzi','Mensik','Tien','Fritz','Cerundolo','Blockx','Cobolli',
       'Medvedev','Rinderknech','Vacherot','Tiafoe','Michelsen','Merida','Etcheverry','Navone',
       'Shelton','Shapovalov','Lehecka','Tsitsipas','Bublik','Paul','Wu','Alcaraz']
skill={
 'Zverev':1.23,'Halys':-.33,'Tabilo':-.19,'Popyrin':-.045,'Darderi':-.19,'Sweeny':-.505,
 'Bu':-.46,'Zheng':-.175,'Svajda':-.28,'Gea':-.395,'Bergs':.024,'De Jong':-.304,
 'De Minaur':.56,'Van de Zandschulp':-.10,'Khachanov':.413,'Bonzi':-.23,'Buse':-.235,
 'Mensik':.216,'Tien':.178,'Monfils':-.183,'Fritz':.967,'Cerundolo':.026,'Blockx':.095,
 'Trungelliti':-.576,'Cobolli':.281,'Medvedev':.754,'Rinderknech':-.071,
 'Vacherot':.112,'Tiafoe':.368,'Michelsen':.307,'Merida':-.316,'Etcheverry':-.033,
 'Navone':-.214,'Shelton':.892,'Shapovalov':.082,'Lehecka':.285,'Tsitsipas':.177,
 'Bublik':.245,'Paul':.21,'Wu':-.335,'Alcaraz':1.872}
us=['Fritz','Shelton','Michelsen','Tiafoe','Paul','Tien','Zheng']
names=list(skill)
ix={k:i for i,k in enumerate(names)}
usa=[ix[x] for x in us]
def run(al,az,ff,modifier,seed=20260904,n=110000):
    rng=np.random.default_rng(seed)
    level=np.array(list(skill.values()))
    level[ix['Alcaraz']]=al
    level[ix['Zverev']]=az
    level[ix['Fritz']]+=ff
    entrants=np.tile([ix[t] for t in slots],(n,1))
    # H2H and stylistic matchups, exhaustion of R2 opponents and surface for round three.
    prob=np.zeros((len(names),len(names)))
    for a,b,v in [('Fritz','Cerundolo',.845+ff*.12),('Zverev','Popyrin',.828),('Zverev','Tabilo',.81),
                  ('Shelton','Shapovalov',.738),('Medvedev','Rinderknech',.768),('Tiafoe','Vacherot',.625),
                  ('Michelsen','Merida',.75),('Etcheverry','Navone',.605),('Bublik','Paul',.504),
                  ('Lehecka','Tsitsipas',.584),('Wu','Alcaraz',.075+.088*(1.88-al)),
                  ('Mensik','Tien',.516),('Khachanov','Buse',.737),('Khachanov','Bonzi',.744)]:
        prob[ix[a],ix[b]]=v
    counts=np.zeros((n,len(usa)),dtype=np.int8)
    for k in range(5):
        lo,hi=entrants[:,::2],entrants[:,1::2]
        p=1/(1+np.exp((level[hi]-level[lo])*modifier))
        if k==0:
            p=np.where(prob[lo,hi]>0,prob[lo,hi],p)
            p[:,[8,14,15]]=[1.,0.,0.]
        entrants=np.where(rng.random(p.shape)<p,lo,hi)
        for j,z in enumerate(usa):counts[:,j]+=(entrants==z).any(axis=1)
    champs=np.bincount(entrants.ravel(),minlength=len(names))/n
    best=counts==counts.max(axis=1,keepdims=True)
    solo=best[best.sum(axis=1)==1]
    return champs,solo.sum(axis=0)/n
if __name__=='__main__':
    runs=[run(*t) for t in [(1.425,.975,-.092,1.01),(1.89,1.123,.0,1.095),(2.15,1.276,.096,1.133)]]
    c,u=[np.average(a,weights=[.15,.53,.32],axis=0) for a in zip(*runs)]
    for el in [c,*(r[0] for r in runs)]:print('Champions',dict(sorted(zip(names,el.round(4)),key=lambda t:-t[1])[:8]))
    print('US',u.sum(),dict(zip(us,(u/u.sum()).round(4))))
