"""Fees in millions of pounds. Al Jazeera Sport may report fees with or
without add-ons. A common bonus treatment for two incomplete transfers
preserves the dependence between their top-fee probabilities. The fees
reported for Rogers and Anderson are used as they stand.
"""
import numpy as np
rng=np.random.default_rng(20260823)
n=180000
def estimate(pc,pb,report):
    gross=rng.random(n)<report
    enzo=rng.random(n)<pc
    barcola=rng.random(n)<pb
    # Guardian has 120 asking, City value him lower. Jacobs and RMC reports
    # suggest a Barcola package of 140m euros or more, possibly with bonuses.
    e=(rng.normal(119.4,4.0,n)-(~gross)*rng.uniform(4,17,n))*enzo
    b=(rng.normal(121.35,5.1,n)-(~gross)*rng.uniform(3,14,n))*barcola
    r=rng.normal(117,.53,n)
    a=rng.normal(116,.5,n)
    pr=np.bincount(np.argmax([r,e,b,a],axis=0),minlength=4)/n
    print(pc,pb,report,pr.round(4))
    return pr
print('P Enzo moves, P Barcola moves, P includes bonuses. Top fee Rogers, Fernandez, Barcola, Anderson')
p=.25*estimate(.28,.75,.49)+.50*estimate(.52,.89,.61)+.25*estimate(.75,.955,.70)
print('mean',p.round(4))
