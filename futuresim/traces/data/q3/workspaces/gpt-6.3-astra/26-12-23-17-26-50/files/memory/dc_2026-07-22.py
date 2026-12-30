"""Approximate Washington DC championship chances before the July 24/25 draws.
Assumed current hard-court strengths on Elo scale. Entries and withdrawals per
July 20-22 Tennis365 and official event page. Qualifier strengths are estimates.
"""
import numpy as np
rng=np.random.default_rng(20260722)
men={'Ben Shelton':2084,'Alex de Minaur':2071,'Taylor Fritz':2066,'Lorenzo Musetti':1960,'Learner Tien':1984,'Jakub Mensik':1960,'Frances Tiafoe':1969,'Arthur Fils':1982,'Tommy Paul':1993,'Humbert':1938,'Nakashima':1928,'Jodar':1886,'Rinderknech':1889,'Etcheverry':1845,'Tabilo':1856,'Arnaldi':1865,'Bergs':1897,'Mannarino':1845,'Majchrzak':1850,'Michelsen':1910,'Griekspoor':1920,'Quinn':1895,'Atmane':1881,'Tsitsipas':1854,'Jack Draper':1964,'Nishikori':1705,'Q1':1888,'Q2':1850,'Q3':1820,'Q4':1820,'Q5':1810,'Q6':1790}
women={'Jessica Pegula':2102,'Elina Svitolina':2025,'Naomi Osaka':2074,'Diana Shnaider':1958,'Anna Kalinskaya':1944,'Madison Keys':2028,'Leylah Fernandez':1966,'Emma Navarro':1949,'Clara Tauson':1934,'Anastasia Potapova':1928,'Ann Li':1887,'Wang Xinyu':1900,'Alexandra Eala':1916,'Cristina Bucsa':1865,'Janice Tjen':1886,'Liudmila Samsonova':1967,'Magdalena Frech':1864,'Sara Bejlek':1820,'Elisabetta Cocciaretto':1847,'Sofia Kenin':1840,'Zheng Qinwen':1978,'Venus Williams':1570,'Katie Boulter':1875,'Magda Linette':1843,'Q1':1850,'Q2':1820,'Q3':1800,'Q4':1810}
def title(field,byes,scale=400,n=80000):
    rating=np.array([*field.values()]+[-10000])
    slots=np.zeros((n,32),dtype=int)
    slots[:,[0,31]]=[0,1]
    slots[:,[15,16]]=rng.permuted(np.tile([2,3],(n,1)),axis=1)
    slots[:,[7,8,23,24]]=rng.permuted(np.tile([4,5,6,7],(n,1)),axis=1)
    if byes: slots[:,[1,30,14,17]]=len(field)
    free=sorted(set(range(32))-{0,31,15,16,7,8,23,24}-({1,30,14,17} if byes else set()))
    slots[:,free]=rng.permuted(np.tile(np.arange(8,len(field)),(n,1)),axis=1)
    assert np.all(np.sort(slots,axis=1)[:,:len(field)]==np.arange(len(field)))
    for i in range(5):
        a,b=slots[:,::2],slots[:,1::2]
        s=1/(1+10**((rating[b]-rating[a])/scale))
        slots=np.where(rng.random(s.shape)<s,a,b)
    p=np.bincount(slots.ravel(),minlength=len(field))/n
    assert np.isclose(p.sum(),1)
    return sorted(zip(field,np.round(p,4).tolist()),key=lambda z:-z[1])[:9]
if __name__=='__main__':
    for s in [385,420,455]:
        print(s,title(men,False,s))
        print(s,title(women,True,s))
