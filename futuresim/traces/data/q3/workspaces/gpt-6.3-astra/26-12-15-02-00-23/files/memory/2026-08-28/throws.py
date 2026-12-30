# 28 August. Zurich Pathirage 92.07 and Peters 86.93. Chopra did not enter.
# As in Lausanne use a partially pooled residual. One meet is a noisy signal.
"""Sensitivity to Zurich for the Asian Games and Budapest. Input distances from
local article 862. Start with the August 21 probabilities incorporating Lausanne.
Blend one extra observation with prior expectations for a competition best. Fit
prior latent location with a Gaussian maximum model. Each draw uses meet form in metres.
"""
import numpy as np
rng=np.random.default_rng(20260828)
n=180000
# Expected best given participation, then new distances, not career or season bests.
obs=np.array([92.07,86.93])
for names,prior,idx in [
 (['Pathirage','Weber','Peters','Chopra','Walcott'],[.317,.285,.131,.140,.038],[0,2]),
 (['Pathirage','Chopra','Nadeem','Rohit','Yash Vir'],[.532,.323,.066,.032,.026],[0])]:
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
        expected=np.array([88.20,85.9])
        diff=obs-expected
        diff-=.28*np.mean(diff)
        strength=mu.copy()
        strength[idx]+=weight*diff[:len(idx)]/sd
        s=score(noise+strength)
        print(sd,weight,s[:5].round(4))
        result.append(s)
    print('mean',np.mean(result,axis=0)[:5].round(4))
