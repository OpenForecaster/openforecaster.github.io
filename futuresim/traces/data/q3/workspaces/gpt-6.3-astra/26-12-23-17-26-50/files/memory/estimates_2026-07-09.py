"""July 9 markets. Update only with evidence up to end of simulation day."""
import numpy as np
from scipy.stats import norm
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([4.92910291,4.61378796,4.40405513])*[.9934,1.009,.9916]
r=np.random.default_rng(20260709).multivariate_normal(np.zeros(3),corr*np.outer(s,s)*6,400000)
print('Nvidia, Apple, Alphabet',cap,np.bincount(np.argmax(cap*np.exp(r),axis=1))/len(r))
def bet(a,b):
 x=a/(100+a);y=100/(100+b)
 return x/(x+y)
def finals(names,x,y,p):
 left=np.array([x,1-x]); right=np.array([y,1-y]); mat=np.array(p)
 q=np.r_[left*(mat@right),right*((1-mat.T)@left)]
 print('Semis',x,y)
 print('Title',dict(zip(names,q.round(4))))
 assert np.isclose(q.sum(),1)
men=['Sinner','Djokovic','Zverev','Fery']
x=.35*bet(400,376)+.30*bet(480,360)+.35*.80
y=.75*bet(780,520)+.25*.85
finals(men,x,y,[[.784,.94],[.529,.816]])
print('First finalist',y)
print('WTA', 2.10/(2.10+1.84))
