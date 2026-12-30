"""Sep 3. Sources 190, 190b, 190c and articles 477,1097,1402,1457,1703.
Confirmed Friday R3 matches (190b #5). Fritz plays Cerundolo after
6-0 6-1 6-1 and a four-hour five-setter respectively (190c #5).
Auger-Aliassime and Musetti eliminated. Allow for Halys-Zverev and
Tien-Monfils results still pending. Unseeded players such as Zheng
and Svajda remain in the field, allow unassigned mass for US race.
R16 probabilities for projected top half are subjective until R3 confirmed.
Sep 2. Local 190,478,906,971 plus 190 #1–5. Zverev advanced in nearly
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
rng=np.random.default_rng(20260903)
# Group in adjacent pairs by R16 opponents. Probability of surviving first 3 matches,
# relative hard-court playing strength (incorporating NY health and form).
groups=[
 [('Zverev',.804,2193)],[('Sweeny',.355,1888)],
 [('Bu',.332,1903)],[('de Minaur',.710,2051)],
 [('Khachanov',.612,1982)],[('Tien',.445,2036),('Mensik',.480,2017)],
 [('Fritz',.841,2106),('Cerundolo',.159,1933)],[('Cobolli',.59,1981)],
 [('Medvedev',.744,2076),('Rinderknech',.256,1928)],[('Tiafoe',.659,2036),('Vacherot',.341,1953)],
 [('Michelsen',.671,1980),('Merida',.329,1880)],[('Navone',.379,1862),('Etcheverry',.621,1910)],
 [('Shelton',.776,2123),('Shapovalov',.224,1955)],[('Tsitsipas',.515,1997),('Lehecka',.485,1991)],
 [('Paul',.513,2024),('Bublik',.487,2012)],[('Alcaraz',.940,2295),('Wu',.060,1880)]]
usa=['Shelton','Fritz','Tiafoe','Tien','Paul','Michelsen']
def draw(n,healthy,scale=360):
 names=['field']; ratings=[1915]
 bracket=[]
 for group in groups:
  v=rng.random(n); ix=np.zeros(n,dtype='int16'); cum=0
  for s,p,r in group:
   if s=='Alcaraz':p+=healthy*.041; r+=healthy*46
   if s=="Wu":p-=healthy*.041
   if s=='Michelsen':p+=healthy*.052; r+=healthy*26
   if s=='Merida':p-=healthy*.052
   if s=='Tiafoe':p+=healthy*.052; r+=healthy*23
   if s=="Vacherot":p-=healthy*.052
   ix[(v>=cum)&(v<cum+p)]=len(names)
   cum+=p;names.append(s);ratings.append(r)
  assert 0<cum<=1.0000001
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
