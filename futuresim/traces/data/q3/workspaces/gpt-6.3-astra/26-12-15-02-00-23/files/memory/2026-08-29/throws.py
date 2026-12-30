"""Chopra's statement rules him out for the season, HT 867,1120.
Compare proportional reallocation with Gaussian meet performance
calibrated to yesterday's win probabilities. In Budapest add another
ranked entrant with the typical strength of a marginal qualifier.
In Japan allow one Indian replacement, probably Singh over Sachin Yadav.
"""
import numpy as np
rng=np.random.default_rng(829)
n=180000
def share(x):return np.bincount(x.argmax(axis=1),minlength=x.shape[1])/len(x)
def fit(p,noise):
    mu=.4*np.log(p)
    for k in range(13):
        mu+=.4*np.log(p/np.maximum(share(noise+mu),.0001))
    return mu
for event,names,prior in [
 ('Budapest',['Rumesh','Weber','Peters','Walcott','Thompson','Nadeem','Sachin','Chopra'],[.415,.246,.117,.031,.03,.025,.017,.119]),
 ('Asian Games',['Rumesh','Rohit','Nadeem','Singh','field1','field2','field3','Chopra'],[.629,.024,.05,.019,.006,.005,.004,.263])]:
    print(event,names)
    noise=rng.normal(size=(n,len(prior)))
    mu=fit(np.array(prior),noise)
    assert abs(sum(prior)-1)<1e-6
    print('base',share(mu+noise).round(3))
    print('renormalized',(np.array(prior[:-1])/(1-prior[-1])).round(3))
    results=[]
    for h in range(3):
        data=noise+mu
        if event=='Budapest':
            # Weber has thrown 90.40 but missed DL events. Allow for injury risk.
            data[:,7]=noise[:,7]+mu[6]
            data[rng.random(n)<[.025,.075,.15][h],1]=-100
        else:
            # Fresh 87.68 mark for Rohit, Yadav and Singh placed seventh and third at the CWG.
            data[:,1]+=[.24,.39,.55][h]
            data[:,7]=noise[:,7]+mu[3]-.10
            alt=rng.random(n)<[.15,.25,.35][h]
            data[alt,3]=-100
            data[~alt,7]=-100
            # Chance of a performance or participation problem for the favorite.
            data[rng.random(n)<[.027,.058,.099][h],0]=-100
        result=share(data)
        print(h,result.round(3))
        results.append(result)
    print('mean',np.mean(results,axis=0).round(4))
