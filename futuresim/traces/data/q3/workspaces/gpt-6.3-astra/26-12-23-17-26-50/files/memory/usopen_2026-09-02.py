"""Sep 2. Local 190,478,906,971 plus 190 #1–5. Zverev advanced in nearly
five hours. Jodar, Nakashima, Rublev and Hurkacz out. Medvedev and
Shelton through to third round. US interest in Djokovic section now
Michelsen, with Merida next per projected draw. Recheck pairings once
full R3 order of play available. Rain delayed many outside court results.
Priors for night session games without reported results.
Sep 1. ESPN and Perfect Tennis 190 #1–2 and 190b #1–4, local #241.
Fritz, Shelton, Nakashima, Tiafoe, Tien and Michelsen all through, as are
Musetti, Auger-Aliassime, Mensik, Rublev and Cobolli. Shelton faces Hurkacz,
Fritz has Bellucci. Navone-Berrettini, Tiafoe-Sakamoto and Medvedev-Gorzny
per Sep 1 query 190w #1–3. 
Aug 31. First-round results from #289, #292, #372, and query 190. Djokovic and Fils out.
Alcaraz healthy on return. Tommy Paul, Lehecka, Medvedev and Bublik won.
Aug 27 draw, #190 US men and #202 winner. Market 485, sources 190,190u.
Simulate from R16 with judgemental chances for featured contenders to reach
that round. Other opponents are integrated as a field player for each slot.
For the US race consider uniquely best results separately from unresolved ties.
This misses deep runs by unseeded Americans so keep some forecast mass open.
"""
import numpy as np
rng=np.random.default_rng(20260902)
# Group in adjacent pairs by R16 opponents. Probability of surviving first 3 matches,
# relative hard-court playing strength (incorporating NY health and form).
groups=[
 [('Zverev',.837,2193)],[('Musetti',.512,1980)],
 [('Bu',.332,1903)],[('de Minaur',.719,2051)],
 [('Auger-Aliassime',.655,2045)],[('Tien',.493,2036),('Mensik',.405,2008)],
 [('Fritz',.736,2090)],[('Cobolli',.51,1981)],
 [('Medvedev',.733,2076),('Rinderknech',.267,1928)],[('Tiafoe',.55,2028)],
 [('Michelsen',.658,1980),('Merida',.342,1880)],[('Navone',.147,1850),('Berrettini',.367,1941),('Etcheverry',.486,1910)],
 [('Shelton',.854,2123)],[('Tsitsipas',.385,1990),('Lehecka',.359,1990)],
 [('Paul',.434,2024),('Bublik',.419,2012)],[('Alcaraz',.874,2287)]]
usa=['Shelton','Fritz','Tiafoe','Tien','Paul','Michelsen']
def draw(n,healthy,scale=360):
 names=['field']; ratings=[1915]
 bracket=[]
 for group in groups:
  v=rng.random(n); ix=np.zeros(n,dtype='int16'); cum=0
  for s,p,r in group:
   if s=='Alcaraz':p+=healthy*.068; r+=healthy*55
   if s=='Michelsen':p+=healthy*.052; r+=healthy*26
   if s=='Merida':p-=healthy*.052
   if s=='Tiafoe':p+=healthy*.075; r+=healthy*25
   ix[(v>=cum)&(v<cum+p)]=len(names)
   cum+=p;names.append(s);ratings.append(r)
  assert 0<cum<=1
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
 print('outright',dict(zip(names,wins.round(3))) if healthy==0 else {k:round(wins[names.index(k)],3) for k in ['Alcaraz','Zverev','Shelton','Medvedev','Fritz']})
if __name__=='__main__':
 for h in [-1,0,1]:draw(120000,h)
 print('Sensitivity to increased match variance')
 draw(120000,0,400)
