"""Q89. Subjective sector priors in thousands, using RBC/KPMG, Continuum and July ADP (released Aug 5).
Model three divergent scenarios for leisure rebound and seasonal corrections.
The payroll reference period precedes World Cup conclusion and late-July TPS expiry.
"""
import numpy as np
rng=np.random.default_rng(20260805)
n=250000
sectors=['Government','Financial activities','Trade, transportation, and utilities',
'Professional and business services','Leisure and hospitality','Manufacturing',
'Construction','Information','Private education and health services','Other services','Mining and logging']
def sim(means):
 # ADP measures private employers. Leave government untouched. ADP data often
 # diverge from BLS sector changes. Allow for weak to moderate signal.
 adp=np.array([0,10,-8,9,-11,2,1,5,36,6,-6])
 w=rng.triangular(.08,.27,.54,(n,1))
 w=w*np.array([0,1,1,1,1,1,1,1,1,1,1])
 means=(1-w)*means+w*adp
 sd=[29,12,22,23,29,14,14,10,26,10,4]
 jobs=rng.standard_t(8,(n,11))*.88*sd+means
 return np.bincount(jobs.argmin(axis=1),minlength=11)/n
a=sim([5,-7,4,10,23,3,7,-4,52,5,0])
b=sim([3,-12,0,6,-6,-6,3,-7,58,4,0])
c=sim([0,-11,0,5,13,-4,4,-5,50,5,0])
for row in [a,b,c]:print(row.round(3))
print(list(zip(sectors,(a*.24+b*.34+c*.42).round(4))))
