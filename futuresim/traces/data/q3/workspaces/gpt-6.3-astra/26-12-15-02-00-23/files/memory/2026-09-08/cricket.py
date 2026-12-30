"""Match previews on September 8. Four bowlers plus occasional part-time spin.
Uncertainty over selection, underuse of spin in short first innings, wicket
rates shrunk toward career priors, then split ties. No official XI in snapshot."""
import numpy as np
rng=np.random.default_rng(20260908)
names=['Robinson','Tongue','Archer','Atkinson','Bashir','Baker','Cook','Lawrence']
mu=np.array([.327,.276,.265,.159,.124,.19,.198,.013])
n=100000
def model(mix):
    sel=np.tile([1,1,1,1,0,0,0,1],(n,1))
    # No changes, Bashir for Tongue, Bashir for another, seam swap, 2/3 rotations
    subs=rng.choice(5,size=n,p=mix)
    sel[subs==1,1]=0
    sel[subs==1,4]=1
    omit=np.argsort(rng.exponential(size=(n,4))/np.array([.044,.263,.309,.384]),axis=1)
    add=np.argsort(rng.exponential(size=(n,3))/np.array([.357,.294,.349]),axis=1)
    include=rng.choice([0,2,3],size=n,p=[.073,.423,.504])
    sel[subs==2,include[subs==2]]=0
    sel[subs==2,4]=1
    sel[subs==3,omit[subs==3,0]]=0
    sel[subs==3,rng.choice([5,6],size=sum(subs==3),p=[.44,.56])]=1
    for ix in range(3):
        q=(subs==4)&(rng.random(n)<(1 if ix<2 else .21))
        sel[q,omit[q,ix]]=0
        sel[q,4+add[q,ix]]=1
    assert (sel.sum(axis=1)==5).all()
    r=rng.gamma(mu*20,1,(n,8))*sel
    cp=(r/r.sum(axis=1)[:,None]).cumsum(axis=1)
    cnt=np.zeros_like(sel)
    for k in range(10):
        win=(rng.random((n,1))>cp).sum(axis=1)
        cnt[np.arange(n),win]+=rng.random(n)<.98
    tied=cnt==cnt.max(axis=1)[:,None]
    winners=(tied/tied.sum(axis=1)[:,None]).mean(axis=0)
    print('Selection',sel.mean(axis=0).round(3),'Wickets',winners.round(4))
    return winners
p=np.average([model(m) for m in [[.68,.125,.065,.09,.04],[.48,.151,.112,.156,.101],[.315,.153,.127,.189,.216]]],weights=[.23,.54,.23],axis=0)
print('Third Test',dict(zip(names,p.round(4))))
