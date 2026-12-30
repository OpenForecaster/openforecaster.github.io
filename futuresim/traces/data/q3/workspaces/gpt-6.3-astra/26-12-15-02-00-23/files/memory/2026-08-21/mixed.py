"""US Open mixed doubles Aug 21 sensitivity to Rybakina heel injury. Aug 17 entries via AP and USTA in World Tennis Magazine.
Six by singles rank, eight invited and two qualifiers. Sample availability, wildcard priorities,
short-set strengths, possible seed protection and draw. Date gives more weight to first two rounds.
"""
import numpy as np
rng=np.random.default_rng(20260821)
teams=['Sabalenka and Djokovic','Rybakina and Fritz','Shnaider and Medvedev','Swiatek and Ruud',
       'Bencic and Cobolli','Anisimova and Tien','Muchova and Mensik','Eala and Auger-Aliassime',
       'Andreeva and Rublev','Kalinskaya and Musetti','Navarro and Paul','Fernandez and Tiafoe',
       'Sakkari and Khachanov','Boulter and De Minaur','Townsend and Zverev','Maria and Vacherot',
       'Ruse and Borges','Pegula and Draper','Svitolina and Monfils','Osaka and Nishikori',
       'Brantmeier and Zheng','Williams and Bublik','Errani and Vavassori','Siniakova and Patten',
       'Ostapenko and Arevalo','Dabrowski and Heliovaara','Schuurs and Cash','McNally and Cash','Stearns and Stearns']
strength=np.array([1830,1840,1780,1850,1815,1775,1850,1800,1810,1795,1840,1810,1805,1790,1870,1740,1825,1820,1750,1745,1800,1745,1970,1970,1930,1960,1910,1860,1680])
availability=np.array([1,.94,.9,.72,.95,.94,.91,.92,.92,.91,.96,.93,.87,.91,.90,.88,.40,.23,.92,.89,.98,.92,.99,.97,.94,.97,.97,.96,.95])
invitation=np.array([1,1,1,1,1,1,2.1,2.5,2.7,.6,3.8,4.0,.4,2.1,5.6,.1,.2,3.6,4.3,4.5,.9,6.2,15,3.9,.75,.9,.2,.4,1.3])
teams+=['Stefani and Skupski','Krunic and Pavic','Routliffe and Glasspool']
strength=np.r_[strength,[1930,1925,1935]]
availability=np.r_[availability,[.96,.97,.97]]
invitation=np.r_[invitation,[.01,.01,.01]]
locked=np.array([0,1,2,3,4,5,22,7,11,14,18])
qdir=np.array([23,25,29,30,24,31])
n=64000
idx=np.arange(n)
def tournament(seed,scale):
    rating=strength+rng.normal(0,35,(n,len(teams)))
    active=rng.random(rating.shape)<availability
    active[:,locked]=False
    active[:,qdir]=False
    direct=np.tile(locked,(n,1))
    wc=(rng.exponential(size=rating.shape)/invitation+1.e5*(~active)).argsort(axis=1)[:,:3]
    active[idx[:,None],wc]=False
    qw=(rng.exponential(size=rating.shape)+1.e5*(~active)).argsort(axis=1)[:,:2]
    qual=np.hstack([np.tile(qdir,(n,1)),qw])
    qual=np.take_along_axis(qual,rng.random(qual.shape).argsort(axis=1),axis=1)
    def play(f):
        a,b=f[:,::2],f[:,1::2]
        p=1/(1+10**((rating[idx[:,None],b]-rating[idx[:,None],a])/scale))
        return np.where(rng.random(p.shape)<p,a,b)
    allteams=np.hstack([direct,wc,play(play(qual))])
    if seed:
        # Assume Sabalenka/Djokovic and the second seeded team start in opposite halves.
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
def forecast():
 return np.mean([tournament(seed,scale) for seed in [False,True,True] for scale in [420,545]],axis=0)
def top(prob):
 print({teams[i]:round(prob[i],4) for i in np.argsort(-prob)[:9]})
standard=forecast()
# If a withdrawal forces a replacement, take next singles pair for the sixth slot.
availability[1]=0
locked=np.array([0,2,3,4,5,6,22,7,11,14,18])
replacement=forecast()
# Sensitivity to probability of the withdrawal before seeding, which can move the #5 seed up.
for frac in [0,.5,1.]:
 top((1-frac)*standard+frac*replacement)
