"""Sept 7 WTA full draw. Reports confirm QFs except Gauff v Jovic.
Estimate head to head probabilities and integrate over the remaining draw."""
import numpy as np
names=['Sabalenka','Noskova','Pegula','Navarro','Gauff','Jovic','Andreeva','Rybakina','Zheng']
s=np.array([1.728,.903,1.216,.781,1.596,.475,1.057,1.695,.962])
def calc(rates,head):
    h=1/(1+np.exp(rates[None,:]-rates[:,None]))
    for (a,b),p in zip([(0,1),(2,3),(4,5),(4,6),(5,6),(7,8)],head):
        h[a,b]=p
        h[b,a]=1-p
    v=np.eye(9)[[0,1,2,3,4,6,7,8]]
    v[4,4]=h[4,5]
    v[4,5]=h[5,4]
    for k in range(3):
        x,y=v[::2],v[1::2]
        v=x*(y@h.T)+y*(x@h.T)
    assert abs(v.sum()-1)<1e-8
    return v.ravel()
p=np.average([calc(s*.91,[.667,.559,.731,.624,.37,.657]),
    calc(s,[.732,.643,.789,.693,.391,.723]),
    calc(s*1.12,[.771,.689,.84,.735,.418,.797])],weights=[.21,.56,.23],axis=0)
print('Women',dict(zip(names,p.round(4))))
