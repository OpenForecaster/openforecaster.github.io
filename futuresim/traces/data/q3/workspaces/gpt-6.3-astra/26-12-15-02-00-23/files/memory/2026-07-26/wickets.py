"""Allocation of first five-wicket haul conditional on there being one.
Posterior wicket shares are estimates incorporating historical usage, two
missed chances for Seales and 3 early dismissals by seamers. New ball around 80.
Give a persistence bonus to the productive bowler via a Dirichlet mixture.
"""
import numpy as np
rng=np.random.default_rng(20260726)
names=['Jayden Seales','Shamar Joseph','Kemar Roach','Jomel Warrican','Roston Chase','Justin Greaves','runout']
n=210000
def allocation(shares,nw,init,precision):
    rates=rng.dirichlet(np.array(shares)*precision,n)
    cum=rates.cumsum(axis=1)
    ids=np.arange(n)
    counts=np.tile(init,(n,1))
    first=np.full(n,-1)
    for k in range(nw.max()):
        bowler=(rng.random((n,1))>cum).sum(axis=1)
        counts[ids,bowler]+=nw>k
        on=(first<0)&(bowler<6)&(counts[ids,bowler]>=5)
        first[on]=bowler[on]
    return first
def summary(w):
    f=np.bincount(w[w>=0],minlength=6)
    return dict(zip(names,(f/sum(f)).round(4).tolist()))
for scenario,p in [
 ('central',[.250,.241,.190,.195,.065,.044,.015]),
 ('spin',[.229,.219,.164,.258,.081,.034,.015]),
 ('seam',[.267,.265,.213,.141,.047,.052,.015])]:
    r=allocation(p,rng.choice([5,6,7],n,p=[.03,.04,.93]),[1,1,1,0,0,0,0],21)
    # Secondary scenario in case the actual outcome includes a later innings.
    later=allocation([.215,.201,.150,.292,.082,.045,.015],rng.choice([0,2,5,7,9,10],n,p=[.17,.16,.17,.17,.09,.24]),[0]*7,17)
    w=np.where(r>=0,r,later)
    print(scenario,'innings 1',summary(r),'both',summary(w))
