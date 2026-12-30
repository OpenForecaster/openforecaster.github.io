"""August 21 US Open men's odds. Confirmed withdrawal of Sinner.
Use vig sensitivity, a wrist-fitness model and Kalshi prices. Market odds per
DraftKings via Big Lead, Kalshi via Kalshi News. Treat UK tip as secondary.
"""
import numpy as np
rng=np.random.default_rng(20260821)
names=['Alcaraz','Zverev','Shelton','Djokovic','Fritz','Jodar','Fils','Auger-Aliassime','Medvedev','Fonseca','Mensik','Cobolli','Paul','Tiafoe','Nakashima','Musetti','De Minaur']
dp=1/(1+np.array([140,300,750,750,1000,1100,2200,2500,2500,3000,3000,3500,4000,4000,5000,5000,5000])/100)
def fair(beta,tail):
 p=dp**beta
 p=p/p.sum()*(1-tail)
 return np.r_[p[:5],1-p[:5].sum()]
def injury(probs):
 ws=np.array([.27,.09,.062,.036,.047,.172])
 out=0.
 for a,b in zip(probs,[0,.36,.83]):
    w=ws.copy()
    w[0]*=b
    out+=a*w/w.sum()
 return out
book=np.mean([fair(1,.08),fair(1.14,.085),fair(1.22,.065)],axis=0)
print('post-vig top 5 and field',book.round(4))
market=book.copy()
market[:2]=[.34,.21]
market[2:]*=.45/market[2:].sum()
for s in [[.012,.47,.518],[.03,.56,.41],[.07,.64,.29]]:
  own=injury(s)
  mix=.39*book+.32*market+.29*own
  print(s,'model',own.round(3),'combined',mix.round(3))
# Simulate tournament stage reached by the US players, conditional on a unique highest finish.
# This is a pre-draw approximation. R1 through R7 win chances decline against stronger opponents.
us=['Shelton','Fritz','Nakashima','Paul','Tiafoe','Tien','Michelsen','Kovacevic','Korda','Brooksby']
rates=np.array([[.934,.885,.802,.699,.60,.512,.463],[.932,.87,.79,.678,.568,.48,.438],
 [.877,.805,.639,.552,.487,.425,.385],[.87,.789,.595,.533,.46,.39,.353],
 [.868,.777,.586,.529,.456,.385,.339],[.825,.741,.541,.442,.397,.355,.318],
 [.74,.645,.488,.41,.329,.285,.245],[.59,.48,.37,.31,.259,.214,.19],
 [.635,.566,.425,.365,.298,.24,.21],[.566,.508,.42,.34,.29,.26,.23]])
# Include low-probability unseeded entrants and Americans who qualify.
rates=np.vstack([rates,np.tile([.427,.346,.258,.213,.169,.138,.100],(8,1))])
# Tilt for consecutive Masters deep runs and improved starting rank, with the amount uncertain.
for boost in [0,.03,.06]:
 rates2=rates.copy()
 rates2[2,:]+=boost
 n=100000
 wins=np.zeros((n,len(rates)),dtype=int)
 for k in range(7):
  wins+= (wins==k)&(rng.random(wins.shape)<rates2[:,k])
 best=(wins==wins.max(axis=1,keepdims=True))
 unique=best[best.sum(axis=1)==1].mean(axis=0)
 print('Unique best finish',dict(zip(us,unique.round(4))))
 print('Tied share',dict(zip(us,(best/best.sum(axis=1,keepdims=True)).mean(axis=0).round(4))))
