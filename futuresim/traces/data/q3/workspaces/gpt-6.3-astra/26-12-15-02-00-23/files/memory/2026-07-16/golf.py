"""Simulate outright halfway leadership at Royal Birkdale, given July 16 leaderboard and Friday tee times.
Skill represents estimated strokes per round better than field. Weather adjustment from morning to afternoon.
The lower part of the field is approximate and included to avoid overestimating the top players.
"""
import numpy as np
leaders=[
 ('Jackson Suber',-5,.47,0),('Sungjae Im',-4,.87,.78),('Daniel Brown',-4,.31,.78),
 ('Bryson DeChambeau',-3,1.72,1),('Cameron Young',-3,1.64,.25),('Robert MacIntyre',-3,1.48,.73),
 ('Francesco Molinari',-3,-.24,.85),('Thomas Detry',-3,.50,.60),('Alex Smalley',-3,.64,.96),
 ('Pierceson Coody',-3,.83,.08),('Ryan Gerard',-3,.86,1),('MJ Daffue',-3,-.51,1),
 ('Scottie Scheffler',-2,2.38,1),('Collin Morikawa',-2,1.40,.20),('Si Woo Kim',-2,1.05,.5),('Henrik Stenson',-2,-.44,.5)]
def estimate(gap=.7,sd=2.79,skill=1,N=155000):
 rng=np.random.default_rng(716)
 field=list(leaders)
 for score,num in [(-2,7),(-1,18),(0,19),(1,20),(2,20),(3,17),(4,16),(5,12),(7,11)]:
  for i in range(num):
   field.append(('field',score,min(1.7,rng.normal(.22-.115*score,.72)),rng.uniform()))
 keys,curr,sg,pm=zip(*field)
 size=len(keys)
 s=np.array(curr)-np.array(sg)*skill
 count=np.zeros(size)
 for j in range(0,N,5000):
  n=min(5000,N-j)
  gust=rng.normal(gap,.54,(n,1))*np.array(pm)
  z=rng.normal(size=(n,size))
  # modestly thinner left tail for exceptionally low rounds
  friday=np.rint(1.42+s+gust+sd*z+.095*(z**2-1))
  tied=friday==friday.min(axis=1,keepdims=True)
  count+=tied[tied.sum(axis=1)==1].sum(axis=0)
 prob=count/count.sum()
 print('PM gap',gap,'sd',sd,'skill',skill,'solo',round(count.sum()/N,3), 'first 16 share',round(prob[:16].sum(),3))
 print(', '.join('%s %.4f'%(keys[i],prob[i]) for i in np.argsort(-prob)[:10]))
if __name__=='__main__':
 for args in [(0,),(.72,),(1.4,),(.72,2.65,1.14),(.72,2.9,.85)]:estimate(*args)
