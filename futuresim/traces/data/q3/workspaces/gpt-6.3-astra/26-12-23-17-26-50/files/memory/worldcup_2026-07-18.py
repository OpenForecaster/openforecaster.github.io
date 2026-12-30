"""July 18 World Cup through M103. Use FOX and FanDuel round-of-16 advancement prices.
Sports Illustrated title prices and FanDuel advance prices are from the June 28
snapshot. Use a power transformation for the title overround and proportional
normalization for the two-way markets. Fit strengths with a prior centered on
the original ratings, so a noisy price can't dominate. All later results must
be entered into known as a match number and winner.
"""
import numpy as np
from scipy.optimize import least_squares,brentq
rng=np.random.default_rng(20260718)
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
known={73:'Canada',74:'Paraguay',75:'Morocco',76:'Brazil',77:'France',78:'Norway',79:'Mexico',80:'England',81:'Belgium',82:'United States',83:'Portugal',84:'Spain',85:'Switzerland',86:'Argentina',87:'Colombia',88:'Egypt',89:'France',90:'Morocco',91:'Norway',92:'England',93:'Spain',94:'Belgium',95:'Argentina',96:'Switzerland'}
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
# July 2. Spain dominated Austria. USA and Belgium have comparable prices.
rating[ix('Spain')]+=12
rating[ix('United States')]+=4
rating[ix('Switzerland')]+=12
rating[ix('Brazil')]+=9
rating[ix('Norway')]-=7
rating[ix('France')]+=7
rating[ix('Portugal')]-=9
rating[ix('Spain')]+=7
rating[ix('Argentina')]-=7
rating[ix('Cape Verde')]+=28
# Give Morocco credit for beating Canada 3-0, with Saibari injured.
# Tchouameni was hurt against Paraguay. France conceded very few chances.
rating[ix('Morocco')]+=18
rating[ix('France')]-=6
rating[ix('Colombia')]+=9
rating[ix('Argentina')]-=4
rating[ix('Belgium')]+=5
rating[ix('England')]-=4
# Norway beat Brazil thanks to goalkeeping and finishing despite Brazil controlling
# most of the game. M97 France vs Morocco 1.27 vs 3.70 to qualify, 20 Minutes.
rating[ix('Norway')]+=17
rating[ix('Mexico')]+=4
rating[ix('England')]-=7
rating[ix('United States')]+=7
# July 6. Use FanDuel QF pricing and previous French books for M97.
# For M99 also incorporate BetMGM and a second 90-min line, valuing draws
# at 60% advancement for England. Norway is the first-listed M99 team.
rating[ix('England')]+=15
rating[ix('Spain')]+=6
rating[ix('Argentina')]+=3
rating[ix('United States')]+=4
# July 7. Round-of-16 complete. FanDuel qualification prices via Bleacher Report
# and a smaller weight on other books/markets. Match 99 lists Norway first.
rating[ix('Belgium')]+=22
rating[ix('Argentina')]-=13
rating[ix('Switzerland')]+=10
rating[ix('France')]+=8
def fairpair(a,b):return pct(a)/(pct(a)+pct(b))
# July 8 two-way advance odds: Circa via VSiN, BetOnline, prior FanDuel.
# Convert the two-way prices proportionally. First-listed side for M99 is Norway.
lines8={97:[(-405,330),(-375,305),(-410,310)],98:[(-320,265),(-335,280),(-370,280)],
        99:[(185,-210),(172,-197),(178,-225)],100:[(-290,245),(-295,250)]}
for j,prices in lines8.items():
 adv[j]=np.average([fairpair(*pair) for pair in prices],weights=[.45,.35,.20][:len(prices)])
# Fit strength changes to current BetOnline, FanDuel and DraftKings champion lines.
# Preserve a prior on all teams, with more tolerance for noisy longshot prices.
teams=['France','Spain','Argentina','England','Norway','Morocco','Belgium','Switzerland']
idx=[ix(k) for k in teams]
quoted=np.array([[180,380,400,500,1500,3000,3300,3500],
                 [180,370,390,460,1500,2700,3000,3000],
                 [180,370,400,470,1500,2800,3000,3000]])
def marg(row):
 p=100/(row+100)
 return p**brentq(lambda x:sum(p**x)-1,.7,1.7)
