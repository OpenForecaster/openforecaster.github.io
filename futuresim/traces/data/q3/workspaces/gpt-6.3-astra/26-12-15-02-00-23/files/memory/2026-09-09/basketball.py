"""Nagoya men's basketball. Three groups, first two plus two thirds advance.
Use margin estimates in points. Vary strength and seeding assumptions. Exact
knockout pairings uncertain pending release. Inputs can be replaced as games
are played. A final ranking is only bronze if a team wins QF, loses SF, wins playoff.
"""
import numpy as np
from itertools import combinations, permutations
rng=np.random.default_rng(20260909)
n=60000
idx=np.arange(n)
names=['Japan','South Korea','Saudi Arabia','Indonesia','Iran','Jordan','Chinese Taipei','Qatar',
       'China','Philippines','Kazakhstan','Bahrain']
# Include home advantage in Japan. The Philippines are missing key players,
# Brownlee still uncertain. Games on Sept 10th = IRN-QAT, JOR-TPE, KOR-KSA, JPN-INA.
mus=np.array([5.4,4.2,-6.8,-23,4.5,1.8,-2.8,-7.3,9.2,-2.5,-11.5,-14])
def draw(strength,seeded):
    form=rng.normal(strength,4.15,size=(n,12))
    w=np.zeros_like(form)
    pd=np.zeros_like(form)
    def margin(a,b):return form[idx,a]-form[idx,b]+rng.normal(0,11.3,n)
    for begin in [0,4,8]:
        for a,b in combinations(range(begin,begin+4),2):
            x=margin(a,b)
            w[:,a]+=x>0
            w[:,b]+=x<0
            pd[:,a]+=x
            pd[:,b]-=x
    key=w*1000+pd
    ranks=np.argsort(-key.reshape(n,3,4),axis=2)+np.array([0,4,8])[None,:,None]
    def order(a):
        col=key[idx[:,None],a] if seeded else rng.random(a.shape)
        return a[idx[:,None],np.argsort(-col,axis=1)]
    first,second,third=[order(ranks[:,:,j]) for j in range(3)]
    both=ranks[:,:,2]
    third=both[idx[:,None],np.argsort(-key[idx[:,None],both],axis=1)[:,:2]]
    hi=np.column_stack([first,second[:,0]])
    lo=np.column_stack([third,second[:,2],second[:,1]])
    # approximate the QF draw by pairing firsts with two thirds and a
    # second, avoiding rematches. The other QF is between two seconds.
    perm=np.array(list(permutations(range(4))))
    allowed=np.all(hi[:,None,:]//4!=lo[:,perm]//4,axis=2)
    assert allowed.max(axis=1).all()
    rank_penalty=(np.abs(perm-np.arange(4))).sum(axis=1)
    weights=rng.gumbel(0,1,(n,24))-rank_penalty*(.98 if seeded else .13)-1e4*(~allowed)
    lo=lo[idx[:,None],perm[weights.argmax(axis=1)]]
    qf=np.where(margin(hi[:,0],lo[:,0])>0,hi[:,0],lo[:,0])
    q=np.column_stack([qf]+[np.where(margin(hi[:,j],lo[:,j])>0,hi[:,j],lo[:,j]) for j in [1,2,3]])
    vs=np.array([[0,3,1,2],[0,2,1,3],[0,1,2,3]])
    choose=rng.choice(3,n,p=[.73,.19,.08] if seeded else [.38,.33,.29])
    q=q[idx[:,None],vs[choose]]
    def lose(a,b):return np.where(margin(a,b)<0,a,b)
    a=lose(q[:,0],q[:,1])
    b=lose(q[:,2],q[:,3])
    bronze=np.where(margin(a,b)>0,a,b)
    return np.bincount(bronze,minlength=12)/n
if __name__=='__main__':
    runs=[]
    for args in [[0]*12,[-3,1,0,0,1,1,1,0,3,-3,0,0],[1,-1,0,0,-1,-1,0,0,-1,5,0,0]]:
        v=np.average([draw(mus+args,seeded) for seeded in [True,False]],weights=[.67,.33],axis=0)
        print(v.round(3))
        runs.append(v)
    print(dict(zip(names,np.average(runs,axis=0,weights=[.45,.31,.24]).round(4))))
