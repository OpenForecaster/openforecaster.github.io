"""Simulate possible Sabalenka/Djokovic elimination opponents before the draw.
Lengths of short doubles matches reduce rating gaps. Ratings are priors and
availability is conditional on the headline team playing. Unknown qualifiers
are modeled with a distribution of doubles strengths.
"""
import numpy as np
rng=np.random.default_rng(20260727)
n=180000
# initial entrants, via USTA announcement reported by AP and TNT
teams=['Sabalenka and Djokovic','Rybakina and Fritz','Andreeva and Rublev',
       'Swiatek and Ruud','Bencic and Cobolli','Shnaider and Medvedev',
       'Anisimova and Tien','Eala and Auger-Aliassime','Fernandez and Tiafoe',
       'Townsend and Zverev','Ruse and Borges','Pegula and Draper','Osaka and Nishikori',
       'Errani and Vavassori','Siniakova and Patten','Stearns and Stearns']
strength=np.array([1840,1840,1810,1850,1815,1780,1775,1800,1810,1870,1825,1820,1745,1970,1970,1680])
availability=np.array([1,.95,.94,.935,.96,.93,.8,.86,.92,.89,.47,.48,.68,.982,.89,.52])
idx=np.arange(n)
def tournament(seed,scale):
    rating=strength+rng.normal(0,34,(n,16))
    entrants=rng.random((n,16))<availability
    rating=np.where(entrants,rating,rng.normal(1835,74,(n,16)))
    if seed:
        # Keep the first four combined seeds in different quarters.
        other=rng.random((n,12)).argsort(axis=1)+4
        field=np.empty((n,16),int)
        field[:,::4]=rng.random((n,4)).argsort(axis=1)
        field[:,np.arange(16)%4!=0]=other
    else:
        field=rng.random((n,16)).argsort(axis=1)
    defeat=np.zeros(n,dtype=int)
    while field.shape[1]>1:
        a,b=field[:,::2],field[:,1::2]
        p=1/(1+10**((rating[idx[:,None],b]-rating[idx[:,None],a])/scale))
        field=np.where(rng.random(p.shape)<p,a,b)
        defeat+=np.where((a==0)|(b==0),field,0).sum(axis=1)
    wins=np.bincount(defeat[entrants[idx,defeat]],minlength=16)/n
    print(seed,scale,round(float(wins[0]),4),'champion',[(teams[i],round(float(wins[i]),4))for i in np.argsort(-wins[1:])[:7]+1])
for s in (False,True):
 for scale in [420,540]:tournament(s,scale)
