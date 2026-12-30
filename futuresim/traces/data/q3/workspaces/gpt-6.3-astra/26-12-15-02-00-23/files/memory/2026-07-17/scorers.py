"""Simulate Golden Boot after knockout matches 73–102. Update starting totals and completed matches daily.
Means are subjective, with sensitivity to Messi's scoring and opponent strength. Minutes and assists approximate.
"""
import numpy as np
from pathlib import Path
import json
from worldcup import simulate,ratings
N=140000
done=json.loads(Path(__file__).with_name('worldcup_results.json').read_text())
names,r=simulate(N=N,raw=True,locks=done)
# Team, goals, assists, minutes, expected goals with a win and a loss, assists per appearance.
players={
'Messi':('Argentina',8,4,625,.80,.29,.33),
'Mbappe':('France',8,3,593,.97,.34,.23),
'Dembele':('France',5,2,486,.58,.21,.24),
'Haaland':('Norway',7,0,470,1.12,.42,.13),
'Kane':('England',6,1,610,.855,.29,.16),
'Bellingham':('England',6,1,602,.51,.17,.22),
'Oyarzabal':('Spain',5,1,536,.67,.24,.14),
'Manzambi':('Switzerland',3,2,408,.45,.17,.13)}
rng=np.random.default_rng(628)
strengths=np.array([ratings[team] for team in names])
exposure={}
for team,*_ in players.values():
 if team in exposure:continue
 i=names.index(team)
 wins,losses,apps=np.zeros((3,N))
 for j in range(73,105):
  if str(j) in done: continue
  won=r[j]==i
  lost=r[-j]==i
  fraction=.90 if j==103 else 1.0  # Some chance of reduced minutes in the third-place game
  apps+=fraction*(won|lost)
  wins+=fraction*won*np.clip(1+(1950-strengths[r[-j]])*.00094,.8,1.22)
  losses+=fraction*lost*np.clip(1+(1950-strengths[r[j]])*.00094,.8,1.22)
 exposure[team]=wins,losses,apps
for field_time,mult in [(.78,1),(.92,.8),(.92,1),(.92,1.2),(.97,1)]:
 values=[]
 for k,(team,g,a,m,gw,gl,ar) in players.items():
  wins,losses,apps=exposure[team]
  # More open third-place game. Simulate a chance Mbappe sits out or has limited minutes.
  if k=='Mbappe':
   weight=np.where(rng.random(N)<field_time,1.,.04)/.90
   wins,losses,apps=wins*weight,losses*weight,apps*weight
  if k in ('Kane','Bellingham','Dembele'):
   weight=np.where(rng.random(N)<dict(Kane=.69,Bellingham=.47,Dembele=.22)[k],1.,.20)/.90
   wins,losses,apps=wins*weight,losses*weight,apps*weight
  third=team in ('France','England')
  rate=(wins*gw+losses*gl)*(mult if k=='Messi' else 1)*(1+third*(.19 if team=='France' else .17))
  # Player form uncertainty
  goals=g+rng.poisson(rate*rng.gamma(18,1/18,N))
  assists=a+rng.poisson(ar*apps)
  minutes=m+apps*88+rng.normal(0,15,N)
  values.append(goals+assists/10-minutes/100000)
 print('Mbappe availability',field_time,'Messi multiplier',mult,dict(zip(players,(np.bincount(np.argmax(values,axis=0),minlength=len(players))/N).round(3))))
