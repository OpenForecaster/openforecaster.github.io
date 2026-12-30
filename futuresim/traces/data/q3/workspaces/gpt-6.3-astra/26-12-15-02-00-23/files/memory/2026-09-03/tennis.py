"""US Open bracket as reported through Sep 3 in the daily snapshot.
Order and first results from Tennis Majors plus later results from Reuters and 
Bleacher Report. Explicit third-round matchups and a mix of possible winners 
of outstanding second rounds. Higher ratings indicate greater win probability.
Quoted match chances here are modeling choices. Preserve uncertainty over wrist 
recovery, favorite strength, and early performances, using best-of-five ratings.
"""
import numpy as np
rng=np.random.default_rng(20260903)
# R2 pair if no result known, modeled advance likelihood of the first participant.
# The Friday half is complete. Alphabetical names used only as lookup keys.
slots=[
 [('Zverev',.914),('Halys',.086)],[('Tabilo',.485),('Popyrin',.515)],
 'Darderi','Sweeny',
 [('Bu',.53),('Zheng',.47)],[('Svajda',.61),('Gea',.39)],
 [('Bergs',.62),('De Jong',.38)],[('De Minaur',.835),('Van de Zandschulp',.165)],
 'Khachanov',[('Bonzi',.49),('Buse',.51)],
 'Mensik',[('Tien',.74),('Monfils',.26)],
 'Fritz','Cerundolo',[('Blockx',.68),('Trungelliti',.32)],'Cobolli',
 'Medvedev','Rinderknech','Vacherot','Tiafoe','Michelsen','Merida','Etcheverry','Navone',
 'Shelton','Shapovalov','Lehecka','Tsitsipas','Bublik','Paul','Wu','Alcaraz']
skill={
 'Zverev':1.23,'Halys':-.33,'Tabilo':-.19,'Popyrin':-.045,'Darderi':-.19,'Sweeny':-.505,
 'Bu':-.46,'Zheng':-.508,'Svajda':-.28,'Gea':-.55,'Bergs':.024,'De Jong':-.304,
 'De Minaur':.56,'Van de Zandschulp':-.33,'Khachanov':.413,'Bonzi':-.23,'Buse':-.235,
 'Mensik':.216,'Tien':.125,'Monfils':-.183,'Fritz':.967,'Cerundolo':.026,'Blockx':.095,
 'Trungelliti':-.576,'Cobolli':.281,'Medvedev':.685,'Rinderknech':-.071,
 'Vacherot':.112,'Tiafoe':.368,'Michelsen':.307,'Merida':-.316,'Etcheverry':-.033,
 'Navone':-.214,'Shelton':.892,'Shapovalov':.082,'Lehecka':.285,'Tsitsipas':.177,
 'Bublik':.245,'Paul':.233,'Wu':-.335,'Alcaraz':1.872}
us=['Fritz','Shelton','Michelsen','Tiafoe','Paul','Tien','Svajda','Zheng']
names=list(skill)
ix={k:i for i,k in enumerate(names)}
usa=[ix[x] for x in us]
def run(al,az,ff,modifier,seed=20260903,n=110000):
    rng=np.random.default_rng(seed)
    level=np.array(list(skill.values()))
    level[ix['Alcaraz']]=al
    level[ix['Zverev']]=az
    level[ix['Fritz']]+=ff
    entrants=np.column_stack([np.full(n,ix[t]) if isinstance(t,str) else np.where(rng.random(n)<t[0][1],ix[t[0][0]],ix[t[1][0]]) for t in slots])
    # H2H and stylistic matchups, exhaustion of R2 opponents and surface for round three.
    prob=np.zeros((len(names),len(names)))
    for a,b,v in [('Fritz','Cerundolo',.845+ff*.12),('Zverev','Popyrin',.828),('Zverev','Tabilo',.864),
                  ('Shelton','Shapovalov',.738),('Medvedev','Rinderknech',.768),('Tiafoe','Vacherot',.625),
                  ('Michelsen','Merida',.75),('Etcheverry','Navone',.605),('Bublik','Paul',.504),
                  ('Lehecka','Tsitsipas',.584),('Wu','Alcaraz',.075+.088*(1.88-al)),
                  ('Mensik','Tien',.55),('Khachanov','Buse',.737),('Khachanov','Bonzi',.744)]:
        prob[ix[a],ix[b]]=v
    counts=np.zeros((n,len(usa)),dtype=np.int8)
    for k in range(5):
        lo,hi=entrants[:,::2],entrants[:,1::2]
        p=1/(1+np.exp((level[hi]-level[lo])*modifier))
        if k==0:p=np.where(prob[lo,hi]>0,prob[lo,hi],p)
        entrants=np.where(rng.random(p.shape)<p,lo,hi)
        for j,z in enumerate(usa):counts[:,j]+=(entrants==z).any(axis=1)
    champs=np.bincount(entrants.ravel(),minlength=len(names))/n
    best=counts==counts.max(axis=1,keepdims=True)
    solo=best[best.sum(axis=1)==1]
    return champs,solo.sum(axis=0)/n
if __name__=='__main__':
    runs=[run(*t) for t in [(1.37,1.12,-.092,1.01),(1.834,1.243,.0,1.095),(2.103,1.36,.096,1.133)]]
    c,u=[np.average(a,weights=[.15,.53,.32],axis=0) for a in zip(*runs)]
    for el in [c,*(r[0] for r in runs)]:print('Champions',dict(sorted(zip(names,el.round(4)),key=lambda t:-t[1])[:8]))
    print('US',u.sum(),dict(zip(us,(u/u.sum()).round(4))))