target=np.mean([marg(row) for row in quoted],axis=0)
last=rating.copy()
def refit(delta):
 pr=last.copy()
 pr[idx]+=delta
 champ=exact(pr,known)[104][idx]
 return np.r_[delta/41,np.log(champ/target)/np.array([.094]*4+[.21]*4)]
rating[idx]+=least_squares(refit,np.zeros(8)).x
if __name__=='__main__':print('July 8 markets',dict(zip(teams,target.round(3))))
# July 9. Use the complete earlier draw only to fit the strengths. Then enter M97.
known[97]='France'
rating[ix('France')]+=8
adv[98]=.30*adv[98]+.36*fairpair(-340,260)+.34*fairpair(-350,265)
adv[99]=.45*adv[99]+.55*fairpair(175,-225)
# Romero expected to start, no injury on testing.
adv[100]+=.005
# July 10. Spain beat Belgium 2-1. Blend advancement lines with earlier ratings.
# Kalshi, DraftKings, Bleacher Report and UK prices. Manzambi ruled out for Switzerland.
known[98]='Spain'
adv[99]=np.average([fairpair(178,-186),fairpair(175,-215),fairpair(184,-230),fairpair(187.5,-175)],weights=[.34,.26,.23,.17])
adv[100]=np.average([fairpair(-285,270),fairpair(-310,240),fairpair(-295,230),fairpair(-300,225)],weights=[.39,.24,.21,.16])+.005
rating[ix('Switzerland')]-=5
adv[101]=.82*fairpair(-144,118)+.18*probs(rating)[ix('France'),ix('Spain')]
# July 11 AP confirms England in ET. Simulation confirms Argentina advanced.
# The July 10 DraftKings and July 11 ESPN prices were both prior to these matches.
# Fit to July 11 prices BEFORE marking winners. Encourage but do not require a match.
postteams=['France','Spain','Argentina','England','Norway','Switzerland']
posted=marg(np.array([150,310,430,490,1600,4000]))
idx11=[ix(t) for t in postteams]
def target11(delta):
 r=rating.copy()
 r[idx11]+=delta
 w=exact(r,known)[104][idx11]
 return np.r_[delta/28,np.log(w/posted)/np.array([.084]*4+[.18]*2)]
deltas=least_squares(target11,np.zeros(6)).x
rating[idx11]+=deltas
known.update({99:'England',100:'Argentina'})
# Match 102 order is ENG, ARG. England needed extra time on Saturday.
# Neither score nor scorers for Argentina available yet.
adv[102]=probs(rating)[ix('England'),ix('Argentina')]-.007
# July 12. Both quarterfinals required extra time. Two-way qualification prices
# via SI, Sportscasting, Bleacher Report, with a little weight on the prior.
adv[101]=np.average([fairpair(-155,125),fairpair(-148,120),adv[101]],weights=[.46,.39,.15])
adv[102]=np.average([fairpair(-135,110),fairpair(-130,106),fairpair(-128,104),.512,adv[102]],weights=[.28,.28,.24,.1,.1])
# Power-normalized DraftKings odds and an exchange mix, only used for games after semifinals.
teams12=['France','Spain','England','Argentina']
idx12=[ix(t) for t in teams12]
target12=.54*marg(np.array([150,320,340,360]))+.46*np.array([.39,.2,.22,.19])
def target_fit12(delta):
 r=rating.copy()
 r[idx12]+=delta
 w=exact(r,known)[104][idx12]
 return np.r_[delta/38,np.log(w/target12)/.053]
deltas12=least_squares(target_fit12,np.zeros(4)).x
rating[idx12]+=deltas12
if __name__=='__main__':print('July 12',dict(zip(teams12,target12.round(4))),dict(zip(teams12,deltas12.round(1))))
# July 13. Caesars and FanDuel advance prices, Kalshi, Opta (half the
# 90-minute draw probability), modest weight on yesterday's estimate.
adv[101]=np.average([fairpair(-159,123),fairpair(-140,122),.594,.5515,adv[101]],weights=[.24,.23,.32,.11,.10])
adv[102]=np.average([fairpair(-136,106),fairpair(-130,110),.54,.524,adv[102]],weights=[.24,.23,.32,.11,.10])
# FanDuel, BetMGM and exchange winner odds July 13. Use 12 July rating as prior.
target13=.26*marg(np.array([140,330,310,400]))+.24*marg(np.array([150,333,333,375]))+.50*np.array([.395,.208,.22,.177])
def target_fit13(delta):
 r=rating.copy()
 r[idx12]+=delta
 w=exact(r,known)[104][idx12]
 return np.r_[delta/31,np.log(w/target13)/.055]
