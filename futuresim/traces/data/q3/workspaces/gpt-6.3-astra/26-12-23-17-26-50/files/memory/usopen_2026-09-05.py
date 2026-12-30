"""Sep 5. Updated scores 190 #1,4,5 and articles 269,675,764.
Fritz, Cobolli, Sweeny, Bonzi out. R16 complete in lower half. Upper half
still pending four results. IBM projections via 190z #4 have Tien 48%,
Zheng 41% so blend with earlier view based on R1–2 form. Six US men left.
R16 betting reports 190p #1,3–4. Etcheverry +245, Tsitsipas +220, Paul +400,
Medvedev 1.76. Remove approximate margin and blend implied match probabilities
into draw simulation for these matches only. Approximate best-of-five probabilities. Compare cases conditioning on
unique US leader and vary relative form of highest remaining seeds.
"""
import numpy as np
rng=np.random.default_rng(20260905)
# Group in adjacent pairs by R16 opponents. Probability of surviving first 3 matches,
# relative hard-court playing strength (incorporating NY health and form).
groups=[
 [('Zverev',.841,2162),('Tabilo',.159,1929)],[('Darderi',1,1941)],
 [('Zheng',.492,1898),('Gea',.508,1895)],[('Bergs',.465,1931),('van de Zandschulp',.535,1954)],
 [('Khachanov',1,2010)],[('Tien',.500,2042),('Mensik',.500,2028)],
 [('Cerundolo',1,1974)],[('Blockx',1,1985)],
 [('Medvedev',1,2099)],[('Tiafoe',1,2056)],
 [('Michelsen',1,2024)],[('Etcheverry',1,1932)],
 [('Shelton',1,2118)],[('Tsitsipas',1,2025)],
 [('Paul',1,2016)],[('Alcaraz',1,2294)]]
usa=['Shelton','Tiafoe','Tien','Paul','Michelsen','Zheng']
def draw(n,healthy,scale=360):
 names=['field']; ratings=[1915]
 bracket=[]
 for group in groups:
  v=rng.random(n); ix=np.zeros(n,dtype='int16'); cum=0
  for s,p,r in group:
   if s=='Alcaraz':r+=healthy*42
   if s=='Zverev':r+=healthy*40
   ix[(v>=cum)&(v<cum+p)]=len(names)
   cum+=p;names.append(s);ratings.append(r)
  assert abs(cum-1)<1e-8
  bracket.append(ix)
 us=np.isin(np.arange(len(names)),[names.index(s) for s in usa])
 a=np.array(bracket).T.copy()
 finish=np.zeros((n,len(names)),dtype='int8')
 form=np.array(ratings)+rng.normal(0,35,(n,len(ratings)))
 count=0
 while True:
  finish[np.arange(n)[:,None],a]=count+1
  count+=1
  if a.shape[1]==1:break
  strength=np.take_along_axis(form,a,axis=1)
  odds=1/(1+10**((strength[:,1::2]-strength[:,::2])/scale))
  if count==1:
   odds[:,4:]=.25*odds[:,4:]+.75*np.array([.545,.725,.701,.187])
  a=np.where(rng.random(odds.shape)<odds,a[:,::2],a[:,1::2])
 wins=np.bincount(a[:,0],minlength=len(names))/n
 us_depth=finish[:,us]
 unique=(us_depth==us_depth.max(axis=1,keepdims=True)).sum(axis=1)==1
 lead=np.bincount(us_depth[unique].argmax(axis=1),minlength=us.sum())/unique.sum()
 print('health',healthy,'unique US leader',round(unique.mean(),3))
 print('conditional',dict(zip(np.array(names)[us],lead.round(3))))
 print('outright',dict(zip(names,wins.round(3))) if healthy==0 else {k:round(wins[names.index(k)],3) for k in ['Alcaraz','Zverev','Shelton','Medvedev','Khachanov','Tiafoe','Tien']})
if __name__=='__main__':
 for h in [-1,0,1]:draw(120000,h)
 print('Sensitivity to increased match variance')
 draw(120000,0,400)
