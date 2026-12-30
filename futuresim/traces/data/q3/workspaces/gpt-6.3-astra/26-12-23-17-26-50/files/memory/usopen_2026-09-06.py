"""September 6 men's US Open. R3 complete (article 117, 190b #1).
R16 three results confirmed (190 #1–5, 450,770). Tiafoe and Michelsen
through, Alcaraz beat Paul. Keep pre-match prices for Shelton–Tsitsipas
as that result was yet to be reported. Approximate match win probabilities
based on subjective hard-court ratings, make health and scale adjustments.
Separate winner and unique highest American estimates as required.
"""
import numpy as np
rng=np.random.default_rng(20260906)
groups=[
 [('Zverev',1,2174)],[('Darderi',1,1941)],
 [('Gea',1,1900)],[('van de Zandschulp',1,1951)],
 [('Khachanov',1,2010)],[('Tien',1,2045)],
 [('Cerundolo',1,1974)],[('Blockx',1,1985)],
 [('Medvedev',1,2099)],[('Tiafoe',1,2093)],
 [('Michelsen',1,2049)],[('Etcheverry',1,1932)],
 [('Shelton',1,2118)],[('Tsitsipas',1,2025)],
 [('Paul',1,2016)],[('Alcaraz',1,2320)]]
usa=['Shelton','Tiafoe','Tien','Michelsen']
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
   odds[:,4]=0
   odds[:,5]=1
   odds[:,6]=.25*odds[:,6]+.75*.701
   odds[:,7]=0
  a=np.where(rng.random(odds.shape)<odds,a[:,::2],a[:,1::2])
 wins=np.bincount(a[:,0],minlength=len(names))/n
 us_depth=finish[:,us]
 unique=(us_depth==us_depth.max(axis=1,keepdims=True)).sum(axis=1)==1
 lead=np.bincount(us_depth[unique].argmax(axis=1),minlength=us.sum())/unique.sum()
 print('health',healthy,'unique US leader',round(unique.mean(),3))
 print('conditional',dict(zip(np.array(names)[us],lead.round(3))))
 print('outright',dict(zip(names,wins.round(3))) if healthy==0 else {k:round(wins[names.index(k)],3) for k in ['Alcaraz','Zverev','Shelton','Michelsen','Khachanov','Tiafoe','Tien']})
if __name__=='__main__':
 for h in [-1,0,1]:draw(120000,h)
 print('Sensitivity to increased match variance')
 draw(120000,0,400)
