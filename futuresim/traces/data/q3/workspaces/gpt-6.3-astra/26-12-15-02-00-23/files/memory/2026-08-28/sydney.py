# 28 August. Canadian Running on Lemma injury history and only 2026 start DNF,
# Cheptai 2nd-fastest confirmed and Gebrhiwet debut. Peer performances suggest upside.
# Jepchirchir no race since Valencia, mix in fitness uncertainty.
# Prior from Aug 27 Runner’s World and AAP. Simbu has arrived, Kiros was
# less than a minute behind 2:02:47 in Boston. Use 238 sec as a conservative
# mark, allowing for the non-record-eligible Boston course. No time forecast.
"""Sydney elite entries. Organizer announcement (searches 20,41), A Mile A Minute (41b)
and Running Week. Use partially pooled PB estimates in seconds over two hours,
then apply estimated offsets for recent form, course experience, fitness and class.
The score is only a ranking variable, not a time prediction. Debut and field depth
assumptions vary considerably, so test several scales and availability scenarios.
"""
import numpy as np
rng=np.random.default_rng(20260828)
men=[('Simbu',167,-74,.967),('Lemma',108,66,.787),('Kiplagat',175,13,.85),
     ('Ngetich',193,-13,.89),('Gebrhiwet',179,-24,.876),('Kiros',238,-61,.947),
     ('Gobena',301,-40,.88),('Ramakongoana',258,-42,.9),('Wolde',228,12,.84),
     ('Gebresilase',242,6,.86)]
women=[('Jepchirchir',883,-31,.929),('Cheptai',1071,-32,.927),('Shauri',1083,-24,.931),
       ('Aga',1089,-34,.898),('Chesang',1106,-34,.9),('Cheruiyot',1111,41,.79),
       ('Demise',1114,26,.84),('Hailu',1149,-31,.89),('Chelimo',1173,3,.87),
       ('Tele',1190,1,.87),('Abebaayahau',1190,2,.84)]
for race,depth in [(men,[285]*5+[332]*5+[424]*6),(women,[1112,1118,1130,1150,1180]+[1215]*4+[1280]*5)]:
    runners=race+[('group',d,15,.84) for d in depth]
    names,marks,form,prob=zip(*runners)
    idx=list(names).index('Gebrhiwet') if race is men else 0
    mix=0
    for shrinkage,sd,wt in [(.42,84,.25),(.56,99,.5),(.69,118,.25)]:
        size=(95000,len(names))
        perf=shrinkage*np.array(marks)+np.array(form)+rng.normal(0,sd,size)
        if race is men:
            perf[:,idx]+=rng.normal(0,49,len(perf))
            perf[:,idx]+=rng.choice([0,105],len(perf),p=[.75,.25])
        else:
            perf[:,0]+=rng.choice([0,95],len(perf),p=[.75,.25])
        perf+=rng.exponential(.59*sd,size)
        perf[rng.random(size)>prob]=1e6
        pr=np.bincount(perf.argmin(axis=1),minlength=len(names))[:len(race)]/size[0]
        mix=mix+wt*pr
        print(shrinkage,sd,pr.round(3))
    print(sorted(zip(names,mix.round(4)),key=lambda x:-x[1]))
