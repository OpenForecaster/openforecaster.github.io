"""Estimate sensitivity of Budapest throws forecasts to the new elimination format.
Reuters Aug 20 says two opening attempts, then 6/4 athlete cuts. Model both
4 and 6 total throws. Fit latent form using prior win weights under six throws.
Last three slots approximate the remainder of an eight-person field.
"""
import numpy as np
rng=np.random.default_rng(20260820)
n=90000
ids=np.arange(n)
def compare(prior,noise=.64,foul=.19):
    p=np.r_[prior,np.repeat((1-sum(prior))/3,3)]
    form=rng.normal(size=(n,8,1))*noise
    attempts=form+rng.standard_normal((n,8,6))
    attempts[rng.random(attempts.shape)<foul]=-100
    best=attempts.max(axis=2)
    def score(a):return np.bincount(a.argmax(axis=1),minlength=8)/n
    mu=.4*np.log(p)
    for k in range(10):
        mu+=.4*np.log(p/score(best+mu))
    def cut(t1,t2,t3):
        data=attempts+mu[None,:,None]
        active=np.ones((n,8),dtype=bool)
        for t,keep in [(t1,6),(t2,4)]:
            now=data[:,:,:t].max(axis=2)
            now[~active]=-999
            active[ids[:,None],now.argsort(axis=1)[:,:8-keep]]=False
        final=data[:,:,:t3].max(axis=2)
        final[~active]=-999
        return score(final)
    print('Base and three formats for 5 leading estimates')
    for s in [score(best+mu),cut(2,3,4),cut(2,4,5),cut(2,4,6)]:print(s[:5].round(4))
compare([.615,.141,.057,.039,.032])
compare([.348,.296,.120,.107,.038])
