"""Q89. Subjective sector priors in thousands, using RBC/KPMG and Continuum.
Model three divergent scenarios for leisure rebound and seasonal corrections.
The payroll reference period precedes World Cup conclusion and late-July TPS expiry.
"""
import numpy as np
rng=np.random.default_rng(20260804)
n=250000
sectors=['Government','Financial activities','Trade, transportation, and utilities',
'Professional and business services','Leisure and hospitality','Manufacturing',
'Construction','Information','Private education and health services','Other services','Mining and logging']
def sim(means):
 sd=[29,12,22,23,29,14,14,10,26,10,4]
 jobs=rng.standard_t(8,(n,11))*.88*sd+means
 return np.bincount(jobs.argmin(axis=1),minlength=11)/n
a=sim([5,-7,4,10,23,3,7,-4,52,5,0])
b=sim([3,-12,0,6,-6,-6,3,-7,58,4,0])
c=sim([0,-11,0,5,13,-4,4,-5,50,5,0])
for row in [a,b,c]:print(row.round(3))
print(list(zip(sectors,(a*.30+b*.27+c*.43).round(4))))
