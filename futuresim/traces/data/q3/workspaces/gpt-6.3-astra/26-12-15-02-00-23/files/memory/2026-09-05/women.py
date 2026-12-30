"""Use the September 4 model for relative movement. Quarter and semifinal
lineups based on reported seed locations. No results inferred for late games."""
import numpy as np
names=['Sabalenka','Townsend','Noskova','Kostyuk','Pegula','Cirstea','Navarro','Kalinskaya',
       'Gauff','Jovic/Eala','Andreeva','Potapova','Rybakina','Osaka','Swiatek','Zheng','unseeded']
s=np.array([1.656,.39,.798,.78,1.144,.4,.64,.70,1.619,.43,1.028,.805,1.45,.645,1.566,.634,-.16])
pr=np.array([1,1,1,1,1,1,1,.597,.895,.891,.84,.73,.855,.673,.886,.583])
p=np.array([.199,.109,.193,.094,.162])
ids=[0,4,8,12,14]
def draw(s,pr,n=270000):
    rng=np.random.default_rng(20260905)
    players=np.where(rng.random((n,16))<pr,np.arange(16),16)
    for k in range(4):
        lo,hi=players[:,::2],players[:,1::2]
        chance=1/(1+np.exp(s[hi]-s[lo]))
        chance[(lo==8)&(hi==10)]+=.06
        players=np.where(rng.random(lo.shape)<chance,lo,hi)
    return np.bincount(players.ravel(),minlength=len(s))/n
base=draw(s,pr)
# Svitolina out. Gauff reached R4 despite some serving issues. Iga needed
# two tiebreaks. Andreeva advances and will meet Potapova instead of Anisimova.
pr[[7,8,9,10,11,14,15]]=1.
s[[7,8,9,10,11,14,15]]=[.55,1.596,.475,1.085,.508,1.518,.706]
s[0]+=.025
pr[12]=.856
s[12]=1.471
updated=draw(s,pr)
print('absolute',dict(zip(names,updated.round(4))))
print('relative',dict(zip([names[i] for i in ids],(p*(updated[ids]/base[ids])**.8).round(4))))
