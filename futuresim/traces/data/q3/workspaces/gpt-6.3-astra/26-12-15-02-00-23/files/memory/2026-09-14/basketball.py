"""Asian Games. All 18 preliminary games and the known QFs.
Team Pilipinas and SPIN via Sep 14 search 14 and Korea Times item 802.
Condition on posterior form and vary the semifinal draw.
"""
import numpy as np
rng=np.random.default_rng(20260914)
n=170000
idx=np.arange(n)
names=['Japan','South Korea','Saudi Arabia','Indonesia','Iran','Jordan','Chinese Taipei','Qatar',
       'China','Philippines','Kazakhstan','Bahrain']
games={(0,1):-17,(0,2):6,(0,3):45,(1,2):16,(1,3):54,(2,3):11,
       (4,5):13,(4,6):3,(4,7):-6,(5,6):-3,(5,7):11,(6,7):22,
       (8,9):44,(8,10):38,(8,11):46,(9,10):31,(9,11):-4,(10,11):-23}
# Seeds 1v8, 4v5, 2v7, 3v6. Actual pairings reported by SPIN.
qfs=[(8,2),(4,11),(1,5),(0,6)]
# Replace a QF with a known result when available. Team indices in QF order.
played={}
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
def simulate(args):
    strength,dispersion,sd,qatar,cap=args
    mu,cov=posterior(mus+strength,dispersion,sd,qatar,cap)
    form=rng.multivariate_normal(mu,cov,size=n)
    def margin(a,b):return form[idx,a]-form[idx,b]+rng.normal(0,sd,n)
    def win(a,b):
        if (a,b) in played:return np.full(n,a if played[a,b]>0 else b)
        return np.where(margin(a,b)>0,a,b)
    def lose(a,b):return np.where(margin(a,b)<0,a,b)
    q=np.column_stack([win(a,b) for a,b in qfs])
    qf=np.bincount(q.ravel(),minlength=12)/n
    vec=[]
    for order in [[0,1,2,3],[0,3,2,1],[0,2,1,3]]:
        r=q[:,order]
        a,b=lose(r[:,0],r[:,1]),lose(r[:,2],r[:,3])
        bronze=np.where(margin(a,b)>0,a,b)
        vec.append(np.bincount(bronze,minlength=12)/n)
    return mu,qf,np.array(vec)
# First scenario uses prior SD. Test extra lineup uncertainty in Groups B and C,
# roster and prior differences, alternate Iran score and limits on blowouts.
tests=[
    ([0]*12,1.,11.3,6,40),
    ([-2,1,0,0,2,0,0,0,4,-3,0,1],1.22,10.8,6,37),
    ([1,-1,0,0,0,-1,1,0,-1,4,0,3],.90,12.3,6,25),
    ([0]*12,1.,11.3,24,40)]
if __name__=='__main__':
    runs=[simulate(v) for v in tests]
    mean,qf,brackets=[np.average(v,axis=0,weights=[.43,.28,.24,.05]) for v in zip(*runs)]
    # Usual 1/4 and 2/3 bracket most plausible, but unconfirmed. Minor
    # allowance for avoiding a rematch early or another knockout redraw.
    bronze=np.average(brackets,axis=0,weights=[.78,.205,.015])
    assert abs(sum(bronze)-1)<1e-8
    for i in np.argsort(-bronze):
        if qf[i]>0:print(names[i], round(mean[i],1),round(qf[i],3),brackets[:,i].round(3),round(bronze[i],4))
    print('Sensitivity to lineups and score')
    for r in runs:print(np.average(r[2],axis=0,weights=[.78,.205,.015]).round(3))
