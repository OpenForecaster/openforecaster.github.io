"""09/08. 210,866,872,1204,1305,1348,190 #1–5. Blockx rib pain and
Van de Zandschulp 5h13 after previous five-setter. Tuesday early matches
Tiafoe and Sabalenka advanced. Late matches still pending. Vary relative
strength scale and Shelton odds. Monday price for Shelton .25 to .27.
"""
import numpy as np
rng=np.random.default_rng(20260908)
men=['Zverev','van de Zandschulp','Khachanov','Blockx','Tiafoe','Michelsen','Shelton','Alcaraz']
women=['Sabalenka','Noskova','Pegula','Navarro','Gauff','Andreeva','Rybakina','Zheng']
def sim(wta=False,scale=360,shelton=.26,n=160000):
 names=women if wta else men
 ratings=np.array([2165,1986,2107,1965,2152,2028,2123,2022] if wta else [2191,1927,2025,1988,2085,2049,2141,2315])
 ix=np.tile(np.arange(8),(n,1))
 r=ratings+rng.normal(0,39 if wta else 35,(n,len(ratings)))
 while ix.shape[1]>1:
  vals=np.take_along_axis(r,ix,axis=1)
  p=1/(1+10**((vals[:,1::2]-vals[:,::2])/scale))
  if ix.shape[1]==8:
   if wta:
    p[:,0]=1
    p[:,1]=.7*p[:,1]+.3*.74 # Pegula leads H2H 4-0
   else:
    p[:,2]=1
    p[:,3]=.23*p[:,3]+.77*shelton
   print('QF',p.mean(axis=0).round(3))
  ix=np.where(rng.random(p.shape)<p,ix[:,::2],ix[:,1::2])
  if ix.shape[1]==2 and not wta:
   print('Furthest US',np.mean(ix[:,1]!=6).round(3),'Tiafoe',np.mean(ix[:,1]==6).round(3),'Shelton')
 wins=np.bincount(ix[:,0],minlength=len(ratings))/n
 print(scale,[(names[i],round(wins[i],3)) for i in np.argsort(-wins)[:7]])
if __name__=='__main__':
 for scale in [335,360,400]:sim(scale=scale)
 for s in [.40,1.]:sim(shelton=s)
 for scale in [360,410,460]:sim(True,scale)
