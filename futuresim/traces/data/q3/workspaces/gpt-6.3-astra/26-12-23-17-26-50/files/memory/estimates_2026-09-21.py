"""September 21. Parameter ranges are estimates. All data from articles through today."""
from math import exp,factorial
import numpy as np
rng=np.random.default_rng(20260921)
# 225. Published agenda contains only unrelated cases. Test how much to
# downgrade the likelihood of an unreported qualifying vote. The question
# date is before month end, and a late addition remains possible.
prior=np.array([.634,.186,.097,.058,.014,.011])
out=[]
for unseen in [.08,.17,.4]:
 v=prior*np.array([unseen*.7,unseen,1,1.3*unseen,1.3*unseen,2*unseen])
 out.append(v/v.sum())
print('Hanko Szijjarto no qualifying minister Lazar Gulyas unassigned',np.round(out,4),np.mean(out,axis=0).round(4))
# 226 and 229. Carry yesterday's conditional form forward. Measure only
# incremental impact of the new race in comparison with previous forecast.
def update(times,sd,prob,alternate,prior,scenarios):
 n=350000
 z=rng.normal(size=(n,len(times)))
 miss=rng.random(z.shape)>prob
 i,j=alternate
 miss[:,j]=~miss[:,i]
 def race(gain,err):
  t=times+gain+sd*err*z+miss*1000
  return np.bincount(t.argmin(1),minlength=len(times))/n
 p=race(0,1)
 out=[]
 for gain,err in scenarios:
  q=race(np.array(gain),np.array(err))
  v=prior*q/p
  out.append(v/v.sum())
 print('scenarios',np.array(out).round(4),'weighted',np.average(out,weights=[.27,.50,.23],axis=0).round(4))
# After 200 fly the projected 200 medley was ~128.1. Actual Zidi 126.10,
# Yiting 127.99, Narita 130.40. Vary how strongly the residual transfers
# to the 400: .23 to .58 correlation for Zidi, allow for fatigue.
update(np.array([270.43,274.59,273.41,275.85,278.33,280.6]),np.array([1.98,2.4,2.13,2.45,2.35,2.75]),
 [.99,.72,.28,.96,.8,1],(1,2),np.array([.854,.049,.024,.060,.008,.005]),[
 ([-.79,0,.13,.06,0,0],[.983,1,.98,.98,1,1]),
 ([-1.71,0,.32,.11,0,0],[.91,1,.94,.94,1,1]),
 ([-2.42,0,.48,.21,0,0],[.84,1,.89,.89,1,1])])
# Ohashi shared 100 gold. The signal is limited without precise timing.
update(np.array([127.49,128.88,129.30,130.32,130.51,130.14,130.69]),np.array([.85,.94,.87,1.12,1.12,1.01,1.14]),
 [.994,.82,.18,.94,.94,.904,1],(1,2),np.array([.808,.131,.004,.021,.011,.018,.007]),
 [([x,0,0,0,0,0,0],[sd,1,1,1,1,1,1]) for x,sd in [(-.03,.996),(-.135,.956),(-.245,.90)]])
# 235 and 240. Small changes in expected goals applied to the prior.
def wd(x,y):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(x),pmf(y))
 return np.array([np.tril(scores,-1).sum(),np.triu(scores,1).sum(),np.trace(scores)])
# Rice the key loss, Palmer and Rashford material attacking depth.
# Depth players McGrath and Vale out. Lawal still listed. Parrott rested.
for s in [.5,1,1.5]:
 print('Spain England draw',s,([.412,.323,.265]+wd(1.465+.100*s,1.246-.079*s)-wd(1.465,1.246)).round(4))
 print('Israel Ireland draw',s,([.377,.36,.263]+wd(1.387+.004*s,1.349-.009*s)-wd(1.387,1.349)).round(4))
# 247. Incorporate the Dimarco and Cristante withdrawals against Belgium and
# in Turkey. The earlier team announcements are included in prior forecasts.
def group(s,n=360000):
 rng=np.random.default_rng(20260921)
 fixtures=[(1,2,1.687-.055*s,1.099+.034*s),(3,0,1.126,1.854),
           (3,1,1.34+.039*s,1.38-.047*s),(2,0,1.116,1.90)]
 pts,gf,ga,away=[np.zeros((n,4),dtype='int16') for _ in range(4)]
 duels=[]
 for i,j,x,y in fixtures:
  a=rng.poisson(x,n)
  b=rng.poisson(y,n)
  gf[:,i]+=a;gf[:,j]+=b;ga[:,i]+=b;ga[:,j]+=a;away[:,j]+=b
  pi=(a>b)*3+(a==b);pj=(a<b)*3+(a==b)
  pts[:,i]+=pi;pts[:,j]+=pj
  duels.append((i,j,a,b,pi,pj))
 tied=pts==pts.max(axis=1,keepdims=True)
 # Rank head-to-head where tied teams have actually met.
 hp,hd,hf=[np.zeros_like(pts) for _ in range(3)]
 for i,j,a,b,pi,pj in duels:
  valid=tied[:,i]&tied[:,j]
  hp[:,i]+=valid*pi;hp[:,j]+=valid*pj
  hd[:,i]+=valid*(a-b);hd[:,j]+=valid*(b-a)
  hf[:,i]+=valid*a;hf[:,j]+=valid*b
 for metric in (hp,hd,hf,gf-ga,gf,away):
  tied&=metric==np.where(tied,metric,-100).max(axis=1,keepdims=True)
 return (tied/tied.sum(axis=1,keepdims=True)).mean(axis=0)
base=group(0.)
for s in [.5,1.,1.5]:
 print("France Italy Belgium Turkey",s,([.481,.24,.128,.151]+group(s)-base).round(4))
