"""Women's US Open R16 sensitivity. 138,617,675,710,720,741 and 190 #4,
190p #3. Simulate both possible top-half quarter pairings pending confirmation.
Late R3 results unavailable for Rybakina, Osaka and Gauff's opponent.
These are subjective probabilities and ratings. Recheck pairings once available.
"""
import numpy as np
rng=np.random.default_rng(20260905)
names=['Sabalenka','Townsend','Navarro','Kalinskaya','Noskova','Kostyuk','Pegula','Cirstea',
 'Andreeva','Potapova','Gauff','Jovic','Eala','Swiatek','Zheng','Rybakina','Starodubtseva','Osaka','alternate']
ratings=np.array([2168,1855,1945,1945,1978,1947,2091,1895,2025,1897,2140,1932,1920,2113,1995,2082,1853,1988,1877])
def sim(scale=400,swap=False,n=130000):
 ix=np.tile(np.array([0,1,2,3,4,5,6,7,8,9,10,11,13,14,15,17]),(n,1))
 if swap: ix[:,2:6]=ix[:,[4,5,2,3]]
 ix[:,11]+=rng.random(n)>.583
 ix[:,14]+=rng.random(n)>.852
 ix[:,15]+=rng.random(n)>.787
 r=ratings+rng.normal(0,39,(n,len(ratings)))
 while ix.shape[1]>1:
  vals=np.take_along_axis(r,ix,axis=1)
  p=1/(1+10**((vals[:,1::2]-vals[:,::2])/scale))
  if ix.shape[1]==16:
   p[:,0]=.845*.74+p[:,0]*.26
   p[:,3]=.737*.74+p[:,3]*.26
  ix=np.where(rng.random(p.shape)<p,ix[:,::2],ix[:,1::2])
 wins=np.bincount(ix[:,0],minlength=len(ratings))/n
 print(scale,swap,[(names[i],round(wins[i],3)) for i in np.argsort(-wins)[:7]])
if __name__=='__main__':
 for scale in [360,410,460]:
  for swap in [False,True]:sim(scale,swap)
