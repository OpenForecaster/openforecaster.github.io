"""Subjective proxies for growth in the FAO component averages.
The observed NY and CBOT prices are indicative, not FAO physical quotes.
Price gaps, basis noise and the chance of a bad proxy are assumptions.
"""
import numpy as np
rng=np.random.default_rng(20260831)
n=200000
def sample(mu,sigma): return rng.normal(mu,sigma,n)
# Reuters closing NY sugar 17.81c after 21.5% August gain. Approximate
# monthly averages from early, middle and late points, allowing for the
# spread to later ICE contracts. Futures moves and physical prices differ.
s=100*(sample(16.76,.18)/sample(14.86,.19)-1)-.84
# Wheat gained 17.71%, corn about 16%, mostly in late August.
# Assume the rice component had a smaller move, highly uncertain.
c=.40*sample(10.3,2.85)+.32*sample(9.4,2.65)+.28*sample(1.7,4.0)
# Allow for the end of month strength in oils.
o=sample(5.1,2.6)
d=sample(1.3,2.25)
m=sample(.45,1.8)
x=np.array([s,c,o,d,m])
print('Expected growth, sugar, cereals, vegetable oils, dairy and meat',x.mean(axis=1).round(2))
def winner(err):
    p=np.bincount(np.argmax(x+rng.normal(0,err,size=x.shape),axis=0),minlength=5)/n
    print(err,p.round(4))
    return p
print('Mix',(.55*winner(1.3)+.35*winner(2.4)+.10*winner(4.4)).round(4))
