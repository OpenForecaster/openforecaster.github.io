"""Model August 22-23 sports using only August 20 data.
Odds in outcome order favorite, draw, away or second team. Hurdles and sprint times
are judgments of central form, not measured season bests. Vary performance noise.
"""
import numpy as np
rng=np.random.default_rng(20260820)
def match(prices,base,weight):
 implied=1/np.array(prices)
 fair=implied/implied.sum(axis=1,keepdims=True)
 blended=(1-weight)*fair.mean(axis=0)+weight*np.array(base)
 print('No margin',fair.round(3),'blend',blended.round(3))
match([[1+4/11,5,8],[1+100/270,4.90,9],[1+100/260,5,8]],[.623,.222,.155],.23)
match([[2.3,3.3,3.1],[2.35,3.40,3.17],[2.30,3.4,3.15]],[.444,.284,.272],.25)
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
 [46.79,46.90,47.66,47.84,47.80,47.96,48.01,48.20,48.51],
 [.334,.38,.43,.43,.46,.49,.43,.45,.5],.17,.026)
# Alfred undefeated. Jefferson-Wooden only loss to Alfred over 200, won here last year.
track(['Alfred','Jefferson-Wooden','Richardson','Tina Clayton','Jackson','Tia Clayton','Lyston','Hobbs','Swoboda'],
 [10.767,10.775,10.849,10.904,10.916,10.928,11.02,11.06,11.04],
 [.076,.084,.101,.082,.084,.089,.092,.09,.089],.036,.016)
