"""US Open mixed doubles, Aug 22 WTA main and qualifying fields. The fourth seed is
uncertain if Shnaider gets a highly ranked partner. No draw available. R1 and QF on
Aug 25, bias toward early rounds, with a sensitivity check on the full tournament.
"""
import numpy as np
rng=np.random.default_rng(20260822)
teams=['Sabalenka and Djokovic','Pegula and Fritz','Swiatek and Ruud','Bencic and Cobolli',
       'Anisimova and Tien','Shnaider','Errani and Vavassori','Eala and Auger-Aliassime',
       'Fernandez and Tiafoe','Townsend and Zverev','Svitolina and Monfils',
       'Williams and Alcaraz','Muchova and Mensik','Navarro and Paul',
       'Siniakova and Patten','Dabrowski and Heliovaara','Stefani and Skupski','Krunic and Pavic',
       'Mladenovic and Arevalo','Routliffe and Glasspool','Andreeva and Rublev','Stearns and Harrison']
strength=np.array([1830,1860,1850,1815,1775,1790,1970,1800,1810,1870,1750,
                   1800,1850,1840,1970,1960,1930,1925,1920,1935,1810,1850])
n=64000
ix=np.arange(n)
def tournament(seed,scale):
    rating=strength+rng.normal(0,40,(n,len(teams)))
    direct=np.tile(np.arange(14),(n,1))
    qual=14+rng.random((n,8)).argsort(axis=1)
    def play(f):
        a,b=f[:,::2],f[:,1::2]
        p=1/(1+10**((rating[ix[:,None],b]-rating[ix[:,None],a])/scale))
        return np.where(rng.random(p.shape)<p,a,b)
    allteams=np.hstack([direct,play(play(qual))])
    if seed:
        # Keep the first four singles entrants apart in the first two rounds.
        if seed==2:allteams[:,[3,5]]=allteams[:,[5,3]]
        order=np.empty((n,16),int)
        order[:,0]=0
        order[:,8]=1
        order[:,[4,12]]=rng.random((n,2)).argsort(axis=1)+2
        order[:,np.arange(16)%4!=0]=rng.random((n,12)).argsort(axis=1)+4
    else:order=rng.random((n,16)).argsort(axis=1)
    f=np.take_along_axis(allteams,order,axis=1)
    results=np.zeros((4,len(teams)))
    for rnd in range(4):
        involved=(f[:,::2]==0)|(f[:,1::2]==0)
        f=play(f)
        results[rnd]=np.bincount(f[involved],minlength=len(teams))/n
    results[:,0]=0
    early=results[:2].sum(axis=0)
    full=results.sum(axis=0)
    print('seeded',seed,'rating scale',scale,'prob lose day one',round(early.sum(),3))
    return .89*early/early.sum()+.11*full/full.sum()
prob=np.mean([tournament(seed,scale) for seed in [0,1,1,1,2] for scale in [420,545]],axis=0)
print({teams[i]:round(prob[i],4) for i in np.argsort(-prob)[:12]})
