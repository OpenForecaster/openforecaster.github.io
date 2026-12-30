"""Women's QFs on July 6. Subjective grass strengths and DraftKings outright odds
reported by Sporting News. Power adjust to remove an approximate 17.7% overround.
"""
import numpy as np
from scipy.optimize import brentq
field={'Naomi Osaka':(2102,250),'Karolína Muchová':(2053,600),
 'Jessica Pegula':(2090,400),'Coco Gauff':(2022,900),
 'Jasmine Paolini':(2007,1400),'Marta Kostyuk':(2058,450),
 'Linda Noskova':(2056,650),'Elise Mertens':(1993,1400)}
r,lines=np.array(list(field.values())).T
x=100/(lines+100)
print('overround',x.sum()-1)
x=x**brentq(lambda p:(x**p).sum()-1,.5,2)
p=1/(1+10**((r[None,:]-r[:,None])/400))
a=np.eye(len(r))
for i in range(3):
 left,right=a[0::2],a[1::2]
 a=left*(right@p.T)+right*(left@p.T)
 assert np.allclose(a.sum(axis=1),1)
 if i==0:print('quarterfinals',np.round(a.sum(axis=0),3))
print('Market   Grass   Blend')
for n,m,b in zip(field,x,a[0]): print(np.round([m,b,.66*m+.34*b],4),n)
