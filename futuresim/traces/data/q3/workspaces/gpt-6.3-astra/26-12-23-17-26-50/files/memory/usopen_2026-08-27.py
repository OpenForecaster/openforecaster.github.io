"""Aug 27 draw, #190 US men and #202 winner. Market 485, sources 190,190u.
Simulate from R16 with judgemental chances for featured contenders to reach
that round. Other opponents are integrated as a field player for each slot.
For the US race consider uniquely best results separately from unresolved ties.
This misses deep runs by unseeded Americans so keep some forecast mass open.
"""
import numpy as np
rng=np.random.default_rng(20260827)
# Group in adjacent pairs by R16 opponents. Probability of surviving first 3 matches,
# relative hard-court playing strength (incorporating NY health and form).
groups=[
 [('Zverev',.855,2210)],[('Musetti',.39,1970)],
 [('Jodar',.40,1980)],[('de Minaur',.64,2045)],
 [('Auger-Aliassime',.62,2050)],[('Tien',.397,2020),('Mensik',.385,2000)],
 [('Fritz',.65,2078)],[('Cobolli',.48,1995)],
 [('Medvedev',.575,2058)],[('Tiafoe',.435,2033)],
 [('Nakashima',.512,2042),('Rublev',.19,1960),('Michelsen',.09,1930)],[('Djokovic',.705,2150)],
 [('Shelton',.633,2120)],[('Fils',.535,2120),('Lehecka',.203,1990)],
 [('Paul',.385,2024),('Bublik',.40,2012)],[('Alcaraz',.76,2255)]]
usa=['Shelton','Fritz','Nakashima','Tiafoe','Tien','Paul','Michelsen']
def draw(n,healthy,scale=360):
 names=['field']; ratings=[1915]
 bracket=[]
 for group in groups:
  v=rng.random(n); ix=np.zeros(n,dtype='int16'); cum=0
  for s,p,r in group:
   if s=='Alcaraz':p+=healthy*.09; r+=healthy*50
   if s=='Tiafoe':p+=healthy*.10; r+=healthy*38
   ix[(v>=cum)&(v<cum+p)]=len(names)
   cum+=p;names.append(s);ratings.append(r)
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
  a=np.where(rng.random(odds.shape)<odds,a[:,::2],a[:,1::2])
 wins=np.bincount(a[:,0],minlength=len(names))/n
 us_depth=finish[:,us]
 unique=(us_depth==us_depth.max(axis=1,keepdims=True)).sum(axis=1)==1
 lead=np.bincount(us_depth[unique].argmax(axis=1),minlength=us.sum())/unique.sum()
 print('health',healthy,'unique US leader',round(unique.mean(),3))
 print('conditional',dict(zip(np.array(names)[us],lead.round(3))))
 print('outright',dict(zip(names,wins.round(3))) if healthy==0 else {k:round(wins[names.index(k)],3) for k in ['Alcaraz','Zverev','Shelton','Djokovic','Fils']})
for h in [-1,0,1]:draw(120000,h)
