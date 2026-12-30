"""Trinidad after day two: WI 344, Pakistan 266/2, batting quickly on a good pitch.
Simulate the three remaining days. Allow for variable weather, common pitch conditions
and Pakistan declaring with a large lead. Run rate and wicket yields are estimates.
"""
import numpy as np
n=150000
def match(tail=230,wi_bat=296,pk_bat=245,rain=34):
    rng=np.random.default_rng(20260803)
    overs=270-rng.gamma(1.7,rain/1.7,n)
    pitch=rng.normal(0,.122,n)
    def performance(mean,shape):
        return rng.gamma(shape,mean/shape,n)*np.exp(pitch-.0075)
    def rate(mean):
        return mean*np.exp(.35*pitch+rng.normal(0,.125,n))
    extra=np.minimum(performance(tail,7.2),rng.normal(320,25,n))
    west1=344
    pk1=266+extra
    west2=performance(wi_bat,9)
    pk2=performance(pk_bat,9.5)
    lead=west1-pk1
    need=lead+west2
    remaining=overs-extra/rate(3.64)-west2/rate(3.15)
    batting_time=np.minimum(np.maximum(need,0),pk2)/rate(3.55)
    wi=(remaining>=batting_time)&(need>pk2)
    pk=(remaining>=batting_time)&(need<=pk2)
    print(tail,wi_bat,pk_bat,rain, 'WI, Pakistan, Draw', np.round([wi.mean(),pk.mean(),1-wi.mean()-pk.mean()],3))
for v in [(),(205,300,235,20),(225,325,260,55),(235,265,239,32),(200,278,235,40)]:match(*v)
