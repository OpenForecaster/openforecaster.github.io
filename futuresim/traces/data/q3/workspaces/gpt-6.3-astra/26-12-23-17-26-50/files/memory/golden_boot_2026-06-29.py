"""Estimate Golden Boot probabilities conditional on June 29 news and WC bracket scenarios.
Each knockout round has a different number of games actually contested by each
nation. Goal and assist means depend on advancing and on the team's role for the
player, including penalty takers. This approximates the leading field rather
than modeling every player. Assists and playing-time tiebreakers are uncertain.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-06-29.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
# name, team, goals, assists estimate, min estimate, goals & assists per knockout, final group goal expectation
contenders=[
('Messi','Argentina',6,0,203,.66,.34,0),
('Mbappe','France',4,2,242,.79,.265,0),
('Haaland','Norway',4,0,160,.76,.14,0),
('Dembele','France',4,0,184,.415,.27,0),
('Vinicius','Brazil',4,1,326,.475,.25,0),
('Kane','England',3,0,251,.675,.18,0),
('Oyarzabal','Spain',2,1,190,.485,.18,0),
('Ronaldo','Portugal',2,0,255,.55,.12,0),
('Undav','Germany',3,2,242,.49,.21,0),
('Brobbey','Netherlands',3,0,194,.435,.155,0),
('Cunha','Brazil',3,0,248,.375,.15,0),
('Saibari','Morocco',3,0,220,.365,.155,0),
('David','Canada',3,0,325,.48,.16,0),
('Manzambi','Switzerland',3,0,180,.29,.145,0),
('Havertz','Germany',3,0,269,.39,.2,0),
('Martinez','Argentina',1,0,118,.37,.15,0),
('Sarr','Senegal',3,0,223,.36,.19,0),
('Gakpo','Netherlands',2,1,201,.36,.19,0),
('Lamine Yamal','Spain',1,1,250,.32,.32,0),
('Olise','France',1,2,204,.29,.33,0),
('Balogun','United States',2,0,178,.4,.16,0),
('Ueda','Japan',2,1,180,.45,.12,0),
('Quinones','Mexico',2,0,220,.36,.14,0)]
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
 # Live game. Goals in first 90 included above. Only remaining stoppage and possible ET count.
 if team=='Germany': opportunities=opportunities-np.where(w[74]==ix(team),.79,.38)
 # Weak opening opponent and higher expected goals for Argentina, France and England
 if team in ('Argentina','England','France'): opportunities+=dict(Argentina=.32,England=.13,France=.11)[team]
 g=goals+rng.poisson(rate*opportunities+extra)
 a=assists+rng.poisson(ast*(opportunities+extra))
 m=mins+(wins+losses)*rng.normal(81,8,n)-(56 if team=='Germany' else 0)+(0 if extra==0 else (23 if name=='Messi' else 76))+rng.normal(0,12,n)
 scores.append(g*100 + a - m/1000)
p=np.bincount(np.argmax(scores,axis=0),minlength=len(scores))/n
print({contenders[i][0]:round(p[i],4) for i in np.argsort(-p)[:14]})
