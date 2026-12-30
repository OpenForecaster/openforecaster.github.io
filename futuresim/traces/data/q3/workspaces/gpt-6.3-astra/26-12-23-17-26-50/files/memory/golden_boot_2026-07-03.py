"""Estimate Golden Boot probabilities conditional on July 3 news and WC bracket scenarios.
Each knockout round has a different number of games actually contested by each
nation. Goal and assist means depend on advancing and on the team's role for the
player, including penalty takers. This approximates the leading field rather
than modeling every player. Assists and playing-time tiebreakers are uncertain.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-07-03.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
# name, team, goals, assists estimate, min estimate, goals & assists per knockout, final group goal expectation
contenders=[
('Messi','Argentina',7,0,294,.66,.34,0),
('Mbappe','France',6,2,326,.79,.265,0),
('Haaland','Norway',5,0,250,.76,.14,0),
('Dembele','France',4,1,258,.415,.27,0),
('Vinicius','Brazil',4,1,326,.475,.25,0),
('Kane','England',5,0,341,.675,.18,0),
('Oyarzabal','Spain',4,1,280,.515,.18,0),
('Ronaldo','Portugal',3,0,325,.55,.12,0),
('Cunha','Brazil',3,0,248,.375,.15,0),
('Saibari','Morocco',3,0,336,.365,.155,0),
('David','Canada',3,0,325,.48,.16,0),
('Manzambi','Switzerland',3,1,266,.29,.145,0),
('Martinez','Argentina',1,0,118,.37,.15,0),
('Lamine Yamal','Spain',1,1,336,.32,.32,0),
('Olise','France',1,4,284,.29,.33,0),
('Balogun','United States',3,0,242,.4,.16,0),
('Quinones','Mexico',3,1,302,.36,.14,0)]
scores=[]
cache={}
for name,team,goals,assists,mins,rate,ast,extra in contenders:
 if team not in cache:
  teamix=ix(team)
  wins=sum((w[i]==teamix).astype(int) for i in range(73,105) if i not in data['known'])
  losses=sum((los[i]==teamix).astype(int) for i in range(73,105) if i not in data['known'])
  cache[team]=wins,losses
 wins,losses=cache[team]
 if name=='Balogun' and 94 not in data['known']:
  # Red card against Bosnia rules him out against Belgium.
  wins=wins-(w[94]==ix(team))
  losses=losses-(los[94]==ix(team))
 opportunities=1.19*wins+.55*losses
 # Credit only the remaining minutes of the live game to Argentina.
 if team=='Argentina' and 86 not in data['known']:
  won=w[86]==ix(team)
  opportunities+=np.where(won,.41-1.19,.06-.55)
  wins=wins-won
  losses=losses-(los[86]==ix(team))
 if team=='France' and 89 not in data['known']:opportunities+=.17
 g=goals+rng.poisson(rate*opportunities+extra)
 a=assists+rng.poisson(ast*(opportunities+extra))
 m=mins+(wins+losses)*rng.normal(81,8,n)+(0 if extra==0 else (23 if name=='Messi' else 76))+rng.normal(0,12,n)
 if team=='Argentina' and 86 not in data['known']:m+=25
 scores.append(g*100 + a - m/1000)
p=np.bincount(np.argmax(scores,axis=0),minlength=len(scores))/n
print({contenders[i][0]:round(p[i],4) for i in np.argsort(-p)[:14]})
