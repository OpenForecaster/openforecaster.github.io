"""Possible Al Jazeera transfer summaries in pounds, including a common
approach to counting bonuses. The distribution is conditional on news,
not a claim that the proposed moves have been completed.
"""
import numpy as np
rng=np.random.default_rng(20260825)
n=250000
def estimate(pc,pb,report):
    gross=rng.random(n)<report
    enzo=rng.random(n)<pc
    barcola=rng.random(n)<pb
    # City initial offer said to be below target. PSG seeking over EUR 140m
    # with Liverpool working on the structure and unwilling to pay in full.
    e=(rng.normal(119.4,4.6,n)-(~gross)*rng.uniform(1,13,n))*enzo
    b=(rng.normal(121.35,5.6,n)-(~gross)*rng.uniform(3,14,n))*barcola
    # Lower probability of Alvarez going to England as Spain preferred.
    j=(rng.normal(124,14,n)-(~gross)*rng.uniform(6,16,n))*(rng.random(n)<.081)
    r=rng.normal(117,.53,n)
    a=rng.normal(116,.5,n)
    pr=np.bincount(np.argmax([r,e,b,a,j],axis=0),minlength=5)/n
    print(pc,pb,report,pr.round(4))
    return pr
print('P Enzo moves, P Barcola moves, P includes bonuses. Top fee Rogers, Fernandez, Barcola, Anderson, Alvarez')
p=.25*estimate(.51,.79,.47)+.50*estimate(.74,.90,.62)+.25*estimate(.91,.975,.76)
print('mean',p.round(4))
