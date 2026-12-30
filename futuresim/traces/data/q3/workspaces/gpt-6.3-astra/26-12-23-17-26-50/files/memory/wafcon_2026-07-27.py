"""July 27 WAFCON forecast. Results from 116. Two-way tiebreaker by head-to-head,
goal difference approximation after a drawn head-to-head or for multiple ties."""
import numpy as np
from itertools import combinations
from collections import Counter
def wafcon(n=140000):
 team=['Morocco','Algeria','Senegal','Kenya','South Africa','Ivory Coast','Tanzania','Burkina Faso','Nigeria','Zambia','Egypt','Malawi','Ghana','Cameroon','Mali','Cape Verde']
 # Prior relative strengths, including Morocco hosting. Two scales to vary uncertainty.
 strength=np.array([1795,1560,1550,1370,1703,1540,1497,1418,1870,1700,1480,1485,1685,1580,1525,1360])
 for scale in [.9,1.1]:
  rng=np.random.default_rng(27072026)
  r=(strength+rng.normal(0,43,(n,16)))*scale
  x=np.arange(n)
  def group(start):
   teams=np.arange(start,start+4)
   table=np.zeros((n,4))
   records=[]
   for i,j in combinations(range(4),2):
    d=(r[:,start+i]-r[:,start+j])/450
    a=rng.poisson(1.23*np.exp(d)); b=rng.poisson(1.23*np.exp(-d))
    if (start,i,j)==(0,0,3):a[:]=4;b[:]=0
    if (start,i,j)==(0,1,2):a[:]=2;b[:]=0
    if (start,i,j)==(4,0,2):a[:]=1;b[:]=2
    if (start,i,j)==(4,1,3):a[:]=4;b[:]=1
    records.append((i,j,a-b))
    table[:,i]+=3*(a>b)+(a==b)+.02*(a-b)+.001*a
    table[:,j]+=3*(a<b)+(a==b)+.02*(b-a)+.001*b
   pts=np.rint(table)
   for i,j,margin in records:
    tied=(pts[:,i]==pts[:,j])&((pts==pts[:,i,None]).sum(1)==2)&(margin!=0)
    table[tied,i]=pts[tied,i]+.20*np.sign(margin[tied])
    table[tied,j]=pts[tied,j]-.20*np.sign(margin[tied])
   order=np.argsort(-(table+.0001*rng.random(table.shape)),axis=1)
   return [teams[order[:,k]] for k in (0,1)]
  def ko(a,b):return np.where(rng.random(n)<1/(1+10**((r[x,b]-r[x,a])/375)),a,b)
  a,b,c,d=[group(i) for i in [0,4,8,12]]
  print("South Africa 1st and 2nd",[(y==4).mean() for y in b])
  left=ko(ko(a[0],b[1]),ko(d[0],c[1]))
  right=ko(ko(b[0],a[1]),ko(c[0],d[1]))
  print('WAFCON scale',scale,'Group A won by Morocco',(a[0]==0).mean())
  print([(team[k],round(j/n,4)) for k,j in Counter(ko(left,right)).most_common(8)])
  print([(', '.join(sorted([team[k//16],team[k%16]])),round(j/n,4)) for k,j in Counter(np.minimum(left,right)*16+np.maximum(left,right)).most_common(9)])
if __name__=='__main__':wafcon()
