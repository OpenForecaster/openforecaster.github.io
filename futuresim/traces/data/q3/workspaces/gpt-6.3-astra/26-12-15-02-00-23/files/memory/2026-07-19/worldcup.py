"""Knockout stage win probabilities. Strengths are subjective estimates informed by pre-knockout and June 28 Opta forecasts and match results. Use the official bracket for all rounds. Enter completed match winners in worldcup_results.json."""
import numpy as np
from pathlib import Path
import json
ratings={
'France':2135,'Spain':2149,'Argentina':2081,'England':2105,'Brazil':2046,'Germany':2010,
'Portugal':2027,'Netherlands':2023,'Colombia':1983,'Norway':2001,'Japan':1933,'Switzerland':1945,
'Morocco':1956,'Mexico':1948,'United States':1935,'Belgium':1948,'Uruguay':1888,'Croatia':1894,
'Canada':1848,'Ivory Coast':1848,'Sweden':1831,'Austria':1858,'Paraguay':1854,'Ecuador':1900,
'Australia':1804,'Algeria':1791,'Egypt':1802,'Ghana':1774,'Iran':1790,'DR Congo':1751,
'Cape Verde':1768,'Saudi Arabia':1704,'South Africa':1700,'New Zealand':1635,
'Bosnia and Herzegovina':1755,'Scotland':1770,'South Korea':1770,'Senegal':1840}
r32=[["South Africa", "Canada"], ["Germany", "Paraguay"], ["Netherlands", "Morocco"], ["Brazil", "Japan"], ["France", "Sweden"], ["Ivory Coast", "Norway"], ["Mexico", "Ecuador"], ["England", "DR Congo"], ["United States", "Bosnia and Herzegovina"], ["Belgium", "Senegal"], ["Portugal", "Croatia"], ["Spain", "Austria"], ["Switzerland", "Algeria"], ["Argentina", "Cape Verde"], ["Colombia", "Ghana"], ["Australia", "Egypt"]]
knock={89:(74,77),90:(73,75),91:(76,78),92:(79,80),93:(83,84),94:(81,82),95:(86,88),96:(85,87),97:(89,90),98:(93,94),99:(91,92),100:(95,96),101:(97,98),102:(99,100),103:(-101,-102),104:(101,102)}
markets={97:'199448',100:'457239',101:'935518',102:'439898',103:'592683',104:'241292'}
def simulate(N=150000,scale=436,seed=625,locks=None,form=33,raw=False):
    rng=np.random.default_rng(seed)
    names=sum(r32,[])
    assert len(set(names))==len(names)==32
    idx={n:i for i,n in enumerate(names)}
    skill=np.array([ratings[n] for n in names])+rng.normal(0,form,(N,len(names))).astype('f')
    ix=np.arange(N)
    p=Path(__file__).with_name('worldcup_results.json')
    if locks is None: locks=json.loads(p.read_text()) if p.exists() else {}
    assert all(73<=int(j)<=104 for j in locks)
    res={}
    def match(j,a,b):
        if str(j) in locks:
            win=a==idx[locks[str(j)]]
            assert ((a==idx[locks[str(j)]])|(b==idx[locks[str(j)]])).all()
        else:
            d=skill[ix,a]-skill[ix,b]
            if j==97: d+=16   # FanDuel and Circa ~77%, Opta 73.9% to advance
            if j==98: d+=8    # Spain sportsbook 73.6%, Opta 69.5%
            if j==99: d-=43   # England 65% FanDuel, 62.3% Opta
            if j==100: d+=22   # Argentina 70% DraftKings, 72% Circa, 69% Opta
            if j==103: d+=116  # FanDuel 65%, Opta 50.7% in 90 min + roughly half of 23.7% draws
            if j==104: d-=1    # FanDuel ~58%, Opta 59.6% Spain
            win=rng.random(N)<1/(1+10**(-d/(scale if j!=103 else scale*1.35)))
        res[j]=np.where(win,a,b)
        res[-j]=np.where(win,b,a)
    for j,(a,b) in enumerate(r32,73):
        match(j,np.full(N,idx[a]),np.full(N,idx[b]))
    for j,(a,b) in knock.items():match(j,res[a],res[b])
    if raw:return names,res
    return {j:{names[i]:round(float(f[i]),5) for i in np.argsort(-f) if f[i]} for j,z in res.items() if j>0 for f in [np.bincount(z,minlength=len(names))/N]}
if __name__=='__main__':
    p=Path(__file__).with_name('worldcup_results.json')
    for j,out in simulate(locks=json.loads(p.read_text()) if p.exists() else {}).items():
        if j>=97:print(j,markets.get(j),list(out.items())[:10])
