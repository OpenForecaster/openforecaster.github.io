"""Trinidad after day one. West Indies 239/5. Approximate the three remaining
innings and the first innings tail. Include wicket wear and common pitch and rain risk.
Assumptions are scenarios, not weather observations. Ignore the rare follow-on.
"""
import numpy as np
n=150000
def match(pak_bat=285,wi_bat=270,rain=40,tail=96):
    rng=np.random.default_rng(20260802)
    # Rain includes impact of slow over rates and allows for make-up overs.
    overs=360-rng.gamma(1.7,rain/1.7,n)
    pitch=rng.normal(0,.122,n)
    def performance(mean,shape):
        return rng.gamma(shape,mean/shape,n)*np.exp(pitch-.0075)
    def rate(mean):
        return mean*np.exp(.35*pitch+rng.normal(0,.122,n))
    extra=performance(tail,4)
    west1=239+extra
    pk1=performance(pak_bat,10)
    west2=performance(wi_bat*.94,10)
    pk2=performance(pak_bat*.83,10)
    # Allow for an aggressive declaration to get a result, but with WI 1–0 up.
    lead=west1-pk1
    west2=np.minimum(west2,np.maximum(35.,rng.normal(395,30,n)-lead))
    need=lead+west2
    remaining=overs-extra/rate(3.21)-pk1/rate(3.24)-west2/rate(3.25)
    batting_time=np.minimum(np.maximum(need,0),pk2)/rate(3.15)
    wi=(remaining>=batting_time)&(need>pk2)
    pk=(remaining>=batting_time)&(need<=pk2)
    # Some chances of playing for the draw in a last-day match.
    print(pak_bat,wi_bat,rain,tail, 'WI, Pakistan, Draw', np.round([wi.mean(),pk.mean(),1-wi.mean()-pk.mean()],3))
for v in [(),(280,270,24,90),(305,275,60,101),(275,285,43,105),(295,260,44,86)]:match(*v)
