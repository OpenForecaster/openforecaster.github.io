"""Estimate Djokovic/Sabalenka opponents conditional on losing by QF.
Aug 22 roster, search 156 #5 and local 545,1880. Six direct, eight wild cards,
two places for qualifiers. Shnaider could still re-pair. Draw due Sunday.
Monday qualifying, Tuesday R16 and QF. Market listed Aug 25. Draw, seeding,
participation and pair strength are uncertain. Withdrawals before play are not a loss.
Use shorter sets and a match tiebreak. Placeholder slots stay internal to model.
"""
import numpy as np
rng=np.random.default_rng(20260822)
team=['Sabalenka and Djokovic','Pegula and Fritz','Swiatek and Ruud','Bencic and Cobolli',
 'Anisimova and Tien',None,'Errani and Vavassori','Eala and Auger-Aliassime',
 'Fernandez and Tiafoe','Townsend and Zverev','Svitolina and Monfils','Williams and Alcaraz',
 'Muchova and Mensik','Navarro and Paul','Siniakova and Patten','Dabrowski and Heliovaara',
 'Stefani and Skupski','Krunic and Pavic','Mladenovic and Arevalo','Routliffe and Glasspool',
 'Andreeva and Rublev','Stearns and Harrison']
strength=np.array([1840,1860,1840,1830,1802,1810,1960,1800,1810,1890,1755,1835,1840,1830,
 1930,1910,1905,1920,1900,1905,1845,1870])
attendance=np.array([1,.95,.93,.95,.972,0,.993,.974,.96,.968,.86,.968,.98,.98,.99,.99,.99,.99,.99,.99,.99,.99])
def run(seeds,n=100000):
 x=np.arange(n)
 actual=rng.random((n,len(team)))<attendance
 r=np.where(actual,strength,rng.normal(1820,55,actual.shape))+rng.normal(0,30,actual.shape)
 def play(field):
  a,b=field[:,::2],field[:,1::2]
  p=1/(1+10**((r[x[:,None],b]-r[x[:,None],a])/510))
  return np.where(rng.random(p.shape)<p,a,b)
 q=play(play(rng.permuted(np.tile(np.arange(14,22),(n,1)),axis=1)))
 draw=np.column_stack([np.tile(np.arange(14),(n,1)),q])
 fixed=[0,15,4,8][:seeds]
 free=[j for j in range(16) if j not in fixed]
 field=np.empty_like(draw)
 # When a high ranked direct entrant drops, subsequent teams are candidates to receive seeds.
 order=np.argsort(np.where(actual[:,:6],0,1),axis=1,kind="stable")
 draw[:,:6]=order
 field[:,fixed]=draw[:,:seeds]
 field[:,free]=rng.permuted(draw[:,seeds:],axis=1)
 scores=np.zeros((4,len(team)))
 for rd in range(4):
  opp=field[:,1]
  alive=field[:,0]==0
  field=play(field)
  loss=alive & (field[:,0]!=0)
  counts=np.bincount(np.where(actual[x,opp],opp,5)[loss],minlength=len(team))
  scores[rd]=counts
 return scores
if __name__=='__main__':
 # Four seeds most plausible based on 2025, allowing some uncertainty.
 s=.72*run(4)+.18*run(1)+.10*run(2)
 for result in (s[:2],s):
  p=result.sum(0)/result.sum()
  print('Loss by round',result.sum(1)/100000)
  print([(team[i],round(float(p[i]),4)) for i in np.argsort(-p) if team[i]][:13])
