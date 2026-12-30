"""A headline gross fee vs an initial fee. Al Jazeera Sport 398 gives £123m
and £106m for Barcola, with the full package used in the headline. Story
347 quotes the earlier £120m asking price for Fernandez. The Mirror's £130m
story describes a possible negotiating position. Simulate three sets of
assumptions on how these amounts will translate to the final fee coverage.
"""
import numpy as np
rng=np.random.default_rng(20260829)
n=200000
def estimate(report,flat,high):
    overall=rng.random(n)<report
    bfull=overall & (rng.random(n)<.975)
    b=rng.normal(123,.45,n)-(~bfull)*rng.normal(17,.55,n)
    # A range for the still unknown total and guaranteed consideration.
    e=rng.normal(rng.choice([116,120,128],n,p=[.065,.935-high,high]),1.85,n)
    e-=(~overall)*(rng.random(n)>flat)*rng.uniform(4,14,n)
    # Alvarez absent at Sevilla but refusing England per Ornstein and local 562.
    j=(rng.normal(120,12,n)-(~overall)*rng.uniform(4,14,n))*(rng.random(n)<.066)
    r=rng.normal(117,.44,n)
    a=rng.normal(116,.45,n)
    e+=(np.rint(e)==np.rint(b))*.48
    pr=np.bincount(np.argmax([r,e,b,a,j],axis=0),minlength=5)/n
    print(report,flat,high,pr.round(4))
    return pr
print('Full packages, Enzo flat given initial fees, high fee weight. Rogers, Fernandez, Barcola, Anderson, Alvarez')
p=.25*estimate(.66,.38,.32)+.50*estimate(.827,.54,.48)+.25*estimate(.95,.65,.59)
print('mean',p.round(4))
