"""July 16. Convert 72-hole market prices after Thursday to estimated
one-round strengths, apply wind forecast and simulate the outright 36-hole lead.
Sources CBS/Kalshi post-round 1, GolfMagic BST, Golf Monthly, SI and the R&A.
"""
import numpy as np
from scipy.special import ndtr
players=[["Jackson Suber",-5,0.039],["Daniel Brown",-4,0.014],["Sungjae Im",-4,0.022],["Bryson DeChambeau",-3,0.054],["Cameron Young",-3,0.073],["Robert MacIntyre",-3,0.057],["Thomas Detry",-3,0.014],["Francesco Molinari",-3,0.007],["Alex Smalley",-3,0.015],["Ryan Gerard",-3,0.019],["Pierceson Coody",-3,0.011],["M.J. Daffue",-3,0.003],["Scottie Scheffler",-2,0.15],["Collin Morikawa",-2,0.049],["Henrik Stenson",-2,0.002],["Jordan Smith",-2,0.007],["Nick Taylor",-2,0.006],["Sepp Straka",-2,0.011],["Bud Cauley",-2,0.011],["Si Woo Kim",-2,0.028],["Ryo Hisatsune",-2,0.005],["Joakim Lagergren",-2,0.001],["Victor Perez",-2,0.009],["Jon Rahm",-1,0.036],["Tommy Fleetwood",-1,0.045],["Tyrrell Hatton",-1,0.022],["Keegan Bradley",-1,0.008],["Ben Griffin",-1,0.008],["Shane Lowry",-1,0.018],["Alex Fitzpatrick",-1,0.01],["Matthew Southgate",-1,0.001],["Antoine Rozner",-1,0.001],["Matt Wallace",-1,0.007],["Laurie Canter",-1,0.003],["Kurt Kitayama",-1,0.01],["Shaun Norris",-1,0.001],["Aldritch Potgieter",-1,0.004],["Kristoffer Reitan",-1,0.01]]
tee=np.array([7.5,12.78,12.78,15.07,9.97,12.42,11.68,13.15,14.15,15.62,8.6,16.17,
              15.07,9.6,12.23,12.97,15.43,7.32,9.05,15.43,14.15,13.7,13.52,
              15.25,15.25,15.07,7.87,14.52,9.78,12.6,15.98,15.98,6.77,6.95,7.32,7.5,7.5,9.23])
assert len(players)==len(tee)==38
name,rd1,prob=zip(*players)
# Approximate 118 players at par and worse in cohorts, including elite players.
mass=np.r_[prob,np.repeat([.019,.005,.002,.001,.0005,.0001],[3,12,25,30,25,23])]
mass=mass/mass.sum()
rd1=np.r_[rd1,np.repeat([0,1,2,3,4,5,6],[24,22,22,19,15,9,7])]
assert len(rd1)==156
def price_calibration(sd):
 # Normal performance for remaining 54 holes, final playoffs split in proportion.
 x=np.arange(-42,23,.075)[:,None]
 mu=-sd*np.log(mass)/2.6
 for _ in range(12):
  t=(x-mu)/sd
  surv=ndtr(-t)
  pay=(np.exp(-.5*t*t)*np.prod(surv,axis=1)[:,None]/np.maximum(surv,1e-22)).sum(axis=0)
  pay/=pay.sum()
  mu+=sd*.36*np.log(pay/mass)
 assert abs(pay-mass).max()<.0003
 # Anchor scoring at +1.4 per player, and shrink the far tail for low-volume prices.
 mu=(mu-rd1)/3
 return mu-mu.mean()+1.4
rng=np.random.default_rng(20260716)
exposure=np.r_[np.clip((tee-11.25)/6,-.59,.47),rng.uniform(-.45,.45,118)]
skill=price_calibration(4.85)
# SI notes outstanding ball striking by DeChambeau & Morikawa.
skill[[3,13,27]]-=.12
print('Top players', list(zip(name[:15],skill[:15].round(2))))
# Market already accounts for at least some wind on round 2. Add 3/4 of contrast.
for sd,penalty in [(2.66,.35),(2.68,.78),(2.84,1.12)]:
 solo=np.zeros(156)
 shared=solo.copy()
 for _ in range(24):
  n=6000
  wind=rng.normal(penalty,.62,(n,1))
  perf=skill+wind*exposure+rng.standard_normal((n,156))*sd
  tot=rd1+np.rint(perf)
  tops=tot==tot.min(axis=1)[:,None]
  k=tops.sum(axis=1)[:,None]
  solo+=(tops*(k==1)).sum(axis=0)
  shared+=(tops/k).sum(axis=0)
 print('SD, late penalty, chance of sole leader',sd,penalty,round(solo.sum()/shared.sum(),4))
 print([(name[i],round(solo[i]/solo.sum(),4),round(shared[i]/shared.sum(),4)) for i in np.argsort(-solo)[:10]])
