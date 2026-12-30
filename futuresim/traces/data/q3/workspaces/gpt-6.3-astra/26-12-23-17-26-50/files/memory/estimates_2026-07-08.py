"""July 8 markets. Update only with evidence up to end of simulation day."""
import numpy as np
from scipy.stats import norm
s=[.030,.023,.026]
corr=np.array([[1,.45,.52],[.45,1,.48],[.52,.48,1]])
cap=np.array([4.7555262,4.5735408,4.4661344])*[1.0365,1.0088,.9861]
r=np.random.default_rng(20260708).multivariate_normal(np.zeros(3),corr*np.outer(s,s)*7,400000)
print('Nvidia, Apple, Alphabet',cap,np.bincount(np.argmax(cap*np.exp(r),axis=1))/len(r))
# Daytime rate slightly more favorable than NY estimate of $24.5bn. Mean of both.
usd=(2076000*17.79/1498.5/1000+24.5)/2
print('parity',usd)
# Combine +1.3% sector rebound prior with a spread of pricing outcomes.
print('P(record)',sum(w*norm.cdf((np.log(usd/25)+.013-d)/.064) for d,w in [(.04,.32),(.02,.38),(0,.22),(-.025,.08)]))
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
x=.40*bet(480,360)+.20*bet(450,350)+.25*.79+.15*.851
y=.75*bet(780,520)+.25*.82
finals(men,x,y,[[.775,.94],[.529,.816]])
print('First finalist',np.round([x*.936,(1-x)*.936,y*.064,(1-y)*.064],4))
finals(['Muchova','Gauff','Kostyuk','Noskova'],bet(120,100),.6*bet(126,105)+.4*.56,[[.503,.551],[.449,.501]])
