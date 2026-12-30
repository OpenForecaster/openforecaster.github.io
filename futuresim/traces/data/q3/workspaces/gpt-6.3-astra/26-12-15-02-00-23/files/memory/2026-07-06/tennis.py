"""Last 16 at Wimbledon. Estimates on a subjective Elo scale, in draw order.
A completed game may be entered via the first or second player's name, keyed by round and index.
"""
import numpy as np
from collections import Counter
women=['Sabalenka','Osaka','Muchova','Krejcikova','Pegula','Jovic','Bencic','Gauff','Paolini','Eala','Kostyuk','Krueger','Mertens','Bouzkova','Noskova','Keys']
men=['Sinner','Mochizuki','Hurkacz','Struff','Auger-Aliassime','Davidovich Fokina','Safiullin','Djokovic','Dimitrov','Fery','de Minaur','Cobolli','Fritz','Bublik','Lehecka','Zverev']
wt=[2150,2063,2014,1974,2052,1888,1980,1988,1975,1906,2005,1830,1958,1897,2010,2003]
mt=[2344,1760,1984,1891,2060,1953,1880,2148,1988,1908,2062,2032,2114,2013,2002,2110]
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
   d+=((a==12)&(c==15))*65  # Fritz has won last seven against Zverev
  b=np.where(rng.random(d.shape)<1/(1+10**(-d/scale)),a,c)
  if k==0 and names==men and 7 not in (locks or {}).get(0,{}):
   # Curfew at Zverev up two sets, 3-3. Remove once a result becomes available.
   b[:,7]=np.where(rng.random(N)<.929,15,14)
  for p,name in (locks or {}).get(k,{}).items():
   assert np.all((a[:,p]==names.index(name))|(c[:,p]==names.index(name)))
   b[:,p]=names.index(name)
  if k==1 and names==men:
   # Higher profile semifinal could be scheduled later. Timing underdetermined until the order is released.
   early=np.where((b[:,0]==0)&(b[:,1]==7),.405,.523)
  if k==2 and names==men:
   print('First finalist',summary(np.where(rng.random(N)<early,b[:,0],b[:,1])))
   print('First finalist if first half goes first',summary(b[:,0]))
   print('First finalist if second half goes first',summary(b[:,1]))
  if k==3:print('Champion',scale,summary(b[:,0]))
wlocks={0:{0:'Osaka',1:'Muchova',2:'Pegula',3:'Gauff',4:'Paolini',5:'Kostyuk',6:'Mertens',7:'Noskova'}}
mlocks={0:{0:'Sinner',1:'Struff',2:'Auger-Aliassime',3:'Djokovic',4:'Fery',5:'Cobolli',6:'Fritz'}}
if __name__=='__main__':
 for scale in [325,370,415]: sim(women,wt,scale,wlocks)
 for scale in [340,380]: sim(men,mt,scale,mlocks)
