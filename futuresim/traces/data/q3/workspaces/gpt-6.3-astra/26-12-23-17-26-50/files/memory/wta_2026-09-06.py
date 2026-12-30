"""Women's US Open R16. All R3 and the first two R16 results confirmed.
117, 450, 715, 770, 778. Sabalenka vs Noskova confirmed. Keep prior Pegula
match price approximation pending result. Simulate remaining matches using
subjective hard-court ratings and vary match uncertainty and bottom draw.
"""
import numpy as np
rng=np.random.default_rng(20260906)
names=['Sabalenka','Townsend','Noskova','Kostyuk','Navarro','Kalinskaya','Pegula','Cirstea',
 'Andreeva','Potapova','Gauff','Jovic','Swiatek','Zheng','Rybakina','Osaka']
ratings=np.array([2177,1855,1986,1947,1945,1945,2091,1895,2025,1897,2140,1932,2113,1995,2082,1988])
def sim(scale=400,swap=False,n=130000):
 ix=np.tile(np.arange(16),(n,1))
 if swap: ix[:,8:14]=ix[:,[12,13,10,11,8,9]]
 r=ratings+rng.normal(0,39,(n,len(ratings)))
 while ix.shape[1]>1:
  vals=np.take_along_axis(r,ix,axis=1)
  p=1/(1+10**((vals[:,1::2]-vals[:,::2])/scale))
  if ix.shape[1]==16:
   p[:,0:2]=1
   p[:,3]=.737*.74+p[:,3]*.26
  ix=np.where(rng.random(p.shape)<p,ix[:,::2],ix[:,1::2])
 wins=np.bincount(ix[:,0],minlength=len(ratings))/n
 print(scale,swap,[(names[i],round(wins[i],3)) for i in np.argsort(-wins)[:7]])
if __name__=='__main__':
 for scale in [360,410,460]:
  for swap in [False,True]:sim(scale,swap)
