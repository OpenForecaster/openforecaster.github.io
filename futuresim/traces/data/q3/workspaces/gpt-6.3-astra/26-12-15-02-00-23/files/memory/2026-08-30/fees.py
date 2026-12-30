"""August 30. AJ 346 describes Barcola as second most expensive PL signing, consistent with counting add-ons. Enzo has competing reports on his potential fee."""
import numpy as np
rng=np.random.default_rng(20260830)
n=200000
def estimate(report,flat,high):
    overall=rng.random(n)<report
    bfull=overall & (rng.random(n)<.975)
    b=rng.normal(123,.45,n)-(~bfull)*rng.normal(17,.55,n)
    # A range for the still unknown total and guaranteed consideration.
    e=rng.normal(rng.choice([116,120,128],n,p=[.065,.935-high,high]),1.85,n)
    e-=(~overall)*(rng.random(n)>flat)*rng.uniform(4,14,n)
    # Alvarez back in training. Interest reportedly remains from Arsenal.
    j=(rng.normal(120,12,n)-(~overall)*rng.uniform(4,14,n))*(rng.random(n)<.052)
    r=rng.normal(117,.44,n)
    a=rng.normal(116,.45,n)
    e+=(np.rint(e)==np.rint(b))*.48
    pr=np.bincount(np.argmax([r,e,b,a,j],axis=0),minlength=5)/n
    print(report,flat,high,pr.round(4))
    return pr
print('Full packages, Enzo flat given initial fees, high fee weight. Rogers, Fernandez, Barcola, Anderson, Alvarez')
p=.25*estimate(.78,.38,.30)+.5*estimate(.925,.54,.43)+.25*estimate(.993,.65,.58)
print('mean',p.round(4))
