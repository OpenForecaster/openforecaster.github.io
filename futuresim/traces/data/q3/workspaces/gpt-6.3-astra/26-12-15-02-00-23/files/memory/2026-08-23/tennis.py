"""US Open mixed first day, given the draw. Heavy and TennisTemple confirm
two rounds on the listed date and the opponents. Scenario range reflects
Tiafoe's final in Cincinnati, where he received leg/back treatment.
We reserve mass for later rounds or no qualifying defeat.
"""
import numpy as np
def draw(p,q,pe,ps):
    # chances of 1R loss, Eala win in 1R, loss vs Eala or Svitolina if met.
    v=np.array([p,(1-p)*q*pe,(1-p)*(1-q)*ps])
    print('Raw',v.round(3),'cond.',(v/v.sum()).round(3))
    return .85*v/v.sum()+.15*v
mix=.26*draw(.35,.625,.375,.327)+.49*draw(.425,.565,.427,.367)+.25*draw(.49,.53,.469,.403)
print('Most likely eliminators',mix.round(4),mix.sum())
# Update US Open outright prices with vig uncertainty and Cincinnati final.
def price(lines,tails):
    imp=1/(1+np.array(lines)/100)
    return np.mean([(1-r)*imp**e/(imp**e).sum() for r,e in zip(tails,[1.,1.12,1.21])],axis=0)
men=price([195,350,700,800,1200,1400,1600,2500,2500,3000,3000,3000],[.154,.139,.118])
women=price([370,500,600,900,1000,1100,1500,1800,2000,2500,2500,3000,3000],[.214,.196,.165])
print('Adjusted Grandstand prices',men.round(3),women.round(3))
def revise(prior,f,market,w):
    p=np.array(prior)*np.array(f)
    p/=p.sum()
    return ((1-w)*p+w*np.r_[market,1-market.sum()]).round(4)
print('Alcaraz, Zverev, Djokovic, Shelton, Jodar, Fritz, Fils')
print(revise([.311,.18,.067,.082,.046,.061,.041,.212],[1,1,1,1,1,1,1.53,1],men[:7],.34))
print('Sabalenka Swiatek Gauff Rybakina Pegula')
print(revise([.190,.212,.161,.075,.114,.248],[1,.955,1.28,1,.97,1],women[[0,1,2,3,5]],.23))
rng=np.random.default_rng(20260823)
adjusted=np.zeros(5)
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

for nas,ft,weight in [(.008,.015,.28),(.018,.04,.5),(.035,.06,.22)]:
    p=rates.copy()
    p[2]+=nas
    p[4]+=ft
    n=135000
    wins=np.zeros((n,len(p)),dtype=int)
    for k in range(7):
        wins+= (wins==k)&(rng.random(wins.shape)<p[:,k])
    best=wins==wins.max(axis=1,keepdims=True)
    unique=best[best.sum(axis=1)==1].mean(axis=0)
    print('Unique best finish',dict(zip(us,unique.round(4))))
    adjusted+=weight*unique[:5]
pre=np.array([.288,.251,.155,.093,.109])
print('Blend',dict(zip(us[:5],(.67*adjusted+.33*pre).round(4))))
