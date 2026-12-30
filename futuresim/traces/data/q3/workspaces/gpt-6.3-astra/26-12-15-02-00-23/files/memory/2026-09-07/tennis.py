"""Enumerate US Open outcomes up to the September 7 snapshot cutoff.
BBC live had Khachanov serving at 3-4 in the third, sets 1-1, and Gea
up two sets to one. All probabilities of unfinished matches are estimates.
Weaker and stronger favorite scenarios include fatigue, matchup uncertainty
and the 3–0 Alcaraz lead in matches with Shelton. US answer requires no tie."""
import numpy as np
from itertools import product
from collections import Counter
order=[('Zverev','Darderi'),('Gea','Van de Zandschulp'),('Khachanov','Tien'),
       ('Blockx',),('Tiafoe',),('Michelsen',),('Shelton',),('Alcaraz',)]
americans={'Tiafoe','Michelsen','Shelton','Tien'}
def model(al,az,modifier,sh,ft,tien):
    power={'Zverev':az,'Darderi':.024,'Gea':-.179,'Van de Zandschulp':.044,
            'Khachanov':.539,'Tien':.424,'Blockx':.37,
            'Tiafoe':.859,'Michelsen':.571,'Shelton':.946,'Alcaraz':al}
    def win(a,b):
        if (a,b)==('Gea','Van de Zandschulp'):return .66
        if (a,b)==('Zverev','Darderi'):return .791+.164*(az-1.23)
        if (a,b)==('Shelton','Alcaraz'):return sh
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
    scenarios=[(.12,(1.57,1.116,1.01,.285,.545,.54)),(.54,(2.034,1.208,1.095,.203,.585,.501)),(.34,(2.256,1.34,1.133,.164,.639,.477))]
    mix(scenarios)
    for _,args in scenarios:mix([(1.,args)])
