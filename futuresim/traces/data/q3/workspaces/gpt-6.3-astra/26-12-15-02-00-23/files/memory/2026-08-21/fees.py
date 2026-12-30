"""Sensitivity of the highest reported English fee to uncertain completion and bonus treatment.
Prices in GBP millions. Irish Times / Sky on £116m for Anderson and prior £117m Rogers report.
Aug 21 RMC via CulturePSG quotes €130-150m as the plausible range for Barcola, with lower originating bid. BBC Aug 20 says Chelsea told Enzo he is no longer for sale. City still interested.
"""
import numpy as np
rng=np.random.default_rng(20260821)
n=180000
def estimate(pc,pb,report):
    # Fees after signing can be below the asking price if only the guaranteed price counts.
    gross=rng.random(n)<report
    enzo=rng.random(n)<pc
    barcola=rng.random(n)<pb
    e=(rng.normal(120.5,4,n)-(~gross)*rng.uniform(4,17,n))*enzo
    b=(rng.normal(119.1,5.6,n)-(~gross)*rng.uniform(3,14,n))*barcola
    r=rng.normal(117,.53,n)
    a=rng.normal(116,.5,n)
    pr=np.bincount(np.argmax([r,e,b,a],axis=0),minlength=4)/n
    print(pc,pb,report,pr.round(4))
    return pr
print('P Enzo moves, P Barcola moves, P includes bonuses. Top fee Rogers, Fernandez, Barcola, Anderson')
p=.25*estimate(.28,.69,.49)+.50*estimate(.55,.86,.61)+.25*estimate(.75,.95,.70)
print('mean',p.round(4))
