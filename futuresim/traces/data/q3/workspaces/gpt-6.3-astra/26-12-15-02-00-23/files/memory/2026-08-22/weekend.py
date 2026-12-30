"""Silesia. August 22. Use FloTrack updated list with White. Inputs are
estimated times on a typical day. Vary form noise as in previous forecasts.
"""
import numpy as np
rng=np.random.default_rng(20260822)
def track(names,mu,sd,form,fall):
    n=160000
    allp=[]
    for f in [.83,1,1.22]:
        z=rng.normal(mu,np.array(sd)*f,(n,len(mu)))
        z+=rng.normal(0,form*f,size=z.shape)
        z+=10*(rng.random(z.shape)<fall)
        p=np.bincount(z.argmin(axis=1),minlength=len(mu))/n
        allp.append(p)
    print(names,np.round(allp,3),np.average(allp,axis=0,weights=[.2,.55,.25]).round(4),sep='\n')
# Dos Santos is 3-0 against Warholm, season lead 46.48, Warholm 46.61 and 46.63 recently.
track(['dos Santos','Warholm','Nathaniel','Lima','Samba','Dean','Bassitt','Edlund','Nezir'],
 [46.776,46.925,47.66,47.84,47.80,47.96,48.01,48.20,48.51],
 [.334,.38,.43,.43,.46,.49,.43,.45,.5],.17,.026)
# AFP reports Jefferson-Wooden unbeaten at 100m since Paris. Alfred undefeated this season. Jefferson-Wooden only loss to Alfred over 200, won here last year.
track(['Alfred','Jefferson-Wooden','Richardson','Tina Clayton','White','Tia Clayton','Lyston','Hobbs','Swoboda'],
 [10.769,10.751,10.844,10.904,10.952,10.928,11.02,11.06,11.04],
 [.076,.084,.101,.082,.084,.089,.092,.09,.089],.036,.016)
