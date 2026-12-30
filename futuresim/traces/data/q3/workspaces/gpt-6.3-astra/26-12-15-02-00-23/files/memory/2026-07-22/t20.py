"""Simulate the first Indian fifty in a series. Rates are subjective priors for the Harare matchup,
not observed scoring averages. A match with nobody reaching 50 passes the question on to the next.
Successive games assumed similar. Simulate strike changes and chases, ignore run-outs and weather.
"""
import numpy as np
rng=np.random.default_rng(20260722)
def sample(adj=1.0, junior=1., n=110000):
    players=['Abhishek Sharma','Vaibhav Sooryavanshi','Ishan Kishan','Shreyas Iyer','Tilak Varma','No. 6','No. 7','No. 8','No. 9','No. 10','No. 11','Prabhsimran Singh']
    # Post-survival strike rates. Mean runs per dismissal include risk in playing big shots early.
    rates=np.array([1.86,2.01,1.66,1.55,1.51,1.62,1.57,1.28,1.07,1,.9,1.65])
    avg=np.array([35,31*junior,34,36,35,28,25,16,11,8,7,30])
    order=np.tile(np.arange(11),(n,1))
    alt=rng.random(n)
    order[alt<.05,1]=11
    order[(alt>=.05)&(alt<.07),2]=11
    sw=rng.random(n)<.18
    order[sw,3]=4;order[sw,4]=3
    face=rng.integers(0,2,n)
    other=1-face
    nxt=np.full(n,2)
    target=np.where(rng.random(n)<.5,999,np.clip(rng.normal(157,27,n),75,230))
    scored=np.zeros((n,12),int)
    faced=scored.copy()
    total=np.zeros(n)
    result=np.full(n,-1)
    pitch=rng.normal(1,.08,n).clip(.7,1.3)
    for ball in range(120):
        k=np.where((result==-1)&(total<target)&(nxt<=10))[0]
        p=order[k,face[k]]
        intent=(1.03 if ball<36 else (.92 if ball<90 else 1.14))
        wicket=rng.random(len(k)) < (rates[p]/(avg[p]+rates[p]))*np.where(faced[k,p]<6,1.18,1.) / (pitch[k]*adj) * (1.25 if ball>=90 else 1.)
        # Discrete runs distribution with varying boundary probability.
        risk=np.clip((rates[p]*pitch[k]*intent-.64)/4.78,.05,.4)
        u=rng.random(len(k))
        runs=(u<.55+risk).astype(int)+(u<.09+risk).astype(int)+2*(u<risk)+2*(u<risk*.39)
        runs[wicket]=0
        scored[k,p]+=runs
        faced[k,p]+=1
        total[k]+=runs+(rng.random(len(k))<.055)
        done=scored[k,p]>=50
        result[k[done]]=p[done]
        w=k[wicket];face[w]=nxt[w];nxt[w]+=1
        change=k[(runs%2==1)^((ball+1)%6==0)]
        face[change],other[change]=other[change],face[change]
    z=np.bincount(result[result>=0],minlength=12)/(result>=0).sum()
    print('survival multiplier',adj, 'Vaibhav avg multiplier',junior, 'first game no fifty',round((result<0).mean(),3))
    print({v:round(float(q),4) for v,q in zip(players,z) if q>.005})
for a,b in [(1.,1.),(.9,1.15),(1.1,.9)]:sample(a,b)
