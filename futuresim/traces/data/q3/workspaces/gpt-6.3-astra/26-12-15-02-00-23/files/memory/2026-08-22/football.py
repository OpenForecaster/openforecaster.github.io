"""Estimate changes from Saturday match results in England and Spain.
For La Liga, take the relative effect of replacing expected Espanyol-Madrid
with 1-2, allowing for Madrid derby timing and a weaker Barcelona lineup
at Elche. Calibrate to pre-match probabilities. Final September schedule
and all future goal intensities remain estimates.
"""
import numpy as np
rng=np.random.default_rng(20260822)
n=90000
# Central rates in an average remaining match for the three top candidates.
def title_before_after(total,derby):
    form=rng.normal(0,.10,(n,3))
    # Match-by-match points for future games.
    pts=np.zeros((n,3)); f=np.zeros((n,3)); a=np.zeros((n,3))
    def add(i,x,y):
        pts[:,i]+=3*(x>y)+(x==y)
        f[:,i]+=x
        a[:,i]+=y
    for k in range(3):
        length=total-1-int(k>0 and derby)
        for t in range(length):
            if k==2 and t==0:
                add(k,np.full(n,2),np.zeros(n))
                continue
            x=rng.poisson([2.57,2.50,2.12][k]*np.exp(form[:,k]))
            y=rng.poisson([1.05,.95,1.08][k]*np.exp(-form[:,k]))
            add(k,x,y)
    if derby:
        x=rng.poisson(1.51,n)
        y=rng.poisson(1.24,n)
        add(1,x,y)
        add(2,y,x)
    add(2,rng.poisson(2.12,n),rng.poisson(1.08,n))
    saved=(pts.copy(),f.copy(),a.copy())
    prob=[]
    for known in [False,True]:
        pts,f,a=[x.copy() for x in saved]
        add(0,rng.poisson(2.36-.16*known,n),rng.poisson(.9+.04*known,n))
        if known:add(1,np.full(n,2),np.ones(n))
        else:add(1,rng.poisson(2.12,n),rng.poisson(1.04,n))
        idx=np.argmax(pts*1000+20*(f-a)+f+rng.random((n,3)),axis=1)
        prob.append(np.bincount(idx,minlength=3)/n)
    return prob[1]/prob[0]
priors=np.array([.379,.318,.135,.029,.024,.115])
ratios=np.array([title_before_after(k,d) for k in [5,6,7] for d in [True,False]])
print('Effect on Barcelona, Madrid and Atletico vs each other',ratios.round(3))
post=priors*np.r_[ratios.mean(axis=0)**.85,[.95,.95,.95]]
print('Updated La Liga', (post/post.sum()).round(4))
# Use goal differential and performance as a modest update to the existing match line.
for game,p,shift in [('Man Utd v City',[.375,.269,.356],-.115),('Villa v Forest',[.443,.281,.276],.036)]:
    s=p*np.exp(np.array([shift,0,-shift]))
    print(game,(s/s.sum()).round(4))
