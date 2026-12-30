"""Matchday four. Betis 1 Madrid 0, Barcelona 9/+10, Real 9/+7, Atleti 7/+4.
Athletic v Atletico precedes the Valencia fixture, Alaves v Osasuna follows.
Approximate extremely remote large-margin Sevilla and other tails separately."""
import numpy as np
rng=np.random.default_rng(20260904)
n=450000
def table(mu):
    x=rng.poisson(mu,size=(n,4))
    f,a=x[:,::2],x[:,1::2]
    pts=np.array([9,7])+3*(f>a)+(a==f)
    gd=np.array([10,4])+f-a
    goals=np.array([12,7])+f
    rank=10000*pts+50*gd+2*goals+rng.random(gd.shape)
    rank=np.column_stack([rank,10000*9+50*7+2*10+.5*np.ones(n)])
    p=np.bincount(rank.argmax(axis=1),minlength=3)/n
    print('Barca win / lose, Atleti win',np.mean(f[:,0]>a[:,0]),np.mean(f[:,0]<a[:,0]),np.mean(f[:,1]>a[:,1]))
    print('Barca, Atletico, Real',p.round(4))
    return p
ps=[table(m) for m in [[2.19,1.04,1.43,1.19],[2.5,.9,1.47,1.16],[2.78,.83,1.61,1.13]]]
print('Combined',np.average(ps,weights=[.24,.54,.22],axis=0).round(4))
