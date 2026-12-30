"""Estimate change in table leadership after Madrid's home win,
holding the mix of remaining opponents approximately constant. Alternate
horizons cover an uncertain kickoff order. Forecast after Valencia vs Barça.
"""
import numpy as np
rng=np.random.default_rng(20260826)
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
    for k in range(3):
        length=total-1-int(k>0)-int(k>0 and derby)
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
        if known:add(1,np.full(n,4),np.ones(n))
        else:add(1,rng.poisson(2.68,n),rng.poisson(.84,n))
        idx=np.argmax(pts*1000+20*(gf-ga)+gf+rng.random((n,3)),axis=1)
        prob.append(np.bincount(idx,minlength=3)/n)
    return prob[1]/prob[0]
priors=np.array([.451,.337,.070,.021,.021,.100])
ratios=np.array([change(k,d) for k in [5,6,7] for d in [True,False]])
print('Effect on Barcelona, Madrid and Atletico vs each other',ratios.round(3))
post=priors*np.r_[ratios.mean(axis=0)**.85,[.92,.92,.92]]
print('Updated La Liga', (post/post.sum()).round(4))
# Aug 26 RG prices. Prose errors, use only the table and weight prior separately.
prices=np.array([[6.50,4.1,1+100/210],[6.75,4.35,1+100/205],[6,4.25,1+100/192],
                 [5.8,4.3,1.54],[6.50,4.405,1.576],[6,4.20,1.5]])
p=1/prices
p=p/p.sum(axis=1,keepdims=True)
print('Villa draw Arsenal',p.mean(axis=0),.7*p.mean(axis=0)+.3*np.array([.131,.207,.662]))
for game,p,shift in [('Man Utd v City',[.333,.268,.399],.018),
                    ('Villa v Forest',[.432,.286,.282],.025),
                    ('Atletico v Real',[.282,.266,.452],-.044)]:
    s=p*np.exp(np.array([shift,0,-shift]))
    print(game,(s/s.sum()).round(4))
