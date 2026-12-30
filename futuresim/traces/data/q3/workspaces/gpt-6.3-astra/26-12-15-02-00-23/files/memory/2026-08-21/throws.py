"""Sensitivity to Lausanne for the Asian Games and Budapest. Reported season bests,
previous meeting results and actuals from local article 1594 and the July 31 review.
Blend one extra observation with prior expectations for a competition best. Fit
prior latent location with a Gaussian maximum model. Each draw uses meet form in metres.
"""
import numpy as np
rng=np.random.default_rng(20260821)
n=180000
# Expected best given participation, then new distances, not career or season bests.
obs=np.array([88.14,88.05,86.69])
for names,prior,idx in [
 (['Pathirage','Weber','Peters','Chopra','Walcott'],[.341,.293,.123,.110,.039],[0,3,2]),
 (['Pathirage','Chopra','Nadeem','Rohit','Yash Vir'],[.574,.272,.07,.034,.028],[0,1])]:
    print(names)
    p=np.r_[prior,np.repeat((1-sum(prior))/3,3)]
    noise=rng.normal(size=(n,len(p)))
    def score(data):
        return np.bincount(data.argmax(axis=1),minlength=len(p))/len(data)
    mu=.4*np.log(p)
    for k in range(10):
        mu+=.42*np.log(p/score(noise+mu))
    result=[]
    print('base',score(noise+mu)[:5].round(4))
    for sd,weight in [(2.4,.15),(2.15,.22),(2.55,.34)]:
        expected=np.array([88.,85.9,85.6])
        diff=obs-expected
        diff-=.45*np.mean(diff)
        strength=mu.copy()
        strength[idx]+=weight*diff[:len(idx)]/sd
        s=score(noise+strength)
        print(sd,weight,s[:5].round(4))
        result.append(s)
    print('mean',np.mean(result,axis=0)[:5].round(4))
