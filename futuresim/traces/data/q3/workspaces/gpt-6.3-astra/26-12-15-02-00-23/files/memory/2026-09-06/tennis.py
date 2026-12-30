"""New York as of Sunday, September 6. Confirmed outcomes in R4 and
the published schedule from BBC, Reuters, Tennis Majors & Bleacher Report.
Run exact bracket paths for the men's draw, tracking US finish as well
as champion probabilities. Elo-style latent strength plus match adjustments."""
import numpy as np
from itertools import product
from collections import Counter
# Next matches or confirmed quarterfinalists
order=[('Zverev','Darderi'),('Gea','Van de Zandschulp'),('Khachanov','Tien'),
       ('Cerundolo','Blockx'), ('Tiafoe',),('Michelsen',),('Shelton','Tsitsipas'), ('Alcaraz',)]
americans={'Tiafoe','Michelsen','Shelton','Tien'}
def model(al,az,modifier,sh,ft,tien):
    power={'Zverev':az,'Darderi':-.02,'Gea':-.305,'Van de Zandschulp':.044,
            'Khachanov':.539,'Tien':.389,'Cerundolo':.112,'Blockx':.239,
            'Tiafoe':.827,'Michelsen':.571,'Shelton':.796,'Tsitsipas':.388,'Alcaraz':al}
    def win(a,b):
        if (a,b)==('Cerundolo','Blockx'):return .429
        if (a,b)==('Shelton','Tsitsipas'):return sh
        if (a,b)==('Tiafoe','Michelsen'):return ft
        if (a,b)==('Khachanov','Tien'):return 1-tien
        return 1/(1+np.exp((power[b]-power[a])*modifier))
    def advance(matches):
        choices=[]
        for pair in matches:
            if len(pair)==1:choices.append([(pair[0],1.)])
            else:
                a,b=pair
                p=win(a,b)
                choices.append([(a,p),(b,1-p)])
        for path in product(*choices):
            yield tuple(k[0] for k in path),np.prod([k[1] for k in path])
    def play(seq,prob,last):
        if len(seq)==1:
            champ[seq[0]]+=prob
            if len(last)==1:solo[next(iter(last))]+=prob
            return
        for seq2,p in advance(zip(seq[::2],seq[1::2])):
            play(seq2,prob*p,americans.intersection(seq2) or last)
    solo,champ=Counter(),Counter()
    for seq,p in advance(order):
        play(seq,p,americans.intersection(seq))
    assert abs(sum(champ.values())-1)<1e-10
    return champ,solo
def mix(path):
    c=Counter()
    us=Counter()
    for weight,args in path:
        h,s=model(*args)
        for k,v in h.items():c[k]+=v*weight
        for k,v in s.items():us[k]+=v*weight
    p=sum(us.values())
    print('Champions',[(k,round(v,4)) for k,v in c.most_common(9)])
    print('P(unique)',round(p,4),'US excluding ties',[(k,round(v/p,4)) for k,v in us.most_common()])
if __name__=='__main__':
    scenarios=[(.12,(1.57,1.116,1.01,.555,.516,.522)),(.54,(2.034,1.208,1.095,.611,.574,.467)),(.34,(2.256,1.34,1.133,.664,.635,.435))]
    mix(scenarios)
    for _,args in scenarios:mix([(1.,args)])
