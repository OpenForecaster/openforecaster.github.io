"""Estimate Golden Boot probabilities conditional on July 8 news and WC bracket scenarios.
Each knockout round has a different number of games actually contested by each
nation. Goal and assist means depend on advancing and on the team's role for the
player, including penalty takers. This approximates the leading field rather
than modeling every player. Assists and playing-time tiebreakers are uncertain.
"""
import contextlib,runpy,io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 data=runpy.run_path(str(Path(__file__).with_name('worldcup_2026-07-08.py')))
np=data['np']; n=data['n']; ix=data['ix']; w=data['w']; los=data['los']; rng=data['rng']
# name, team, goals, assists estimate, min estimate, goals & assists per knockout, final group goal expectation
contenders=[
('Messi','Argentina',8,1,461,.66,.34,0),
('Mbappe','France',7,2,482,.79,.265,0),
('Haaland','Norway',7,0,416,.811,.14,0),
('Dembele','France',4,1,335,.415,.27,0),
('Kane','England',6,1,489,.704,.18,0),
('Oyarzabal','Spain',4,1,364,.515,.18,0),
('Saibari','Morocco',3,0,358,.158,.08,0),
('Manzambi','Switzerland',3,1,355,.29,.145,0),
('Martinez','Argentina',1,0,118,.37,.15,0),
('Lamine Yamal','Spain',1,1,428,.32,.32,0),
('Olise','France',1,4,360,.29,.33,0),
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

# Sporting News, July 8: average power-adjusted DK, FD, MGM and bet365.
from scipy.optimize import brentq
price={'Messi':[120,120,110,110],'Mbappe':[140,140,130,137],'Haaland':[700,750,600,700],'Kane':[800,900,700,800],'Dembele':[5000,5000,5000,4000],'Oyarzabal':[5000,7000,4000,4000],'Bellingham':[10000,12500,10000,8000]}
def adjust(row):
 a=100/(100+row)
 return a**brentq(lambda x:sum(a**x)-.99,.5,2)
a=np.mean([adjust(row) for row in np.array(list(price.values())).T],axis=0)
print('Power adjusted',dict(zip(price,np.round(a,4))))
print('Blend', {t[0]:round(.48*p[j]+.52*dict(zip(price,a)).get(t[0],0.),4) for j,t in enumerate(contenders) if t[0] in price})