deltas13=least_squares(target_fit13,np.zeros(4)).x
rating[idx12]+=deltas13
if __name__=='__main__':print('July 13',dict(zip(teams12,target13.round(4))),dict(zip(teams12,deltas13.round(1))))
# July 14. Spain 2-0 France, Saliba hurt, bronze game rotations uncertain.
known[101]='Spain'
rating[ix('Spain')]+=24
# Scale down France's pre-semi advantage by nearly half. The title odds
# include route effects and starters may not play the full 90 on Saturday.
rating[ix('France')]-=66
adv[102]=np.average([fairpair(-128,110),fairpair(-135,110),.52,adv[102]],weights=[.34,.32,.2,.14])
# SI, Gambling911 and iProfesional post-M101. Fit residual strengths for final.
teams14=['Spain','England','Argentina']
idx14=[ix(t) for t in teams14]
def depower(p):
 return p**brentq(lambda x:sum(p**x)-1,.5,2)
target14=.46*depower(np.array([pct(-155),pct(290),pct(370)]))+.37*depower(np.array([pct(-155),pct(300),pct(400)]))+.17*depower(1/np.array([1.87,3.75,4.15]))
def target_fit14(delta):
 r=rating.copy()
 r[idx14]+=delta
 w=exact(r,known)[104][idx14]
 return np.r_[delta/38,np.log(w/target14)/.053]
deltas14=least_squares(target_fit14,np.zeros(3)).x
rating[idx14]+=deltas14
if __name__=='__main__':print('July 14',dict(zip(teams14,target14.round(4))),dict(zip(teams14,deltas14.round(1))))
# July 15: Argentina 2-1 England. Spain and France are the first side
# in M104 and M103 respectively. Full-match markets include extra time and kicks.
known[102]='Argentina'
# No bronze match prices yet. Downweight past strength as both sides rotate.
# France has an extra rest day but Saliba and Tchouameni unlikely, Mbappe uncertain.
p103=probs(rating,520)[ix('France'),ix('England')]
adv[103]=.5+.70*(p103-.5)+.004
p104=probs(rating)[ix('Spain'),ix('Argentina')]
adv[104]=np.average([fairpair(-156,136),fairpair(-154,136),fairpair(-175,125),fairpair(-153,133),p104],weights=[.34,.19,.15,.19,.13])
if __name__=='__main__':print('July 15 France & Spain',p103,adv[103],p104,adv[104])
# July 16. First direct medal markets. FanDuel, other sportsbooks,
# regulation lines adjusted for a draw, and the previous strength estimate.
adv[103]=np.average([fairpair(-205,164),fairpair(-195,170),.627,adv[103]],weights=[.4,.28,.2,.12])
adv[104]=np.average([fairpair(-150,130),.58,.577,adv[104]],weights=[.42,.34,.12,.12])
# July 17. FanDuel direct bronze market and money lines adjusted for a draw,
# updated Kalshi and sportsbook title prices. For the match with rotation
# allowed for uncertainty by retaining a small weight on the previous estimate.
def regulation(a,b,draw,ot):
 sums=pct(a)+pct(b)+pct(draw)
 return (pct(a)+ot*pct(draw))/sums
adv[103]=np.average([fairpair(-215,172),regulation(-115,280,280,.566),regulation(-110,270,285,.564),adv[103]],weights=[.56,.21,.10,.13])
adv[104]=np.average([fairpair(-150,130),.579/(.579+.422),regulation(130,260,195,.54),adv[104]],weights=[.41,.4,.11,.08])
# July 18. England won the third-place match 6-4. Use only trophy prices here.
known[103]='England'
adv[104]=np.average([fairpair(-150,130),.59/.99,.59/1.006,adv[104]],weights=[.50,.19,.19,.12])
out=exact(rating,known)
if __name__=='__main__':print('July 11',dict(zip(postteams,posted.round(4))),dict(zip(postteams,deltas.round(1))))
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

