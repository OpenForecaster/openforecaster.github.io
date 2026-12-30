"""Men's World Cup Pool D. England 4-1 Pakistan, India 3-1 Wales per 119e,119.
Estimated neutral scoring rates, with correlated variation in team quality.
Resolve points, wins, goal difference, goals scored then randomize residual ties."""
import numpy as np
rng=np.random.default_rng(20260815)
def pool(delta,n=125000):
 edge=rng.normal(0,.14,(n,4))
 edge[:,0]+=delta
 edge[:,1]-=delta
 points=np.zeros((n,4)); wins=np.zeros_like(points)
 gf=np.zeros_like(points);gd=np.zeros_like(points)
 def game(a,b,x,y):
  points[:,a]+=3*(x>y)+(x==y)
  points[:,b]+=3*(y>x)+(x==y)
  wins[:,a]+=x>y;wins[:,b]+=y>x
  gd[:,a]+=x-y;gd[:,b]+=y-x
  gf[:,a]+=x;gf[:,b]+=y
 game(0,2,4,1);game(1,3,3,1)
 for a,b,x,y in [(0,1,2.38,1.99),(2,3,2.45,1.77),(0,3,3.83,1.07),(1,2,3.15,1.6)]:
  ratio=np.exp(.7*(edge[:,a]-edge[:,b]))
  game(a,b,rng.poisson(x*ratio),rng.poisson(y/ratio))
  if (a,b)==(0,1):clash=points[:,0]-points[:,1]
 order=points*1e6+wins*1e4+gd*100+gf+rng.random((n,4))
 champion=order.argmax(axis=1)
 print('Strength adjustment',delta,'ENG v IND W/D/L',np.round([(clash>0).mean(),(clash==0).mean(),(clash<0).mean()],4))
 print('Pool winners ENG IND PAK WAL',np.round(np.bincount(champion,minlength=4)/n,5))
for delta in (-.06,0,.06):pool(delta)
