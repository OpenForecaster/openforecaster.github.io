"""DC open simulation based on July 2–8 entry lists and initially announced wild cards.
Subjective hard-court ratings. Revisit seed order, late wild cards, actual draw and fitness.
Fritz's knee adds uncertainty. Model an absent entrant at replacement strength with
the same draw position and exclude that replacement from the player's probability.
"""
import numpy as np
from collections import Counter
women=['Pegula','Svitolina','Kostyuk','Osaka','Shnaider','Jovic','Paolini','Kalinskaya','Keys','Fernandez','Tauson','Navarro','Potapova','Li','Eala','Bucsa','Siniakova','Cristian','Wang','Samsonova','Tjen','Williams','wc1','wc2','q1','q2','q3','q4']
wr=[2090,2000,2020,2055,1918,1940,1930,1910,1990,1908,1915,1898,1887,1840,1845,1810,1850,1800,1850,1912,1800,1620,1910,1870,1770,1770,1770,1770]
men=['Auger-Aliassime','Shelton','de Minaur','Fritz','Medvedev','Musetti','Tien','Mensik','Tiafoe','Fils','Paul','Jodar','Rinderknech','Humbert','Nakashima','Etcheverry','Tabilo','Arnaldi','Bergs','Mannarino','Majchrzak','Michelsen','Griekspoor','Tsitsipas','Draper','Nishikori','q1','q2','q3','q4','q5','q6']
mr=[2030,2080,2074,2058,2045,1910,1977,1942,1952,1974,1957,1870,1850,1890,1905,1810,1840,1830,1820,1810,1775,1863,1845,1870,1925,1700,1790,1790,1790,1790,1790,1790]
def sim(names,rate,scale=400,n=80000):
 rng=np.random.default_rng(20260711)
 ix=np.arange(n)
 bye=len(names)==28
 assert len(rate)==len(names)
 entry=np.array([{'Fritz':.66,'Draper':.83,'Pegula':.94,'Shelton':.94}.get(player,.92) for player in names])
 entered=rng.random((n,len(names)))<entry
 r=np.where(entered,np.array(rate),1780)+rng.normal(0,49,(n,len(rate)))
 if bye:r=np.c_[r,np.full((n,1),-1e4)]
 b=np.full((n,32),-1,dtype=int)
 b[:,[0,31]]=np.array([0,1])
 for start,end,idx in [(2,4,[15,16]),(4,8,[7,8,23,24])]:
  b[:,idx]=rng.random((n,end-start)).argsort(axis=1)+start
 if bye:b[:,[1,30,14,17]]=28
 slots=np.flatnonzero(b[0]==-1)
 b[:,slots]=8+rng.random((n,len(slots))).argsort(axis=1)
 for rnd in range(5):
  a,c=b[:,::2],b[:,1::2]
  diff=r[ix[:,None],a]-r[ix[:,None],c]
  b=np.where(rng.random(diff.shape)<1/(1+10**(-diff/scale)),a,c)
 counts=Counter(b[entered[ix,b[:,0]],0])
 print(scale, {names[i]:round(v/n,4) for i,v in counts.most_common(9)})
if __name__=='__main__':
 for scale in [360,400,440]:
  sim(men,mr,scale)
  sim(women,wr,scale)
