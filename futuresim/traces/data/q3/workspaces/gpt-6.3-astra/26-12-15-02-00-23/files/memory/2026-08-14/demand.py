"""Japan Q2 GDP. Sensitivity to alternative nowcasts and criterion granularity.
All growth contributions expressed in percentage points, domestic includes inventory reduction.
MaceNews places both at +0.3pp. Reuters poll net exports +0.3pp, total 0.5%, JRI total 0.4%, ESP +0.42%.
"""
import numpy as np
rng=np.random.default_rng(20260814)
n=240000
def estimate(dom,net,top=.82):
    # Forecast q/q consumption .5% and investment .4%. Shares approximate.
    consumption=.54*rng.normal(.5,.205,n)
    capex=.165*rng.normal(.4,.51,n)
    external=rng.normal(net,.111,n)
    stocks=rng.normal(dom-.27-.066-.05,.117,n)
    rest=rng.normal(.05,.074,n)
    domestic=consumption+capex+stocks+rest
    main=(domestic>external)
    sub=np.stack([external,consumption,capex,stocks,rest],axis=1).argmax(1)
    result=(1-top)*np.bincount(sub,minlength=5)/n
    result[0]+=top*(1-main.mean())
    result=np.insert(result,1,top*main.mean())
    print(dom,net,top,'net domestic consumption capex stocks rest',result.round(3))
    return result
mix=.4*estimate(.29,.275)+.35*estimate(.20,.294)+.25*estimate(.19,.242)
print('mix',mix.round(4))
