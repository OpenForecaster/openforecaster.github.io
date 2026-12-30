"""More inexperienced Pakistan lineup, expected to face a moving ball. Adjust opening bowlers up slightly and consider pace-heavy selection."""
import numpy as np
rng=np.random.default_rng(831)
names=['Tongue','Robinson','Archer','Atkinson','Bashir','Baker','Cook','Carse','Lawrence']
mu=np.array([.262,.326,.277,.167,.179,.192,.198,.209,.021])
n=180000
for spin,rest in [(.09,.27),(.26,.46),(.42,.60)]:
    keep=rng.random(n)<spin
    rotate=rng.random(n)<rest
    sel=np.tile([1,1,1,1,0,0,0,0,1],(n,1))
    omit=np.argsort(rng.exponential(size=(n,4))/np.array([.19,.115,.31,.385]),axis=1)
    sel[keep,omit[keep,0]]=0
    sel[keep,4]=1
    sel[rotate,omit[rotate,keep[rotate].astype(int)]]=0
    sel[rotate,rng.choice([5,6,7],rotate.sum(),p=[.51,.34,.15])]=1
    assert (sel.sum(axis=1)==5).all()
    r=rng.gamma(mu*20,1,(n,9))*sel
    cp=(r/r.sum(axis=1)[:,None]).cumsum(axis=1)
    cnt=np.zeros_like(sel)
    for k in range(10):
        win=(rng.random((n,1))>cp).sum(axis=1)
        cnt[np.arange(n),win]+=rng.random(n)<.98
    tied=cnt==cnt.max(axis=1)[:,None]
    winners=(tied/tied.sum(axis=1)[:,None]).mean(axis=0)
    print(spin,rest,dict(zip(names,winners.round(4))))
