"""Use the Aug 23 form scenarios, with lower assumed Tiafoe benefits
after treatment in the Cincinnati final and mixed withdrawal. There is
no report that he has pulled out of singles.
"""
import numpy as np
rng=np.random.default_rng(20260825)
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

for nas,ft,weight in [(.008,-.03,.22),(.018,.017,.50),(.035,.05,.28)]:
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
