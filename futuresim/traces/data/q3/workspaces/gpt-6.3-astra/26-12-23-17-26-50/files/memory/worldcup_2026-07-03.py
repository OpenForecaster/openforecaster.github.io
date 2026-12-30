"""July 3 World Cup. Known M73–85 and M88. M86 1–1 in stoppage time.
Use FanDuel advance prices for the Mexico City match from the July 1 FOX article.
Sports Illustrated title prices and FanDuel advance prices are from the June 28
snapshot. Use a power transformation for the title overround and proportional
normalization for the two-way markets. Fit strengths with a prior centered on
the original ratings, so a noisy price can't dominate. All later results must
be entered into known as a match number and winner.
"""
import numpy as np
from scipy.optimize import least_squares,brentq
rng=np.random.default_rng(20260703)
n=180000
match=[
 ('South Africa','Canada',260,-340),('Germany','Paraguay',-750,490),
 ('Netherlands','Morocco',-188,152),('Brazil','Japan',-310,240),
 ('France','Sweden',-950,600),('Ivory Coast','Norway',156,-190),
 ('Mexico','Ecuador',-184,150),('England','DR Congo',-1200,700),
 ('Belgium','Senegal',-194,158),('United States','Bosnia and Herzegovina',-800,530),
 ('Portugal','Croatia',-235,186),('Spain','Austria',-1200,670),
 ('Switzerland','Algeria',-340,260),('Argentina','Cape Verde',-2500,1320),
 ('Colombia','Ghana',-300,235),('Australia','Egypt',114,-140)]
knockout=[(74,77),(73,75),(76,78),(79,80),(83,84),(81,82),(86,88),(85,87),(89,90),(93,94),(91,92),(95,96),(97,98),(99,100)]
known={73:'Canada',74:'Paraguay',75:'Morocco',76:'Brazil',77:'France',78:'Norway',79:'Mexico',80:'England',81:'Belgium',82:'United States',83:'Portugal',84:'Spain',85:'Switzerland',88:'Egypt'}
prior={'France':2151,'Spain':2124,'Argentina':2112,'England':2088,'Portugal':2050,'Brazil':2054,'Germany':2038,'Netherlands':2023,'Norway':1994,'Colombia':2000,'Japan':1941,'Mexico':1946,'Morocco':1930,'United States':1932,'Belgium':1930,'Switzerland':1931,'Croatia':1910,'Senegal':1889,'Ecuador':1853,'Canada':1857,'Austria':1866,'Paraguay':1810,'Sweden':1820,'Egypt':1819,'Australia':1787,'Ivory Coast':1831,'Cape Verde':1750,'Algeria':1800,'Ghana':1794,'South Africa':1717,'Bosnia and Herzegovina':1759,'DR Congo':1765}
odds={'France':370,'Argentina':470,'England':550,'Spain':600,'Brazil':1200,'Portugal':1200,'Netherlands':1600,'Germany':1600,'Norway':3300,'Colombia':3500,'United States':4000,'Morocco':4500,'Mexico':4500,'Belgium':5000,'Japan':5500,'Switzerland':5500,'Senegal':10000,'Ecuador':12500,'Ivory Coast':12500,'Croatia':15000,'Egypt':20000,'Canada':22500,'Sweden':22500,'Ghana':25000,'Australia':25000,'Austria':40000,'Algeria':40000,'Paraguay':50000,'DR Congo':200000,'Cape Verde':250000,'Bosnia and Herzegovina':250000,'South Africa':250000}
names=list(prior)
ix=names.index
assert set(prior)==set(odds)=={x for row in match for x in row[:2]}
def pct(x):
 return 100/(100+x) if x>0 else abs(x)/(100+abs(x))
price=np.array([pct(odds[t]) for t in names])
power=brentq(lambda p:(price**p).sum()-1,.5,2)
fair=price**power
rating0=np.array(list(prior.values()),dtype=float)
def probs(r,scale=410):return 1/(1+10**((r[None,:]-r[:,None])/scale))
pair=[(ix(a),ix(b),pct(pa)/(pct(pa)+pct(pb))) for a,b,pa,pb in match]
def first(r):
 p=probs(r)
 return [.83*mk+.17*p[a,b] for a,b,mk in pair]
