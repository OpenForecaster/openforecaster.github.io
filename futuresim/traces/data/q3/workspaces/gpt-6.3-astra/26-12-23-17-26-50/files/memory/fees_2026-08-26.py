"""172. Top reported PL fee (GBP millions), not team conditional on sale.
Benchmark article 558. Scenario estimates for unsigned transfers approximate
fee reporting uncertainty, including whether add-ons count in the headline.
See searches 161,163 Aug 26. The Times via Goal suggests 115m for Barcola.
Chelsea valuation 120m per BBC and article 272. No final fees confirmed.
"""
import numpy as np
rng=np.random.default_rng(20260826)
n=250000
names=['Morgan Rogers','Bradley Barcola','Enzo Fernández']
def sample(chances,terms):
    # Some reported fees exclude add-ons for both transfers.
    gross=rng.random(n)<terms
    barcola=np.where(rng.random(n)<.7,rng.triangular(104,114.5,120,n),rng.triangular(112,121,134,n)) - (~gross)*rng.uniform(3,10,n)
    # Mixed reports, including 130m EUR vs 120m GBP ask, ESPN 145m EUR previously
    enzo=np.where(rng.random(n)<.23,rng.triangular(105,113,122,n),rng.triangular(116,120.5,131,n)) - (~gross)*rng.uniform(3,10,n)
    b,e=chances
    fees=np.array([np.full(n,117.),barcola*(rng.random(n)<b),enzo*(rng.random(n)<e)])
    return np.bincount(fees.argmax(axis=0),minlength=3)/n
if __name__=='__main__':
    scenarios=[((.74,.69),.57),((.90,.85),.71),((.96,.94),.81)]
    out=np.array([sample(p,t) for p,t in scenarios])
    print(names,out.round(3),np.average(out,weights=[.2,.6,.2],axis=0).round(3))
