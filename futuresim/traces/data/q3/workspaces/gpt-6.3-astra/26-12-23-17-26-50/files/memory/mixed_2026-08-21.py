"""Estimate Djokovic/Sabalenka opponents conditional on losing by QF.
Aug 21 roster scenario: Rybakina gives left ankle as reason for retiring, see 195.
Use 26% estimated chance of her playing mixed. Shift direct seeds on withdrawal.
Aug 18, topic 156 #1–4. Six direct, five confirmed wild cards, two qualifiers.
Monday qualifying, Tuesday R16 and QF. Market listed Aug 25. Draw, seeding,
participation and pair strength are uncertain. Withdrawals before play are not a loss.
Use shorter sets and a match tiebreak. Placeholder slots stay internal to model.
"""
import numpy as np
rng=np.random.default_rng(20260821)
team=['Sabalenka and Djokovic','Rybakina and Fritz','Shnaider and Medvedev','Swiatek and Ruud',
 'Bencic and Cobolli','Anisimova and Tien','Errani and Vavassori','Eala and Auger-Aliassime',
 'Fernandez and Tiafoe','Townsend and Zverev','Svitolina and Monfils',None,None,None,
 'Siniakova and Patten','Dabrowski and Heliovaara','Stefani and Skupski','Krunic and Pavic',
 'Ostapenko and Arevalo','Routliffe and Glasspool',None,None]
strength=np.array([1840,1845,1825,1840,1830,1802,1960,1800,1810,1890,1755,1820,1820,1820,
 1930,1910,1905,1920,1905,1905,1870,1870])
attendance=np.array([1,.26,.95,.75,.80,.96,.989,.96,.97,.945,.59,0,0,0,.98,.98,.97,.97,.96,.97,0,0])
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
  counts=np.bincount(np.where(actual[x,opp],opp,11)[loss],minlength=len(team))
  scores[rd]=counts
 return scores
if __name__=='__main__':
 # Four seeds most plausible based on 2025, allowing some uncertainty.
 s=.72*run(4)+.18*run(1)+.10*run(2)
 for result in (s[:2],s):
  p=result.sum(0)/result.sum()
  print('Loss by round',result.sum(1)/100000)
  print([(team[i],round(float(p[i]),4)) for i in np.argsort(-p) if team[i]][:13])
