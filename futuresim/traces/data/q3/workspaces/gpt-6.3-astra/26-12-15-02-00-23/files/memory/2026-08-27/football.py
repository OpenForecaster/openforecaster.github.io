"""Estimate change in table leadership after Barcelona's home win,
holding the mix of remaining opponents approximately constant. Alternate
horizons cover an uncertain kickoff order. Forecast after Valencia vs Barça.
"""
import numpy as np
rng=np.random.default_rng(20260827)
n=120000
def change(total,derby):
    form=rng.normal(0,.1,(n,3))
    pts=np.zeros((n,3))
    gf=np.zeros((n,3))
    ga=np.zeros((n,3))
    def add(i,x,y):
        pts[:,i]+=3*(x>y)+(x==y)
        gf[:,i]+=x
        ga[:,i]+=y
    add(0,np.full(n,5),np.zeros(n))
    add(1,np.full(n,2),np.ones(n))
    add(2,np.full(n,2),np.zeros(n))
    add(2,np.full(n,2),np.full(n,2))
    add(1,np.full(n,4),np.ones(n))
    for k in range(3):
        length=total-2-int(k>0 and derby)
        for t in range(length):
            x=rng.poisson([2.57,2.50,2.12][k]*np.exp(form[:,k]))
            y=rng.poisson([1.05,.95,1.08][k]*np.exp(-form[:,k]))
            add(k,x,y)
    if derby:
        x=rng.poisson(1.51,n)
        y=rng.poisson(1.24,n)
        add(1,x,y)
        add(2,y,x)
    saved=(pts.copy(),gf.copy(),ga.copy())
    prob=[]
    for known in [False,True]:
        pts,gf,ga=[x.copy() for x in saved]
        if known:add(0,np.full(n,2),np.zeros(n))
        else:add(0,rng.poisson(2.58,n),rng.poisson(.76,n))
        idx=np.argmax(pts*1000+20*(gf-ga)+gf+rng.random((n,3)),axis=1)
        prob.append(np.bincount(idx,minlength=3)/n)
    return prob[1]/prob[0]

# Replace Bilbao and Villarreal with Betis and Sevilla (on six apiece).
priors=np.array([.421,.385,.062,.032,.029,.071])
ratios=np.array([change(k,d) for k in [5,6,7] for d in [True,False]])
print('Effect on Barcelona, Madrid and Atletico vs each other',ratios.round(3))
post=priors*np.r_[ratios.mean(axis=0)**.85,[.94,.94,.87]]
print('Updated La Liga', (post/post.sum()).round(4))
# Aug 27 resolves two City and Chelsea transfer questions.
for game,p,shift in [('Man Utd v City',[.34,.268,.392],-.031),
                    ('Villa v Forest',[.441,.285,.274],-.019),
                    ('Villa v Arsenal',[.145,.218,.637],-.018),
                    ('Atletico v Real',[.268,.264,.468],-.015)]:
    s=p*np.exp(np.array([shift,0,-shift]))
    print(game,(s/s.sum()).round(4))
