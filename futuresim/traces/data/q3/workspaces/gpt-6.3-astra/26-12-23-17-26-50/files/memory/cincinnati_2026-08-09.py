"""ATP Cincinnati August 9. Sinner out (BBC, 202 #1). Auger-Aliassime back injury, risk of withdrawal.
Ninety-six places, expected top seeds after withdrawals, other seed order
and lower entries approximate before official draw. Ratings are estimates.
Include uncertain movement across the fourth and eighth seeding boundaries.
"""
import numpy as np
rng=np.random.default_rng(20260805)
players={'Alexander Zverev':2163,'Felix Auger-Aliassime':2061,
'Novak Djokovic':2152,'Daniil Medvedev':2086,'Alex de Minaur':2063,'Taylor Fritz':2085,
'Flavio Cobolli':1962,'Ben Shelton':2096,'Jiri Lehecka':2007,'Lorenzo Musetti':1961,
'Casper Ruud':1957,'Rafael Jodar':1981,'Andrey Rublev':1976,'Learner Tien':1984,
'Jakub Mensik':1960,'Luciano Darderi':1886,'Frances Tiafoe':1969,'Valentin Vacherot':1935,
'Karen Khachanov':1966,'Francisco Cerundolo':1917,'Arthur Fils':1982,'Tommy Paul':1993,
'Joao Fonseca':1959,'Arthur Rinderknech':1889,'Cameron Norrie':1918,'Ugo Humbert':1938,
'Brandon Nakashima':1944,'Tomas Etcheverry':1845,'Alejandro Tabilo':1922,'Ignacio Buse':1850,
'Zizou Bergs':1897,'Tallon Griekspoor':1957}
names=list(players)
def sample(scale,top,drop4,drop8,n=50000):
 r=np.array(list(players.values()))
 r[0]=top
 slots=np.zeros((n,32),int)
 slots[:,[0,31]]=[0,1]
 def rand(a,b):return rng.permuted(np.tile(np.arange(a,b),(n,1)),axis=1)
 slots[:,[15,16]]=rand(2,4)
 slots[:,[7,8,23,24]]=rand(4,8)
 slots[:,[4,11,20,27]]=rand(8,12)
 slots[:,[3,12,19,28]]=rand(12,16)
 slots[:,[2,5,10,13,18,21,26,29]]=rand(16,24)
 slots[:,[1,6,9,14,17,22,25,30]]=rand(24,32)
 for i,w in [(3,drop4),(7,drop8)]:
  switch=rng.random((n,1))<w
  slots=np.where(switch&(slots==i),i+1,np.where(switch&(slots==i+1),i,slots))
 assert np.all(np.sort(slots,axis=1)==np.arange(32))
 # Estimate 37% chance Auger-Aliassime withdraws. Shift up next seeds
 # using existing player indices, fill final seeded position with low seed.
 nofelix=rng.random((n,1))<.37
 slots=np.where(nofelix & (slots>=1),slots%31+1,slots)
 assert np.all(np.sort(slots,axis=1)==np.arange(32))
 # A no-show moves every following seed up, with an anonymous player in slot 32.
 # Approximate the winner of each pair of nonseeds. Hold a player's
 # sampled per-event strength through all rounds.
 strength=np.column_stack([r+rng.normal(0,40,(n,32)),rng.normal(1847,62,(n,64))])
 strength[:,1]=np.where(nofelix[:,0],1864,strength[:,1])
 rows=np.arange(n)[:,None]
 losses=np.zeros((2,96))
 def play(a,b):
  p=1/(1+10**((strength[rows,b]-strength[rows,a])/scale))
  f=rng.random(p.shape)<p
  w=np.where(f,a,b);l=np.where(f,b,a)
  for j,player in enumerate([2,3]):losses[j]+=np.bincount(w[l==player],minlength=96)
  return w
 low=np.tile(np.arange(32,96),(n,1))
 table=play(slots,play(low[:,::2],low[:,1::2]))
 while table.shape[1]>1:table=play(table[:,::2],table[:,1::2])
 winners=np.bincount(table.ravel(),minlength=96)
 assert np.all(losses.sum(axis=1)+winners[[2,3]]==n)
 return np.vstack([winners/n,losses/losses.sum(axis=1)[:,None]])
if __name__=='__main__':
 runs=[]
 for sc,top in [(392,2177),(410,2163),(430,2152)]:
  t=sample(sc,top,.12,.15)
  print(sc, t[:,:10].round(3))
  runs.append(t)
 for r in np.mean(runs,axis=0):
  assert abs(r.sum()-1.)<1e-8
  print([(names[k],round(r[k],4)) for k in (-r[:32]).argsort()[:10]])
