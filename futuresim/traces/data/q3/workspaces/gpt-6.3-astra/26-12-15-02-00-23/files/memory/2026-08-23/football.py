"""Use relative likelihood changes in the three leading Spanish clubs,
allowing for delayed fixtures and the derby. The criterion mentions Sept 20
and the listed date Sept 6. Barcelona 5-0, Madrid 2-1, Atlético 2-0 and 2-2.
"""
import numpy as np
rng=np.random.default_rng(20260823)
n=65000
def title_before_after(total,derby):
    form=rng.normal(0,.10,(n,3))
    pts=np.zeros((n,3)); f=np.zeros((n,3)); a=np.zeros((n,3))
    def add(i,x,y):
        pts[:,i]+=3*(x>y)+(x==y)
        f[:,i]+=x
        a[:,i]+=y
    add(1,np.full(n,2),np.ones(n))
    add(2,np.full(n,2),np.zeros(n))
    for k in range(3):
        length=total-1-int(k>0 and derby)-int(k==2)
        for t in range(length):
            x=rng.poisson([2.57,2.50,2.12][k]*np.exp(form[:,k]))
            y=rng.poisson([1.05,.95,1.08][k]*np.exp(-form[:,k]))
            add(k,x,y)
    if derby:
        x=rng.poisson(1.51,n)
        y=rng.poisson(1.24,n)
        add(1,x,y)
        add(2,y,x)
    saved=(pts.copy(),f.copy(),a.copy())
    prob=[]
    for known in [False,True]:
        pts,f,a=[x.copy() for x in saved]
        if known:
            add(0,np.full(n,5),np.zeros(n))
            add(2,np.full(n,2),np.full(n,2))
        else:
            add(0,rng.poisson(2.2,n),rng.poisson(.94,n))
            add(2,rng.poisson(1.81,n),rng.poisson(1.14,n))
        idx=np.argmax(pts*1000+20*(f-a)+f+rng.random((n,3)),axis=1)
        prob.append(np.bincount(idx,minlength=3)/n)
    return prob[1]/prob[0]
priors=np.array([.337,.379,.124,.028,.023,.109])
ratios=np.array([title_before_after(k,d) for k in [5,6,7] for d in [True,False]])
print('Effect on Barcelona, Madrid and Atletico vs each other',ratios.round(3))
post=priors*np.r_[ratios.mean(axis=0)**.85,[.76,.92,.92]]
print('Updated La Liga', (post/post.sum()).round(4))
# Judge strength change in log outcome probability of a home win vs away win.
# The large scoreline in Brighton preceded the Gomes red, but there are 8 days
# until Arsenal, 20 until Forest. Buying a striker and defensive changes possible.
for game,p,shift in [('Man Utd v City',[.334,.268,.398],.027),
                    ('Villa v Forest',[.456,.279,.265],-.174),
                    ('Villa v Arsenal',[.148,.218,.634],-.181),
                    ('Atletico v Real',[.292,.268,.44],-.031)]:
    s=p*np.exp(np.array([shift,0,-shift]))
    print(game,(s/s.sum()).round(4))
