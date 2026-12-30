"""Last 16 at Wimbledon. Estimates on a subjective Elo scale, in draw order.
A completed game may be entered via the first or second player's name, keyed by round and index.
"""
import numpy as np
from collections import Counter
women=['Sabalenka','Osaka','Muchova','Krejcikova','Pegula','Jovic','Bencic','Gauff','Paolini','Eala','Kostyuk','Krueger','Mertens','Bouzkova','Noskova','Keys']
men=['Sinner','Mochizuki','Hurkacz','Struff','Auger-Aliassime','Davidovich Fokina','Safiullin','Djokovic','Dimitrov','Fery','de Minaur','Cobolli','Fritz','Bublik','Lehecka','Zverev']
wt=[2150,2063,2050,1974,2052,1888,1980,2028,1975,1906,2036,1830,1958,1897,2031,2003]
mt=[2344,1760,1984,1891,2060,1953,1880,2129,1988,1901,2062,2041,2111,2013,2002,2152]
def sim(names,rate,scale,locks=None,N=120000):
 rng=np.random.default_rng(704)
 ix=np.arange(N)[:,None]
 r=np.array(rate)+rng.normal(0,37,(N,16))
 b=np.tile(np.arange(16),(N,1))
 def summary(index):
  return {names[i]:round(v/len(index),4) for i,v in Counter(index).most_common(10)}
 for k in range(4):
  a,c=b[:,::2],b[:,1::2]
  d=r[ix,a]-r[ix,c]
  if names==men:
   d+=((a==0)&(c==15))*23  # Sinner has won the last nine meetings, prices imply roughly 79%
  else:
   d-=((a==2)&(c==7))*16  # H2H and FanDuel imply near even with Muchova slightly ahead
   d-=((a==8)&(c==10))*25  # Kostyuk in form before facing Paolini
  b=np.where(rng.random(d.shape)<1/(1+10**(-d/scale)),a,c)
  for p,name in (locks or {}).get(k,{}).items():
   assert np.all((a[:,p]==names.index(name))|(c[:,p]==names.index(name)))
   b[:,p]=names.index(name)
  if k==1 and names==men:
   # July 9 official order per AFP. Fery vs Zverev first, then Sinner vs Djokovic.
   early=0.
  if k==2 and names==men:
   print('First finalist',summary(np.where(rng.random(N)<early,b[:,0],b[:,1])))
   print('First finalist if first half goes first',summary(b[:,0]))
   print('First finalist if second half goes first',summary(b[:,1]))
  if k==3:print('Champion',scale,summary(b[:,0]))
wlocks={0:{0:'Osaka',1:'Muchova',2:'Pegula',3:'Gauff',4:'Paolini',5:'Kostyuk',6:'Mertens',7:'Noskova'},1:{0:'Muchova',1:'Gauff',2:'Kostyuk',3:'Noskova'},2:{0:'Muchova',1:'Noskova'},3:{0:'Noskova'}}
mlocks={0:{0:'Sinner',1:'Struff',2:'Auger-Aliassime',3:'Djokovic',4:'Fery',5:'Cobolli',6:'Fritz',7:'Zverev'},1:{0:'Sinner',1:'Djokovic',2:'Fery',3:'Zverev'},2:{0:'Sinner',1:'Zverev'}}
if __name__=='__main__':
 for scale in [325,370,415]: sim(women,wt,scale,wlocks)
 for scale in [340,380]: sim(men,mt,scale,mlocks)
