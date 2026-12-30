"""Remaining US Open women's draw through Sabalenka and Noskova QF.
Estimate on absolute and relative bases using Sep 5 ratings. Exact probabilities."""
import numpy as np
names=['Sabalenka','Townsend','Noskova','Kostyuk','Pegula','Cirstea','Navarro','Kalinskaya',
       'Gauff','Jovic','Andreeva','Potapova','Rybakina','Osaka','Swiatek','Zheng','unseeded']
s=np.array([1.681,.39,.798,.78,1.144,.4,.64,.55,1.596,.475,1.085,.508,1.471,.645,1.518,.706,-.16])
pr=np.ones(16)
pr[12],pr[13]=.856,.673
ids=[0,8,14,4,12]
prior=np.array([.209,.196,.15,.104,.097])
def calc(pr,s,forced):
    h=1/(1+np.exp(s[None,:]-s[:,None]))
    h[8,10]+=.06
    h[10,8]=1-h[8,10]
    v=np.diag(np.r_[pr,0])[:16]
    v[:,16]=1-pr
    for a,b,p in forced:
        h[a,b]=p
        h[b,a]=1-p
    for k in range(4):
        x,y=v[::2],v[1::2]
        v=x*(y@h.T)+y*(x@h.T)
    assert abs(v.sum()-1)<1e-8
    return v.ravel()
base=calc(pr,s,[])
# Results against Townsend and Kostyuk. Pegula 3–0 H2H vs Cirstea.
# Jovic needed three hours vs Eala. Osaka took a medical timeout.
pr[:]=1.
s[[0,2,4,9,12,13]]=[1.728,.841,1.162,.446,1.494,.598]
actual=calc(pr,s,[(0,1,1.),(2,3,1.),(4,5,.762),(8,9,.791),(12,13,.756)])
for k,z in [('base',base[ids]),('new',actual[ids]),('relative',prior*(actual[ids]/base[ids])**.86)]:
    print(k,z.round(4))
print('rest of field',[(names[i],round(actual[i],3)) for i in np.argsort(-actual) if i not in ids][:5])
