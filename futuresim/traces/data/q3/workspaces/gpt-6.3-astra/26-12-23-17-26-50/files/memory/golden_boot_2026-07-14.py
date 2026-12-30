"""Estimate Golden Boot probabilities conditional on July 14 news and WC bracket scenarios.
Each knockout round has a different number of games actually contested by each
nation. Goal and assist means depend on advancing and on the team's role for the
player, including penalty takers. This approximates the leading field rather
than modeling every player. Assists and playing-time tiebreakers are uncertain.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-07-14.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
# name, team, goals, assists estimate, min estimate, goals & assists per knockout, final group goal expectation
contenders=[
('Messi','Argentina',8,2,581,.655,.34,0),
('Mbappe','France',8,3,649,.79,.265,0),
('Dembele','France',5,2,491,.415,.27,0),
('Kane','England',6,1,596,.704,.18,0),
('Oyarzabal','Spain',5,1,517,.515,.18,0),
('Martinez','Argentina',2,0,145,.37,.15,0),
('Lamine Yamal','Spain',1,1,605,.32,.32,0),
('Olise','France',1,4,521,.29,.33,0),
('Bellingham','England',6,1,499,.409,.21,0)]
scores=[]
cache={}
for name,team,goals,assists,mins,rate,ast,extra in contenders:
 if team not in cache:
  teamix=ix(team)
  wins=sum((w[i]==teamix).astype(int) for i in range(73,105) if i not in data['known'])
  losses=sum((los[i]==teamix).astype(int) for i in range(73,105) if i not in data['known'])
  cache[team]=wins,losses
 wins,losses=cache[team]
 # Include the bronze match. Allow for more scoring and player rotation.
 assert np.all(wins+losses==(1 if team in ('France','Spain') else 2))
 bronze_win=w[103]==ix(team)
 bronze_loss=los[103]==ix(team)
 bronze=1.19*bronze_win+.55*bronze_loss
 playprob={'Mbappe':.92,'Messi':.90,'Kane':.87,'Bellingham':.83}.get(name,.76)
 bronze_factor=1.26*(rng.random(n)<playprob)
 opportunities=1.19*wins+.55*losses+(bronze_factor-1)*bronze
 g=goals+rng.poisson(rate*opportunities+extra)
 a=assists+rng.poisson(ast*(opportunities+extra))
 m=mins+(wins+losses)*rng.normal(88,8,n)+(0 if extra==0 else (23 if name=='Messi' else 76))+rng.normal(0,12,n)
 scores.append(g*100 + a - m/1000)
p=np.bincount(np.argmax(scores,axis=0),minlength=len(scores))/n
print({contenders[i][0]:round(p[i],4) for i in np.argsort(-p)[:14]})


