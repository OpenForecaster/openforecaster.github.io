"""22 September. Use previous models for marginal changes to account for
known results already priced in. The scenarios and weights below are estimates."""
import numpy as np
from pathlib import Path
import math
past=Path(__file__).parent.parent
def norm(a):
    x=np.asarray(a)
    return x/x.sum()
rng=np.random.default_rng(20260922)
n=350000
# Swimming. AFP explicitly pairs Qin and Ohashi for the 200 on Sep 24.
# This might be based on reputation given that Qin did not race at trials.
# Keep uncertainty over the final two Chinese entrants. Account for a
# recovering cold and 100m fatigue in addition to Ohashi's strong training.
names=['Ohashi','Watanabe','Mak','Wang','Qin','Dong']
times=np.array([127.4,128.74,129.65,130.57,128.32,129.13])
noise=rng.standard_t(7,(n,6))*.86*[1.04,1.05,1.16,1.07,1.35,1.2]
u=rng.random(noise.shape)
def race(wang,qin,dong,oh_speed,qn_speed,dg_speed,oh_start=.995):
    starts=[oh_start,.94,.94,wang,qin,dong]
    t=np.where(u<starts,noise+times+[oh_speed,0,0,0,qn_speed,dg_speed],1.e5)
    t[(t[:,4]<1000)&(t[:,5]<1000),3]=1.e5
    return np.bincount(t.argmin(axis=1),minlength=6)/n
old=np.average([race(.856,.157,.157,-.19,.17,-.55),race(.718,.239,.455,-.38,.08,-1.135),
                race(.53,.392,.752,-.45,-.06,-1.71)],weights=[.37,.416,.214],axis=0)
# Separate effects of cold/fitness and Chinese team selection.
def scenarios(x,oh_start):
    return np.average([race(.80,.264,.344,-.29+x,.13,-.92,oh_start),
                       race(.63,.947,.315,-.36+x,-.08,-1.07,oh_start),
                       race(.40,.955,.805,-.395+x,-.147,-1.44,oh_start)],
                       weights=[.235,.414,.351],axis=0)
new=np.average([scenarios(-.15,.998),scenarios(.106,.996),scenarios(.66,.977)],
               weights=[.41,.4,.19],axis=0)
print('swim',names,'old',old.round(4),'new',new.round(4))
print('swim updated',(np.array([.723,.090,.03,.007,.04,.11])+new-old).round(4))
# Weightlifting. Two confirmed aggregates of 210 kg and 200 kg are entry
# declarations, not results. Coach reports Chanu fit after earlier issues.
# Keep prior tails on the upside and allow for failure to total.
z=rng.normal(size=(n,8))
w=rng.random(z.shape)
def lift(ri,chanu,p_ri,p_ch,sd_ri=6.8,sd_ch=5.6):
    x=z*[sd_ri,sd_ch,5.6,5.4,5.8,6.3,6,6]+[ri,chanu,190,181,181,179,174,171]
    x[w<[p_ri,p_ch,.084,.085,.085,.093,.10,.10]]=-1
    return np.bincount(x.argmax(axis=1),minlength=8)/n
a=np.average([lift(203,194,.139,.094),lift(210.7,194,.095,.094),lift(215,194,.064,.094)],
             weights=[.225,.535,.24],axis=0)
b=np.average([lift(205.9,199.3,.102,.056,6.6,5.4),lift(210.7,197.4,.069,.061,6.05,5.3),
              lift(215.3,196.1,.049,.067,6.3,5.4)],weights=[.19,.556,.254],axis=0)
print('lifts Ri Chanu Fang Shin Wijayana Kaeosingkhon',a.round(4),b.round(4))
print('lifts adjusted',(.45*(np.array([.823,.118,.042,.005,.003,.007,.001,.001])+b-a)+.55*b).round(4))
# Badminton. 23–21 18–21 6–21 vs Yamaguchi. Competitive with a leading
# player over two games, then faded. Extra rest after elimination could help.
s=(past/'2026-09-16/updates.py').read_text()
exec(s[s.index('def draw('):s.index('s=np.average')])
priors=np.array([[.978,.854,.135,.38],[.954,.742,.453,.32],[.943,.688,.476,.32]])
def bracket(delta):
    odds=priors/(1-priors)*np.exp(delta)
    return np.average([draw(*p) for p in odds/(1+odds)],axis=0,weights=[.285,.49,.225])
p=np.average([bracket(x) for x in [[.02,.04,.025,.02],[-.045,-.11,-.16,-.16],[-.16,-.28,-.43,-.42]]],
             weights=[.31,.48,.21],axis=0)
print('Sindhu QF R16 SF F R32',(.997*p).round(4))
# Morocco. AP foregrounds PAM's Lekjaa and Mansouri, mentions the latter's
# support at a rally. This is one article, not two independent indicators.
# Discount confidence because there is no poll or palace commitment.
def reweight(label,p,r):
    assert abs(sum(p)-1)<1e-8
    q=np.average([norm(np.asarray(p)*np.asarray(r)**k) for k in [.28,1,1.54]],
                 axis=0,weights=[.26,.55,.19])
    print(label,q.round(4))
reweight('Lekjaa Baraka Chaouki Mansouri Benkirane field',[.416,.193,.153,.107,.057,.074],
         [1.12,1.,.78,1.51,1.02,.96])
# F1. Reuters' preview recaps known Madrid and Monza results. Modest
# additional credit to Verstappen for Baku record, recent development
# and better prospects at a race with frequent safety cars.
b=(past/'2026-09-13/updates.py').read_text()
exec(b[b.index("names=['Antonelli'"):b.index("print('Baku'")])
base=np.average(runs,axis=0,weights=[.28,.5,.22])
reweight('Baku '+str(names),base,[.979,1.,1,.99,1.,1.01,1.132,1.1])
# Kalshi. Same elapsed-time assumption as Sep 19. Court reporting is
# incomplete, and individual decision timing can differ substantially.
b=(past/'2026-09-19/updates.py').read_text()
exec(b[b.index('from statistics import NormalDist'):].replace('[3,22]','[22,25]').replace('[.509,.428]','[.528,.409]'), {'np':np,'math':math})
# Nations League. Account for Mbappe's illness on Tuesday in two away
# matches separately. De Bruyne reports fitness including three full matches.
s=(past/'2026-09-21/updates.py').read_text()
exec(s[s.index("src=(past/'2026-07-24"):s.index('def shift(')])
n=270000
def diff(r):
    who,events=uefa(r)
    p0=np.bincount(who)/n
    cases=[]
    for f_tur,f_bel,bel in [(0,0,3),(20,2,7),(47,11,6),(52,43,9)]:
        lr=0.
        for h,a,hg,ag,d in events:
            x=[-f_tur if h==1 else -f_bel,0,0,bel]
            v=(x[h]-x[a])*.00178
            lr+=(hg-ag)*v - 2.64*(np.cosh(d+v)-np.cosh(d))
        cases.append(norm(np.bincount(who,weights=np.exp(lr)))-p0)
    return np.average(cases,axis=0,weights=[.345,.314,.244,.097])
delta=np.mean([diff(r) for r in [[2100,1849,1878,1926],[2120,1874,1888,1916],[2055,1849,1888,1931]]],axis=0)
print('France Turkey Italy Belgium',(np.array([.440,.182,.192,.186])+delta).round(4))
