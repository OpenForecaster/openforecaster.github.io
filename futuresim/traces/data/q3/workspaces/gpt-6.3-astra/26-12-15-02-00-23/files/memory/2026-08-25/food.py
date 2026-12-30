"""Subjective proxies for growth in the FAO component averages.
The observed NY and CBOT prices are indicative, not FAO physical quotes.
Price gaps, basis noise and the chance of a bad proxy are assumptions.
"""
import numpy as np
rng=np.random.default_rng(20260825)
n=200000
def sample(mu,sigma): return rng.normal(mu,sigma,n)
# ICE October around 14.4-14.9 in July, rising from 14.4 at the start
# of August to 16.78 on the 12th, ~18 on the 20th and 17.27 on the 25th.
# Mean near 16.55. Later contracts moved by a slightly smaller percentage.
s=100*(sample(16.55,.21)/sample(14.86,.19)-1)-.65
# CBOT wheat and corn were up about 12% month-to-date by Aug 24.
# Allow some positive July momentum to raise the August average vs July.
c=.40*sample(9.2,2.4)+.32*sample(8.7,2.6)+.28*sample(1.7,4.0)
# CPO 4679 ringgit Jul 30, just under 4700 on Aug 14, 4946 on Aug 24.
# Price growth also includes USD appreciation of MYR, soy and sunflower.
o=sample(4.5,2.3)
d=sample(1.3,2.25)
m=sample(.45,1.8)
x=np.array([s,c,o,d,m])
print('Expected growth, sugar, cereals, vegetable oils, dairy and meat',x.mean(axis=1).round(2))
def winner(err):
    p=np.bincount(np.argmax(x+rng.normal(0,err,size=x.shape),axis=0),minlength=5)/n
    print(err,p.round(4))
    return p
print('Mix',(.55*winner(1.3)+.35*winner(2.4)+.10*winner(4.4)).round(4))
