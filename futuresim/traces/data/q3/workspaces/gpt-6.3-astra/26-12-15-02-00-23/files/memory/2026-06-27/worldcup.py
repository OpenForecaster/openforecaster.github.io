"""Simulate World Cup knockout bracket using team strengths, June 27 group scenarios and optional future fixture locks.
Team ratings are subjective Elo-like estimates informed by Opta pre-knockout probabilities and tournament form.
Group draws for unfinished pools are approximate. Until confirmed, third seeds are modeled by a mixture of strengths.
"""
import numpy as np
from pathlib import Path
import json
ratings={
'France':2125,'Spain':2110,'Argentina':2110,'England':2072,'Brazil':2044,'Germany':2024,
'Portugal':2050,'Netherlands':2023,'Colombia':1983,'Norway':1952,'Japan':1933,'Switzerland':1914,
'Morocco':1922,'Mexico':1928,'United States':1919,'Belgium':1918,'Uruguay':1888,'Croatia':1894,
'Canada':1848,'Ivory Coast':1848,'Sweden':1831,'Austria':1858,'Paraguay':1840,'Ecuador':1900,
'Australia':1804,'Algeria':1791,'Egypt':1811,'Ghana':1774,'Iran':1790,'DR Congo':1751,
'Cape Verde':1743,'Saudi Arabia':1704,'South Africa':1700,'New Zealand':1635,
'Bosnia and Herzegovina':1755,'Scotland':1770,'South Korea':1770,'Senegal':1840}
# Entries are ordered doubles (group winner, runner-up) with subjective probabilities.
groups={
'A':[(1,'Mexico','South Africa')],'B':[(1,'Switzerland','Canada')],'C':[(1,'Brazil','Morocco')],
'D':[(1,'United States','Australia')],
'E':[(1,'Germany','Ivory Coast')],
'F':[(1,'Netherlands','Japan')],
'G':[(1,'Belgium','Egypt')],
'H':[(1,'Spain','Cape Verde')],
'I':[(1,'France','Norway')],
'J':[(.631,'Argentina','Austria'),(.369,'Argentina','Algeria')],
'K':[(.413,'Portugal','Colombia'),(.537,'Colombia','Portugal'),(.050,'Colombia','DR Congo')],
'L':[(1,'England','Croatia')]}
r32=['A2 B2','E1 3','F1 C2','C1 F2','I1 3','E2 I2','A1 3','L1 3','D1 3','G1 3','K2 L2','H1 J2','B1 3','J1 H2','K1 3','D2 G2']
knock={89:(74,77),90:(73,75),91:(76,78),92:(79,80),93:(83,84),94:(81,82),95:(86,88),96:(85,87),97:(89,90),98:(93,94),99:(91,92),100:(95,96),101:(97,98),102:(99,100),103:(-101,-102),104:(101,102)}
markets={97:'199448',100:'457239',101:'935518',102:'439898',103:'592683',104:'241292'}
def simulate(N=150000,scale=436,seed=625,locks=None,form=33,raw=False):
    rng=np.random.default_rng(seed)
    names=list(ratings)
    # Each uncertain third seed appears only once. Index by match to allow fixed results later.
    names.extend(['third'+str(i) for i in range(73,89) if ' 3' in r32[i-73]])
    idx={n:i for i,n in enumerate(names)}
    v=np.array(list(ratings.values())+[1800]*(len(names)-len(ratings)))
    skill=v+rng.normal(0,form,(N,len(names))).astype('f')
    skill[:,len(ratings):]+=rng.normal(0,54,(N,len(names)-len(ratings)))
    ix=np.arange(N)
    draw={}
    for g,s in groups.items():
        w=rng.choice(len(s),N,p=[t[0] for t in s])
        for i in [1,2]:draw[g+str(i)]=np.array([idx[x[i]] for x in s])[w]
    if locks is None:
        p=Path(__file__).with_name('worldcup_results.json')
        locks=json.loads(p.read_text()) if p.exists() else {}
    # On June 27, group L has ended and J and K are unfinished. Estimate the three
    # remaining third-place assignments, pending publication of the final bracket.
    slots={}
    if any('teams'+str(j) not in locks for j in [80,82,85]):
        jdraw=(draw['J2']==idx['Austria']) & (rng.random(N)<.42)
        kswap=draw['K2']==idx['DR Congo']
        kthird=kswap | (rng.random(N)<.545)
        slots[80]=np.where(kthird,np.where(kswap,idx['Portugal'],idx['DR Congo']),idx['Senegal'])
        slots[82]=np.where(kthird,idx['Senegal'],np.where(jdraw,idx['Algeria'],idx['South Korea']))
        slots[85]=np.where(kthird & jdraw,idx['Algeria'],idx['Iran'])
    res={}
    def match(j,a,b):
        if str(j) in locks:
            win=a==idx[locks[str(j)]]
            assert ((a==idx[locks[str(j)]])|(b==idx[locks[str(j)]])).all()
        else:
            d=skill[ix,a]-skill[ix,b]
            win=rng.random(N)<1/(1+10**(-d/(scale if j!=103 else scale*1.35)))
        res[j]=np.where(win,a,b)
        res[-j]=np.where(win,b,a)
    for j,k in enumerate(r32,73):
        pair=locks.get('teams'+str(j),k.split())
        def slot(s):
            if s=='3' and j in slots:return slots[j]
            if s=='3':return np.full(N,idx['third'+str(j)])
            if s in idx:return np.full(N,idx[s])
            return draw[s]
        match(j,*map(slot,pair))
    for j,(a,b) in knock.items():match(j,res[a],res[b])
    if raw:return names,res
    return {j:{names[i]:round(float(f[i]),5) for i in np.argsort(-f) if f[i] and not names[i].startswith('third')} for j,z in res.items() if j>0 for f in [np.bincount(z,minlength=len(names))/N]}
if __name__=='__main__':
    p=Path(__file__).with_name('worldcup_results.json')
    for j,out in simulate(locks=json.loads(p.read_text()) if p.exists() else {}).items():
        if j>=97:print(j,markets.get(j),list(out.items())[:10])
