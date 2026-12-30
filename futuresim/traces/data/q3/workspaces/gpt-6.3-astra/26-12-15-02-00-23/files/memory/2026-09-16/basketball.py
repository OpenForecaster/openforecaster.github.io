"""Nagoya men's basketball. September 16. Known quarterfinal margins and
China vs Japan, Korea vs Iran semifinals. Prior from Sep 14. Forecast which
team both loses its semifinal and wins the playoff. Team form is partially
persistent over the knockout rounds. Additional player changes may be entered
in the scenario loop. Future semifinals may be specified via actual below.
"""
import numpy as np
rng=np.random.default_rng(20260916)
n=170000
idx=np.arange(n)
names=['Japan','South Korea','Saudi Arabia','Indonesia','Iran','Jordan','Chinese Taipei','Qatar',
       'China','Philippines','Kazakhstan','Bahrain']
games={(0,1):-17,(0,2):6,(0,3):45,(1,2):16,(1,3):54,(2,3):11,
       (4,5):13,(4,6):3,(4,7):-6,(5,6):-3,(5,7):11,(6,7):22,
       (8,9):44,(8,10):38,(8,11):46,(9,10):31,(9,11):-4,(10,11):-23}
# Seeds 1v8, 4v5, 2v7, 3v6. Actual pairings reported by SPIN.
qfs=[(8,2),(4,11),(1,5),(0,6)]
# China 87-78 in Sinchew, Korean Jumpball and UNI. SPIN reports 87-77.
played={(8,2):9,(4,11):5,(1,5):34,(0,6):7}
mus=np.array([5.4,4.2,-6.8,-23,4.5,1.8,-2.8,-7.3,9.2,-2.5,-11.5,-14])
def posterior(strength,dispersion,sd,qatar,cap):
    # 59-53 specified by full results. 59-35 in one AFP wire and reprints.
    g={**games,(4,7):-qatar,**played}
    a=np.array([np.eye(12)[i]-np.eye(12)[j] for i,j in g])
    prior=np.diag((np.array([4.3,4.6,4.7,4.8,7.6,5.3,5.9,6.6,5.2,6.4,4.9,4.8])*dispersion)**2)
    gain=prior@a.T@np.linalg.inv(np.eye(len(g))*sd**2+a@prior@a.T)
    residual=np.array(list(g.values()))-a@strength
    means=strength+gain@np.clip(residual,-cap,cap)
    cov=prior-gain@a@prior
    return means,cov

tests=[
    ([0]*12,1.,11.3,6,40),
    ([-2,1,0,0,2,0,0,0,4,-3,0,1],1.22,10.8,6,37),
    ([1,-1,0,0,0,-1,1,0,-1,4,0,3],.90,12.3,6,25),
    ([0]*12,1.,11.3,24,40)]
actual={} # When available, enter {(8,0): signed margin, (1,4): signed margin}.
def simulate(args):
    strength,dispersion,sd,qatar,cap=args
    mu,cov=posterior(mus+strength,dispersion,sd,qatar,cap)
    form=rng.multivariate_normal(mu,cov,size=n)
    # #600 Korea's Yeo and Choi joined for quarterfinal, possible additional
    # boost. Moderate sensitivity to China-Japan relative rosters and home court.
    form[:,1]+=rng.triangular(-1.,1.4,3.8,n)
    form[:,0]+=rng.triangular(-1.6,.6,2.,n)
    form[:,8]+=rng.triangular(-3.,-.3,1.,n)
    def margin(a,b):return form[idx,a]-form[idx,b]+rng.normal(0,sd,n)
    def lose(a,b):
        if (a,b) in actual:return np.full(n,a if actual[a,b]<0 else b)
        return np.where(margin(a,b)<0,a,b)
    a=lose(8,0)
    b=lose(1,4)
    medal=np.where(margin(a,b)>0,a,b)
    losses=np.bincount(np.concatenate([a,b]),minlength=12)/n
    return form.mean(0),losses,np.bincount(medal,minlength=12)/n
if __name__=='__main__':
    played.update(actual)
    runs=[simulate(test) for test in tests]
    mean,losses,bronze=[np.average(v,axis=0,weights=[.43,.28,.24,.05]) for v in zip(*runs)]
    for i in np.argsort(-bronze):
        if bronze[i]>0: print(names[i], round(mean[i],2),'P(playoff)',round(losses[i],4),'win if reached',round(bronze[i]/losses[i],4),'bronze',round(bronze[i],4))
    print('Japan Korea Iran China')
    for r in runs:print(r[2][[0,1,4,8]].round(4))
