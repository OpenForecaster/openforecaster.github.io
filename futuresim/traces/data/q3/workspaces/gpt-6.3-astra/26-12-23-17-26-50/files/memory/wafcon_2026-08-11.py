"""WAFCON through August 11. Semifinal odds 102p #2 and injury 102o #3. August 9 BBC, AP and ESPN 116 #1,2,4, CAF match reports & fixtures 102k (July 26).
H2H, mini-table, H2H recheck for remaining two-way tie, goal difference, goals.
Vary team strength assumptions, especially Nigeria vs Zambia and Malawi."""
import numpy as np
from itertools import combinations
from collections import Counter
teams=['Morocco','Algeria','Senegal','Kenya','South Africa','Ivory Coast','Tanzania','Burkina Faso','Nigeria','Zambia','Egypt','Malawi','Ghana','Cameroon','Mali','Cape Verde']
played={(0,3):(4,0),(1,2):(2,0),(4,6):(1,2),(5,7):(4,1),(8,11):(2,3),(9,10):(6,0),(12,15):(2,0),(13,14):(2,1),(0,1):(1,0),(2,3):(1,0),(4,5):(2,2),(6,7):(1,2),(8,9):(1,0),(10,11):(1,3),(12,13):(0,1),(14,15):(3,2),(0,2):(0,0),(1,3):(2,0),(4,7):(1,0),(5,6):(2,1),(8,10):(6,2),(9,11):(2,1),(13,15):(1,1),(12,14):(1,1)}
def sim(strength,scale,seed,n=110000):
 rng=np.random.default_rng(seed)
 r=(strength+rng.normal(0,51,(n,16)))*scale
 x=np.arange(n)
 def group(start):
  matches=[]
  pts=np.zeros((n,4),int)
  gd=np.zeros_like(pts)
  gf=np.zeros_like(pts)
  for i,j in combinations(range(4),2):
   u,v=start+i,start+j
   if (u,v) in played:
    a,b=played[(u,v)]
    a=np.full(n,a);b=np.full(n,b)
   else:
    d=(r[:,u]-r[:,v])/450
    a=rng.poisson(1.23*np.exp(d)); b=rng.poisson(1.23*np.exp(-d))
   pa=3*(a>b)+(a==b);pb=3*(a<b)+(a==b)
   pts[:,i]+=pa;pts[:,j]+=pb
   gf[:,i]+=a;gf[:,j]+=b;gd[:,i]+=a-b;gd[:,j]+=b-a
   matches.append((i,j,a,b,pa,pb))
  h=np.zeros_like(pts)
  for i,j,a,b,pa,pb in matches:
   tied=pts[:,i]==pts[:,j]
   h[:,i]+=tied*(10000*pa+100*(a-b)+a)
   h[:,j]+=tied*(10000*pb+100*(b-a)+b)
  h2=np.zeros_like(pts)
  for i,j,a,b,pa,pb in matches:
   tied=(h[:,i]==h[:,j])&(pts[:,i]==pts[:,j])
   h2[:,i]+=tied*pa;h2[:,j]+=tied*pb
  # Group C result confirms H2H goals after mini-table.
  other=np.zeros((n,1),bool)
  order=np.lexsort((rng.random((n,4)),-gf,-gd,-h2,-h,-gf*other,-gd*other,-pts),axis=1)
  return [start+order[:,i] for i in [0,1]]
 def ko(a,b):
  w=np.where(rng.random(n)<1/(1+10**((r[x,b]-r[x,a])/375)),a,b)
  for u,v,win in [(0,4,0),(5,1,1),(13,8,13),(11,12,11)]:
   w=np.where(((a==u)&(b==v))|((a==v)&(b==u)),win,w)
  pair=((a==0)&(b==13))|((a==13)&(b==0))
  if pair.any():
   # Mix the market estimate and simulation, preserving uncertain team strengths.
   w=np.where(pair & (rng.random(n)<.73),np.where(rng.random(n)<match,0,13),w)
  return w
 a,b,c,d=map(group,[0,4,8,12])
 assert all(np.all(arr==idx) for arr,idx in zip([*a,*b,*c,*d],[0,1,5,4,11,8,13,12]))
 left=ko(ko(a[0],b[1]),ko(d[0],c[1]))
 right=ko(ko(b[0],a[1]),ko(c[0],d[1]))
 return np.array([np.bincount(y,minlength=16)/n for y in [*c,ko(left,right)]]),np.bincount(np.minimum(left,right)*16+np.maximum(left,right),minlength=256)/n
# 1X2 Morocco odds. Assume between 54% and 60% chance of winning after a regulation tie.
books=np.array([[1.64,3.3,4.9],[1.69,3.4,5.27],[1.67,3.38,4.85]])
raw=1/books
p90=(raw/raw.sum(1,keepdims=True)).mean(0)
match=p90[0]+p90[1]*.575
print('Regulation',p90,'Morocco advance estimate from book',match)
if __name__=='__main__':
 # Shift both Morocco and Cameroon slightly towards match odds, and
 # subtract a small amount from Algeria after starter Ikene ruled out, allowing
 # for strong record in tune-ups vs Zambia.
 results=[]
 for k,sub in enumerate([[1850,1715,1445,1612],[1830,1745,1420,1655],[1808,1764,1415,1700]]):
  strength=np.array([1798,1614,1544,1377,1681,1584,1485,1435,*sub,1650,1661,1521,1368])
  for z in [.92,1.08]:
   r,p=sim(strength,z,28072026+k)
   results.append((r,p))
   print(sub,z,"champion Morocco, Algeria, Malawi and Cameroon",r[2,[0,1,11,13]].round(3))
 means,p=[np.mean(v,0) for v in zip(*results)]
 assert np.count_nonzero(p)==4 and np.isclose(p.sum(),1) and np.count_nonzero(means[2])==4
 print([(teams[k],round(means[2,k],4)) for k in (-means[2]).argsort()[:4]])
 print([(', '.join(sorted([teams[k//16],teams[k%16]])),round(p[k],4)) for k in (-p).argsort()[:4]])
