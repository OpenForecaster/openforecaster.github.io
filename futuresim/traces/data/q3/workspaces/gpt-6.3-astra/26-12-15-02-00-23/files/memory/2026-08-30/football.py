"""August 30. Real Madrid 4-0 Malaga. Blend impact across kickoff orders and numbers of games. Villa odds are from Football365 and AfricaFoot."""
import numpy as np
rng=np.random.default_rng(20260830)
n=95000
teams=['Barcelona','Real Madrid','Atletico','Alaves','Sevilla','Betis']
# Ranges for Alaves, Betis and Sevilla starting goal differences used as priors.
def simulated(total,derby):
    basepts=np.array([6,6,7,7,6,6])
    startGD=np.array([7,4,4,2,0,-1])
    goals=np.array([7,6,7,3,4,4])
    form=rng.normal(0,.1,(n,6))
    gf=np.zeros((n,6))+goals
    gd=np.zeros((n,6))+startGD
    pts=np.zeros((n,6))+basepts
    def add(i,x,y):
        pts[:,i]+=3*(x>y)+(x==y)
        gf[:,i]+=x
        gd[:,i]+=x-y
    def draw(i,att,opp):
        add(i,rng.poisson(att*np.exp(form[:,i])),rng.poisson(opp*np.exp(-form[:,i])))
    draw(0,2.95,.71) # Rayo at home

    for i in range(6):
        for k in range(total-3-int(i in (1,2) and derby)):
            draw(i,[2.46,2.46,2.08,1.18,1.37,1.58][i],[1.04,.92,.99,1.42,1.4,1.23][i])
    if derby:
        x=rng.poisson(1.47,n)
        y=rng.poisson(1.27,n)
        add(1,x,y)
        add(2,y,x)
    saved=[pts,gf,gd]
    vals=[]
    for known in [False,True]:
        pts,gf,gd=[x.copy() for x in saved]
        if known:add(1,np.full(n,4),np.zeros(n))
        else:draw(1,3.04,.64)
        idx=(1000*pts+20*gd+gf+rng.random(gd.shape)).argmax(axis=1)
        vals.append(np.bincount(idx,minlength=6)/n)
    return np.array(vals)
sims=[simulated(4,False)]+[simulated(k,d) for k in [5,6,7] for d in [True,False]]
baseline,actual=np.mean(sims,axis=0)
print('Weighted relative table chances for',teams)
p=np.array([.473,.348,.092,.03,.006,.005,.046])
p*=np.r_[(actual/baseline)**.86,1.]
print('model ratios',np.round(actual/baseline,3),'updated',(p/p.sum()).round(4))
odds=1/np.array([[7,4.5,1+8/15],[6.25,4.33,1.50]])
quotes=(odds/odds.sum(axis=1,keepdims=True)).mean(axis=0)
print('Villa Draw Arsenal',quotes,.64*quotes+.36*np.array([.159,.222,.619]))
