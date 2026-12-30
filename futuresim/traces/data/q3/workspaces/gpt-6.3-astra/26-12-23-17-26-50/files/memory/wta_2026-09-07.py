"""Women's US Open R16 results. Confirmed quarters and draw from stories
583,686,983,1023,1051,1149,1161. Gauff v Jovic pending, propagate from
rating to QF. Season and tournament form approximate, vary uncertainty.
"""
import numpy as np
rng=np.random.default_rng(20260907)
names=['Sabalenka','Noskova','Navarro','Pegula','Andreeva','Gauff','Rybakina','Zheng','Jovic']
ratings=np.array([2177,1986,1965,2099,2024,2140,2116,2022,1932])
def sim(scale=400,n=150000):
 ix=np.tile(np.arange(8),(n,1))
 r=ratings+rng.normal(0,39,(n,len(ratings)))
 p_gauff=1/(1+10**((r[:,8]-r[:,5])/scale))
 ix[:,5]=np.where(rng.random(n)<p_gauff,5,8)
 while ix.shape[1]>1:
  vals=np.take_along_axis(r,ix,axis=1)
  p=1/(1+10**((vals[:,1::2]-vals[:,::2])/scale))
  if ix.shape[1]==8:print('QF p',p.mean(axis=0).round(3))
  ix=np.where(rng.random(p.shape)<p,ix[:,::2],ix[:,1::2])
 wins=np.bincount(ix[:,0],minlength=len(ratings))/n
 print(scale,[(names[i],round(wins[i],3)) for i in np.argsort(-wins)])
if __name__=='__main__':
 for scale in [360,410,460]:sim(scale)
