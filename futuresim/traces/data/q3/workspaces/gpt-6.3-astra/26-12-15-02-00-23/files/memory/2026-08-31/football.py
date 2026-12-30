"""August 31. Matchday four is the relevant time. AS and Cope list
Betis v Madrid on Friday, Athletic v Atletico Saturday and Valencia v
Barcelona Sunday before Alaves v Osasuna. Real and Barca have nine
points, goal differences +8 and +10. Atletico have seven with +4.
Barcelona ahead on discipline per Mundo Deportivo. Vary attacking
rates, confidence in lower-table Valencia and the Betis defence.
"""
import numpy as np
rng=np.random.default_rng(20260831)
n=250000
def table(mu):
    x=rng.poisson(mu,size=(n,6))
    f=x[:,::2]
    a=x[:,1::2]
    pts=np.array([9,9,7])+3*(f>a)+(a==f)
    gd=np.array([10,8,4])+f-a
    goals=np.array([12,10,7])+f
    # Barcelona currently leads Real Madrid on the first likely further tiebreak.
    discipline=rng.random(gd.shape)+np.array([.48,0,0])
    rank=10000*pts+50*gd+2*goals+discipline
    print('Chances of winning match',np.mean(f>a,axis=0).round(3))
    p=np.bincount(rank.argmax(axis=1),minlength=3)/n
    print('Barca Real Atletico',p.round(4))
    return p
ps=[table(m) for m in [[2.19,1.04,2.38,1.02,1.43,1.19],[2.5,.9,2.16,1.14,1.47,1.16],[2.78,.83,2.02,1.26,1.61,1.13]]]
print('Combined',np.average(ps,weights=[.24,.54,.22],axis=0).round(4))