adv={}
def exact(r,results):
 p=probs(r)
 identity=np.eye(len(r))
 w={};los={}
 def advance(a,b,m,z):
  if m in adv and m not in results:return adv[m]*a+(1-adv[m])*b
  return identity[ix(results[m])] if m in results else a*(z@b)+b*(z@a)
 for m,((a,b,mk),x) in enumerate(zip(pair,first(r)),73):
  x=adv.get(m,x)
  w[m]=identity[ix(results[m])] if m in results else x*identity[a]+(1-x)*identity[b]
 for m,(q1,q2) in enumerate(knockout,89):
  a,b=w[q1],w[q2]
  w[m]=advance(a,b,m,p)
  los[m]=a+b-w[m]
 w[103]=advance(los[101],los[102],103,probs(r,520))
 w[104]=advance(w[101],w[102],104,p)
 return w
def residual(r):
 champ=exact(r,{})[104]
 return np.r_[(r-rating0)/43, np.log(champ/fair)/(.26+.32*(fair<.01))]
rating=least_squares(residual,rating0,max_nfev=12).x
# June 30. Reconcile Morocco-Canada with FanDuel advance prices before R16.
# Do this after fitting to the earlier title market. Lean partway into the new price,
# and give France a modest boost for its decisive win over Sweden.
mk_mor=pct(-320)/(pct(-320)+pct(245))
d_mor=410*np.log10(mk_mor/(1-mk_mor))-(rating[ix('Morocco')]-rating[ix('Canada')])
rating[ix('Morocco')]+=.40*d_mor
rating[ix('Canada')]-=.35*d_mor
rating[ix('France')]+=10
# July 1. Modest form adjustments for later matches. Keep the altitude and
# home-field advantage of Mexico City specific to M92.
rating[ix('Mexico')]+=10
rating[ix('England')]-=6
adv[92]=pct(128)/(pct(128)+pct(-156))
# July 2. Spain dominated Austria. USA and Belgium have comparable prices.
# Use the US -118 vs Belgium -102 advance price only in M94.
rating[ix('Spain')]+=12
rating[ix('United States')]+=4
adv[94]=pct(-102)/(pct(-118)+pct(-102))
# July 3. M86 tied at the 91st minute. Probability for a 37 minute
# horizon including 30 of extra time. Assume 59% Argentina on pens.
from scipy.stats import skellam
g=skellam(2.07*37/90,.42*37/90)
adv[86]=g.sf(0)+.59*g.pmf(0)
adv[87]=.755
# M89–91 from FanDuel advance odds. M93 from DraftKings.
adv[89]=pct(1140)/(pct(1140)+pct(-1800))
adv[90]=pct(225)/(pct(225)+pct(-300))
adv[91]=pct(-245)/(pct(-245)+pct(196))
adv[93]=pct(175)/(pct(-220)+pct(175))
rating[ix('Switzerland')]+=12
rating[ix('Brazil')]+=9
rating[ix('Norway')]-=7
rating[ix('France')]+=7
rating[ix('Portugal')]-=9
rating[ix('Spain')]+=7
rating[ix('Argentina')]-=7
rating[ix('Cape Verde')]+=28
out=exact(rating,known)
assert all(abs(pro.sum()-1)<1e-8 for pro in out.values())
if __name__=='__main__':
 print('Strengths',dict(zip(names,np.round(rating))))
 print('First-round probabilities',dict(zip([m[0] for m in match],np.round(first(rating),3))))
 for i in [86,87,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104]:print(i,{names[k]:round(out[i][k],4) for k in np.argsort(-out[i])[:8]})
def game(a,b,m,scale=410,p=None):
 if m in known:
  win=a==ix(known[m])
  assert np.all(win | (b==ix(known[m])))
 else:
  if m in adv:p=adv[m]
  if p is None:p=1/(1+10**((rating[b]-rating[a])/scale))
  win=rng.random(n)<p
 return np.where(win,a,b),np.where(win,b,a)
w={};los={}
for m,((a,b,_),p) in enumerate(zip(pair,first(rating)),73):w[m],los[m]=game(np.full(n,a),np.full(n,b),m,p=p)
for m,(a,b) in enumerate(knockout,89):w[m],los[m]=game(w[a],w[b],m)
w[103],los[103]=game(los[101],los[102],103,520)
w[104],los[104]=game(w[101],w[102],104)
assert max(abs(np.bincount(w[m],minlength=32)/n-out[m]).max() for m in range(97,105))<.007
