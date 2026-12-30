"""Sensitivity checks, September 22. Quotes, draws and results in daily notes.
Times, scoring rates, correlations, readiness and scenario weights estimated.
"""
import numpy as np
rng=np.random.default_rng(20260922)
n=260000
# 228. Coach reports 210 and 200 entry totals. Ri holds 14kg edge at
# previous Worlds. China has no entrant. Model total and loss of all attempts.
z=rng.standard_t(9,(n,6))
u=rng.random(z.shape)
w=[]
for gap,miss in [(9,.093),(12,.060),(14,.038)]:
 ready=u>[miss,.069,.10,.10,.11,.015]
 score=np.array([199.3+gap,199.3,194.,193.,191.5,189.])+z*[4.9,4.9,5.3,5.4,5.7,6.]
 w.append(np.bincount((score-500*(~ready)).argmax(1),minlength=6)/n)
print('Ri Chanu Fang Suthasini Luluk rest',np.round(w,4),np.average(w,weights=[.26,.5,.24],axis=0).round(4))
# 229. Qin entry not in the initial reports but explicitly named by AFP.
# Updates measured from Sep 21 forecast. Include mild uncertainty over recovery.
z=rng.normal(size=(n,9))
u=rng.random(z.shape)
def race(cold=0,qin=0):
 t=[127.35,128.88,129.30,130.32,130.51,130.14,130.69,128.32,128.63]+z*[.82,.94,.87,1.12,1.12,1.01,1.14,1.13,1.04]
 t[:,0]+=(u[:,5]<cold)*np.maximum(0,.71+.54*rng.normal(size=n))
 miss=u>[.994,.82,.18,.94,.94,.904,1,qin,.08 if qin else 0]
 miss[:,2]=~miss[:,1]
 # China limited to two entries. Use Wang as more likely to stay.
 miss[:,4]|=~miss[:,7]
 miss[:,3]|=~miss[:,8]
 return np.bincount((t+1000*miss).argmin(1),minlength=9)/n
base=race()
r=[]
for cold,qin in [(.14,.20),(.29,.4),(.45,.7)]:
 v=np.array([.843,.109,.003,.017,.009,.014,.005,0.,0.])+race(cold,qin)-base
 r.append(v)
print('Ohashi Watanabe Fukasawa Wang Yu Mak field Qin Dong',np.round(r,4),np.average(r,weights=[.35,.46,.19],axis=0).round(4))
# 236. Madrid already accounted for. Recent four podiums out of five
# and two Baku wins improve Verstappen's standing for this track.
p=np.array([.309,.193,.154,.144,.092,.077,.031])
for delta in [.12,.32,.5]:
 v=p*np.array([1.,.992,1,1,.97,1+delta,1])
 print('ANT NOR LEC RUS HAM VER rest',delta,(v/v.sum()).round(4))
# 241. Yamaguchi loss was team only. Estimate small form adjustment.
for decay in [0,.5,1.]:
 reach=np.cumprod([1,.96-.006*decay,.836-.028*decay,.425-.059*decay,.35-.034*decay])
 print('Sindhu R32 R16 QF SF F',decay,(-np.diff(np.r_[reach,0])).round(4))
# 242. Rachel Arnold not in the singles draw. Chan is fifth seed.
# 243. Model top four as occupying separate quarters and 1 vs 3, 2 vs 4
# sides. Shuffle 5-8 across quarters. PLAUSIBLE rankings after top four
# approximated. 16-slot model with early upset risk for top contenders.
def squash(power,defense,n=180000):
 rank=np.array([18.,24.,29.,38.,44.,48.,51.,58.,65.,72.,85.,100.,122.,143.,172.,194.])
 merit=power*(-np.log(rank))+np.array([defense,0,.03,0,.04,0,.18,0,0,.12,0,0,0,0,0,0])
 m=merit+rng.normal(0,.19,(n,len(rank)))
 x=np.arange(n)
 def duel(a,b):
  ta=m[x,a];tb=m[x,b]
  return np.where(rng.random(n)<1/(1+np.exp(tb-ta)),a,b)
 # two semis from four quarters. Aggregate survivors of R32 into R16.
 s=np.array([0,2,1,3])
 others=np.argsort(rng.random((n,4)),axis=1)+4
 a=np.argsort(rng.random((n,4)),axis=1)+12
 b=np.argsort(rng.random((n,4)),axis=1)+8
 q=[duel(duel(s[i],a[:,i]),duel(others[:,i],b[:,i])) for i in range(4)]
 f1=duel(q[0],q[1]);f2=duel(q[2],q[3])
 return np.bincount(duel(f1,f2),minlength=len(rank))/n
y=[squash(p,d) for p,d in [(1.05,0.),(1.42,.05),(1.72,.10)]]
print('Ng Singh Zaman Chotrani Irfan Lau Tsukue Leung',np.round(np.array(y)[:,:8],4))
print('squash mean',np.mean(y,axis=0).round(4))
# 247. Mbappe illness, less than four days to Turkey and six to Belgium.
# Work with penalty for missing minutes relative to a strong replacement.
def group(s,n=290000):
 rng=np.random.default_rng(20260922)
 fixtures=[(1,2,1.632,1.133),(3,0,1.126+.01*s,1.854-.108*s),
           (3,1,1.379,1.333),(2,0,1.116+.003*s,1.90-.042*s)]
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
for s in [.35,1.,1.65]:
 print("France Italy Belgium Turkey",s,([.487,.220,.135,.158]+group(s)-base).round(4))
# 249. Independent AP report again features Lekjaa, plus public support
# for Mansouri. Shift PAM plurality up a little and split more evenly.
for pam,f in [(.465,.52),(.495,.605),(.52,.67)]:
 print('Lekjaa Mansouri Baraka Chouki Benkirane',np.array([pam*f,pam*(.98-f),*((1-pam)*np.array([.43*.87,.35*.86,.19*.89]))]).round(4))
# 227. Sep 20 Al Jazeera article near its end names a second protester
# needing surgery, although the operation has yet to take place.
for factor in (1.45,1.9,2.4):
 x=np.array([.861,.051*factor,.046,.042])
 print('Naouar Henchiri Boughdiri Channoufi',factor,(x/x.sum()).round(4))
