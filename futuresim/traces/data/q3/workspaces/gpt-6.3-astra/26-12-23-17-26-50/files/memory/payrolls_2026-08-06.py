"""Q89. Subjective sector priors in thousands, using RBC/KPMG, Continuum and July ADP and ISM, Challenger August 6 and Continuum forecast.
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
 # Revelio RPLS shows leisure led losses and retail also fell. Manufacturing strong.
 # Use modest shifts in the expected BLS change, in thousands, since
 # RPLS sectors and ADP correlate. These are assumptions, not RPLS counts.
 rpls=rng.triangular(.25,.85,1.9,(n,1))
 means+=rpls*np.array([-1.,0.,-4.,0.,-9.,5.,0.,-1.,2.,0.,0.])
 sd=[34,13,22,24,28,14,14,11,26,10,4]
 jobs=rng.standard_t(8,(n,11))*.88*sd+means
 return np.bincount(jobs.argmin(axis=1),minlength=11)/n
a=sim([10,-7,9,10,25,5,5,-5,52,5,-5])
b=sim([2,-12,0,3,-6,-2,3,-8,58,4,0])
c=sim([1,-11,0,4,13,0,4,-6,50,5,0])
for row in [a,b,c]:print(row.round(3))
print(list(zip(sectors,(a*.30+b*.27+c*.43).round(4))))
