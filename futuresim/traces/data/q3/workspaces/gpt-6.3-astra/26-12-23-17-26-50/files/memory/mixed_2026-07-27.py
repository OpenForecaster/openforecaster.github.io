"""Simulate pair causing Djokovic/Sabalenka elimination. Announced entries on July 27
per AP, BBC and TNT, 6 direct plus 8 wild cards and 2 qualifiers. Future draw,
playing strength and acceptance rates are estimates, not official seedings."""
import numpy as np
from collections import Counter
teams=['Sabalenka and Djokovic','Rybakina and Fritz','Andreeva and Rublev','Swiatek and Ruud','Bencic and Cobolli','Shnaider and Medvedev','Anisimova and Tien','Eala and Auger-Aliassime','Fernandez and Tiafoe','Townsend and Zverev','Ruse and Borges','Pegula and Draper','Osaka and Nishikori','Errani and Vavassori','Siniakova and Patten','Stearns and Stearns']
rating=np.array([1840,1845,1830,1860,1810,1810,1795,1795,1800,1890,1750,1840,1760,1960,1925,1700])
elig=np.array([1,.88,.86,.89,.82,.83,.68,.67,.76,.87,.36,.56,.63,.94,.71,.24])
rng=np.random.default_rng(20260727)
def run(seed,n=120000):
 accepted=rng.random((n,len(teams)))<elig
 # substitutes, including future new entries and qualifiers, with uncertain strength
 r=np.where(accepted,rating[None,:],rng.normal(1810,65,accepted.shape))
 x=np.arange(n)
 field=np.tile(np.arange(16),(n,1))
 if seed:
  field[:,[0,4,8,15]]=np.array([0,2,3,1])
  slots=[x for x in range(16) if x not in (0,4,8,15)]
  field[:,slots]=rng.permuted(np.tile(np.arange(4,16),(n,1)),axis=1)
 else: field[:,1:]=rng.permuted(field[:,1:],axis=1)
 killers=[]
 for rnd in range(4):
  a,b=field[:,::2],field[:,1::2]
  p=1/(1+10**((r[x[:,None],b]-r[x[:,None],a])/(505 if rnd<3 else 416)))
  field=np.where(rng.random(a.shape)<p,a,b)
  lost=(a[:,0]==0)&(field[:,0]!=0)
  killers.extend(np.where(accepted[x[lost],b[lost,0]],b[lost,0],-1))
 print('4 seeded?',seed,'pair losses',round(len(killers)/n,3),[(teams[t],round(count/len(killers),4)) for t,count in Counter(killers).most_common() if t>=0][:10])
run(True)
run(False)
