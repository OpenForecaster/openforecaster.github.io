"""172. Top reported PL fee (GBP millions), not team conditional on sale.
Benchmark article 558. Scenario estimates for unsigned transfers approximate
fee reporting uncertainty, including whether add-ons count in the headline.
See searches 161,163,172e. No agreement confirmed for either as of Aug 25.
"""
import numpy as np
rng=np.random.default_rng(20260825)
n=250000
names=['Morgan Rogers','Bradley Barcola','Enzo Fernández']
def sample(chances,terms):
    # Some reported fees exclude add-ons for both transfers.
    gross=rng.random(n)<terms
    barcola=rng.triangular(106,119.8,129,n) - (~gross)*rng.uniform(3,10,n)
    # Mixed reports, City c.103m bid vs 120 ask, ESPN 145m EUR bid
    enzo=np.where(rng.random(n)<.27,rng.triangular(103,114,122,n),rng.triangular(115,123.5,135,n)) - (~gross)*rng.uniform(3,10,n)
    b,e=chances
    fees=np.array([np.full(n,117.),barcola*(rng.random(n)<b),enzo*(rng.random(n)<e)])
    return np.bincount(fees.argmax(axis=0),minlength=3)/n
if __name__=='__main__':
    scenarios=[((.70,.66),.57),((.84,.80),.71),((.94,.91),.81)]
    out=np.array([sample(p,t) for p,t in scenarios])
    print(names,out.round(3),np.average(out,weights=[.2,.6,.2],axis=0).round(3))
