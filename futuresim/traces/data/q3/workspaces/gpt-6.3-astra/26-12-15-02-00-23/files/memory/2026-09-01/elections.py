"""One new Civey poll via Tagesspiegel, also reported in Welt. Compare Forsa, Insa and Civey with earlier polls and test late vote shifts."""
import numpy as np
rng=np.random.default_rng(20260901)
n=220000
parties=['CDU','Die Linke','AfD','Greens','SPD']
polls=np.array([[19,20,18,15,13],[18,22,18,16,12],[20,19,17,16,15],[19,21,18,17,12],[20,22,16,17,12],[18,18,19,16,13]])
mu=np.average(polls,axis=0,weights=[.355,.327,.218,.048,.03,.022])
print('Berlin weighted mean',mu)
pr=[]
for drift in [[0,0,0,0,0],[.45,-.1,-.15,0,.4],[.9,-.35,-.3,0,.5]]:
    x=rng.normal(mu+drift,[2.55,2.65,2.40,2.5,2.5],(n,5))
    p=np.bincount(x.argmax(axis=1),minlength=5)/n
    print(drift,dict(zip(parties,p.round(4))))
    pr.append(p)
print('Berlin mean',np.average(pr,axis=0,weights=[.3,.45,.25]).round(4))
