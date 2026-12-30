"""Estimate Golden Boot probabilities conditional on July 10 news and WC bracket scenarios.
Each knockout round has a different number of games actually contested by each
nation. Goal and assist means depend on advancing and on the team's role for the
player, including penalty takers. This approximates the leading field rather
than modeling every player. Assists and playing-time tiebreakers are uncertain.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-07-10.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
# name, team, goals, assists estimate, min estimate, goals & assists per knockout, final group goal expectation
contenders=[
('Messi','Argentina',8,1,461,.66,.34,0),
('Mbappe','France',8,3,575,.79,.265,0),
('Haaland','Norway',7,0,416,.811,.14,0),
('Dembele','France',5,1,419,.415,.27,0),
('Kane','England',6,1,489,.704,.18,0),
('Oyarzabal','Spain',4,1,441,.515,.18,0),
('Martinez','Argentina',1,0,118,.37,.15,0),
('Lamine Yamal','Spain',1,1,521,.32,.32,0),
('Olise','France',1,4,448,.29,.33,0),
('Bellingham','England',4,1,390,.32,.21,0)]
scores=[]
cache={}
for name,team,goals,assists,mins,rate,ast,extra in contenders:
 if team not in cache:
  teamix=ix(team)
  wins=sum((w[i]==teamix).astype(int) for i in range(73,105) if i not in data['known'])
  losses=sum((los[i]==teamix).astype(int) for i in range(73,105) if i not in data['known'])
  cache[team]=wins,losses
 wins,losses=cache[team]
 opportunities=1.19*wins+.55*losses
 g=goals+rng.poisson(rate*opportunities+extra)
 a=assists+rng.poisson(ast*(opportunities+extra))
 m=mins+(wins+losses)*rng.normal(88,8,n)+(0 if extra==0 else (23 if name=='Messi' else 76))+rng.normal(0,12,n)
 scores.append(g*100 + a - m/1000)
p=np.bincount(np.argmax(scores,axis=0),minlength=len(scores))/n
print({contenders[i][0]:round(p[i],4) for i in np.argsort(-p)[:14]})


# FOX Sports gives Mbappe +105 and Messi +150. Adjust head-to-head while
# keeping estimated chance that one of these two wins.
top=p[:2].sum()
book=np.array([100/250,100/205])
p[:2]=.64*p[:2]+.36*top*book/book.sum()
print('Boot blend', {contenders[i][0]:round(p[i],4) for i in np.argsort(-p)[:5]})
