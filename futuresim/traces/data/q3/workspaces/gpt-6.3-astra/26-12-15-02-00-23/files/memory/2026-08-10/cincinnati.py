"""ATP Cincinnati provisional 96 draw, before Aug 12 ceremony. ESPN and Tennis24 on top 32.
Judgmental hard-court ratings, with plausible unseeded strength tiers for qualifiers and alternates.
R2, R3 opponent-loss results are conditional on defeat in the given round.
"""
import numpy as np
rng=np.random.default_rng(20260810)
seeds=['Zverev','Auger-Aliassime','Djokovic','Medvedev','de Minaur','Fritz','Cobolli','Shelton','Lehecka','Musetti','Ruud','Jodar','Rublev','Mensik','Vacherot','Tien','Tiafoe','Paul','Darderi','Cerundolo','Fils','Tabilo','Fonseca','Humbert','Rinderknech','Etcheverry','Nakashima','Blockx','Buse','Bergs','Arnaldi','Norrie']
seed_ratings=[2124,2029,2079,2044,2036,2051,1950,2061,1985,1978,1945,1995,1956,1998,1926,1984,1959,1979,1879,1910,1999,1903,1964,1939,1920,1852,1954,1912,1820,1903,1866,1927]
nonseeds={'Draper':1960,'Shapovalov':1903,'Michelsen':1915,'Griekspoor':1906,'Berrettini':1895,'Hurkacz':1890,'Fery':1897,'Tsitsipas':1855,'Moutet':1875,'Machac':1904,'Struff':1853,'Borges':1849,'Atmane':1877,'Mannarino':1854,'Shang':1880,'Dimitrov':1868,'Medjedovic':1872,'Kecmanovic':1849,'van de Zandschulp':1847,'Collignon':1860}
names=seeds+list(nonseeds)+[str(x) for x in range(64-len(nonseeds))]
ratings=np.r_[seed_ratings,list(nonseeds.values()),np.linspace(1838,1710,64-len(nonseeds))]
def run(scale=410,n=28000):
    ix=np.arange(n)[:,None]
    strength=ratings[None,:]+rng.normal(0,39,(n,96))
    strength[:,1]-=rng.binomial(1,.27,n)*92 # Auger-Aliassime pulled out in Canada
    strength[:,2]-=rng.binomial(1,.22,n)*70 # first hard tournament since Indian Wells
    def rand(lo,hi):return rng.random((n,hi-lo)).argsort(axis=1)+lo
    # seeds 1-4 distributed by quarters, 1 & 2 in opposite halves
    order=np.zeros((n,32),int)
    order[:,[8,24]]=rand(2,4)
    order[:,16]=1
    order[:,4::8]=rand(4,8)
    order[:,2::8]=rand(12,16)
    order[:,6::8]=rand(8,12)
    order[:,1::4]=rand(24,32)
    order[:,3::4]=rand(16,24)
    def play(a,b,r):
        prob=1/(1+10**((strength[ix,b]-strength[ix,a])/scale))
        win=rng.random(prob.shape)<prob
        good,bad=np.where(win,a,b),np.where(win,b,a)
        if r in [2,3]:
            foe=good[bad==(2 if r==2 else 3)]
            p=np.bincount(foe,minlength=96)/len(foe)
            print('Round',r,'rate',round(len(foe)/n,3),[(names[i],round(p[i],3)) for i in np.argsort(-p)[:7]])
        return good
    pool=rand(32,96)
    rnd=play(order,play(pool[:,::2],pool[:,1::2],1),2)
    for rr in range(3,8):rnd=play(rnd[:,::2],rnd[:,1::2],rr)
    p=np.bincount(rnd.ravel(),minlength=96)/n
    print('scale',scale,[(names[i],round(p[i],4)) for i in np.argsort(-p)[:10]])
for k in [390,420,450]:run(k)
