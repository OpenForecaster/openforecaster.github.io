"""Third Test. ECB lists 15, with Carse and Fisher out. Relative wicket
rates carried from August 31. BBC and Cricket Paper on possible rest for
Archer, Atkinson, Tongue before six Sri Lanka white-ball games. Examine
no, limited, appreciable and high rotation. Archer, Tongue, Atkinson
and Baker are now confirmed in the T20I squad for the Sep 15 match series.
Allow some increased rest for them and less for Robinson. Average scenarios and split ties.
"""
import numpy as np
rng=np.random.default_rng(20260904)
names=['Tongue','Robinson','Archer','Atkinson','Bashir','Baker','Cook','Lawrence']
mu=np.array([.262,.326,.277,.167,.179,.192,.198,.021])
n=100000
def model(probs):
    subs=rng.choice(4,size=n,p=probs)
    sel=np.tile([1,1,1,1,0,0,0,1],(n,1))
    omit=np.argsort(rng.exponential(size=(n,4))/np.array([.264,.039,.349,.348]),axis=1)
    add=np.argsort(rng.exponential(size=(n,3))/np.array([.338,.321,.341]),axis=1)
    for k in range(3):
        q=subs>k
        sel[q,omit[q,k]]=0
        sel[q,4+add[q,k]]=1
    assert (sel.sum(axis=1)==5).all()
    r=rng.gamma(mu*20,1,(n,8))*sel
    cp=(r/r.sum(axis=1)[:,None]).cumsum(axis=1)
    cnt=np.zeros_like(sel)
    for k in range(10):
        win=(rng.random((n,1))>cp).sum(axis=1)
        cnt[np.arange(n),win]+=rng.random(n)<.98
    tied=cnt==cnt.max(axis=1)[:,None]
    winners=(tied/tied.sum(axis=1)[:,None]).mean(axis=0)
    print('Selection',sel.mean(axis=0).round(3),'Wickets',winners.round(4))
    return winners
p=np.average([model(m) for m in [[.60,.31,.075,.015],[.36,.34,.22,.08],[.17,.23,.33,.27]]],weights=[.16,.545,.295],axis=0)
print('Third Test',dict(zip(names,p.round(4))))
