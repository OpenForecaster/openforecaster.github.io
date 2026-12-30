"""Estimate Golden Boot probabilities conditional on June 26 news and WC bracket scenarios.
Each knockout round has a different number of games actually contested by each
nation. Goal and assist means depend on advancing and on the team's role for the
player, including penalty takers. This approximates the leading field rather
than modeling every player. Assists and playing-time tiebreakers are uncertain.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-06-26.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
# name, team, goals, assists estimate, min estimate, goals & assists per knockout, final group goal expectation
contenders=[
('Messi','Argentina',5,0,165,.635,.34,.33),
('Mbappe','France',4,2,242,.79,.265,0),
('Haaland','Norway',4,0,160,.76,.14,0),
('Dembele','France',4,0,184,.415,.27,0),
('Vinicius','Brazil',4,1,236,.475,.25,0),
('Kane','England',2,0,180,.675,.18,1.04),
('Oyarzabal','Spain',2,1,140,.485,.18,.51),
('Ronaldo','Portugal',2,0,170,.61,.12,.58),
('Undav','Germany',3,2,188,.49,.21,0),
('Brobbey','Netherlands',3,0,194,.435,.155,0),
('Cunha','Brazil',3,0,175,.375,.15,0),
('Saibari','Morocco',3,0,220,.365,.155,0),
('David','Canada',3,0,230,.48,.16,0),
('Manzambi','Switzerland',3,0,180,.29,.145,0),
('Havertz','Germany',2,0,180,.39,.2,0),
('Alvarez','Argentina',1,0,110,.37,.15,.86),
('Gakpo','Netherlands',2,1,201,.36,.19,0),
('Lamine Yamal','Spain',1,1,170,.32,.32,.45),
('Olise','France',1,2,204,.29,.33,0),
('Balogun','United States',2,0,178,.4,.16,0),
('Ueda','Japan',2,1,180,.45,.12,0),
('Quinones','Mexico',2,0,220,.36,.14,0)]
scores=[]
cache={}
for name,team,goals,assists,mins,rate,ast,extra in contenders:
 if team not in cache:
  teamix=ix(team)
  wins=sum((w[i]==teamix).astype(int) for i in range(73,105))
  losses=sum((los[i]==teamix).astype(int) for i in range(73,105))
  cache[team]=wins,losses
 wins,losses=cache[team]
 opportunities=1.19*wins+.55*losses
 g=goals+rng.poisson(rate*opportunities+extra)
 a=assists+rng.poisson(ast*(opportunities+extra))
 m=mins+(wins+losses)*rng.normal(81,8,n)+(0 if extra==0 else (23 if name=='Messi' else 76))+rng.normal(0,12,n)
 scores.append(g*100 + a - m/1000)
p=np.bincount(np.argmax(scores,axis=0),minlength=len(scores))/n
print({contenders[i][0]:round(p[i],4) for i in np.argsort(-p)[:14]})
