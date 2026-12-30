# 28 August. Mirror says £130m new asking vs previously £120m, Sky unconfirmed.
# More weight high side, less weight Alvarez at Arsenal, Barcola £100+20 remains.
"""The transfer destinations resolved August 27. The Guardian, ESPN, the
Independent and the Irish Times give Barcola roughly £100m plus £20m.
TyC Sports via Foot Mercato and Chelsea Chronicle report a £120m
Fernández agreement but details are unconfirmed. AJ used up-to fees
for Anderson and £117m for Rogers. Explore source conventions.
"""
import numpy as np
rng=np.random.default_rng(20260828)
n=250000
def estimate(report,flat):
    overall=rng.random(n)<report
    # In some cases, the Al Jazeera summaries will choose the initial fee
    # for Barcola even where other, less explicit packages are used.
    bfull=overall & (rng.random(n)<.85)
    b=rng.normal(120,.99,n)-(~bfull)*rng.normal(19.5,1.3,n)
    # A range for the still unknown total and guaranteed consideration.
    e=rng.normal(rng.choice([115,120,127],n,p=[.085,.505,.41]),2.12,n)
    e-=(~overall)*(rng.random(n)>flat)*rng.uniform(4,14,n)
    # Rival transfer possible but Spanish preference plus player swaps.
    j=(rng.normal(119,11,n)-(~overall)*rng.uniform(5,15,n))*(rng.random(n)<.148)
    r=rng.normal(117,.44,n)
    a=rng.normal(116,.45,n)
    # When rounded sums are equal, split with an edge to the larger guarantee.
    e+=(np.rint(e)==np.rint(b))*.48
    pr=np.bincount(np.argmax([r,e,b,a,j],axis=0),minlength=5)/n
    print(report,flat,pr.round(4))
    return pr
print('Full packages, Enzo flat given initial fees. Highest fee Rogers, Fernandez, Barcola, Anderson, Alvarez')
p=.25*estimate(.42,.34)+.50*estimate(.68,.57)+.25*estimate(.9,.72)
print('mean',p.round(4))
