"""Sensitivity checks for the September 10 slate. Subjective scenario inputs."""
import numpy as np
from statistics import NormalDist
from math import exp, factorial
# Men's US Open remaining bracket. Local reports 457,1138,1263,2901.
# Hold .704 for Shelton in US semi. Zverev H2H 6-3, 5-0, 9-1.
def atp(z,s,zs,zt,ks=.317,kt=.431):
 p=[z*(s*zs+(1-s)*zt),s*(z*(1-zs)+(1-z)*(1-ks)),
    (1-s)*(z*(1-zt)+(1-z)*(1-kt)),(1-z)*(s*ks+(1-s)*kt)]
 assert abs(sum(p)-1)<1e-8
 print('Zverev Shelton Tiafoe Khachanov',np.round(p,4))
atp(.765,.704,.567,.724)
atp(.804,.704,.603,.754)
atp(.835,.704,.64,.78)
# 191. No pacers. Sprint finish more likely per Citius, slight premium
# for Wolfe and Hocker, Yihune in a fast race, more fitness uncertainty
# for Ingebrigtsen than on Sept 7. Event preview 191 #1,2. Entries #3.
names=['Ingebrigtsen','Hocker','Yihune','Wolfe','Fisher','Blanks','Ntakarutimana','Mehary','Kemboi','Young','Robinson','Krop']
fast=np.array([11,7,19,7,9,10,10,8,7,6,4,2])
kick=np.array([29,25,8,13,6,4,2,3,2,3,4,1])
for w in [.55,.70,.82]:
 a=w*kick/kick.sum()+(1-w)*fast/fast.sum()
 print('5000',w,dict(zip(names,a.round(3))))
# 199. City at United. 418,726,1127,761. Attack improvement and
# rest for starters vs tentative defensive display. Absolute changes small.
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for d in [.025,.05,.075]:
 print('City D United',np.round([.516,.24,.244]+wd(1.838,1.202+d)-wd(1.823,1.202),3))
# 200. Yomiuri ahead, Asahi slight lead additional poll, Kyodo level,
# LDP internal sentiment positive but independents heavily Tamaki.
for a in [1,2.5,4]:
 mu=.29*4+.26*a+.30*.45+.15*2
 print('Koja',a,[round(NormalDist(0,e).cdf(mu),3) for e in [4.5,5.25,6.0]])
# 208. London is 2029 only, three other bids eligible in both years.
# On prerequisite that a city wins one of the two, model how often
# it would get 2029, with some weight on Nairobi's additional prep time.
prior=np.array([.423,.276,.177,.124])
for b in [.45,.60,.75]:
 adj=prior*np.array([1,b*.8,b,b*.94])
 print('London Nairobi Rome Munich',np.round(adj/adj.sum(),3))
