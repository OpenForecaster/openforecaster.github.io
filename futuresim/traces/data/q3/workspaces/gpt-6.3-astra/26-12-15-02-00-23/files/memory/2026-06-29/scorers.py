"""Simulate Golden Boot after Brazil's last-32 win, Germany tied at 90 minutes. Update starting totals and completed matches daily.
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
'Messi':('Argentina',6,0,196,.76,.275,.32),
'Mbappe':('France',4,1,245,.94,.33,.23),
'Dembele':('France',4,0,190,.58,.21,.24),
'Haaland':('Norway',4,0,175,1.05,.395,.13),
'Vinicius':('Brazil',4,1,326,.61,.215,.265),
'Kane':('England',3,0,244,.82,.29,.145),
'Oyarzabal':('Spain',2,1,211,.63,.24,.14),
'Manzambi':('Switzerland',3,0,205,.45,.17,.13),
'Havertz':('Germany',3,1,319,.52,.18,.18),
'Undav':('Germany',3,2,162,.46,.17,.1),
'David':('Canada',3,0,341,.68,.22,.14),
'Cunha':('Brazil',3,0,302,.49,.18,.18),
'Saibari':('Morocco',3,0,242,.38,.14,.12),
'Ronaldo':('Portugal',2,0,242,.73,.265,.12),
'Brobbey':('Netherlands',3,0,190,.49,.18,.12),
'Sarr':('Senegal',3,0,216,.49,.17,.16),
'Gakpo':('Netherlands',2,1,228,.48,.18,.20)}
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
  fraction=.32 if j==74 else 1.0
  apps+=fraction*(won|lost)
  wins+=fraction*won*np.clip(1+(1950-strengths[r[-j]])*.00094,.8,1.22)
  losses+=fraction*lost*np.clip(1+(1950-strengths[r[j]])*.00094,.8,1.22)
 exposure[team]=wins,losses,apps
for mult in [.77,1,1.23]:
 values=[]
 for k,(team,g,a,m,gw,gl,ar) in players.items():
  wins,losses,apps=exposure[team]
  if k=='Undav' and '74' not in done: # substituted before extra time
   wins=wins-.32*(r[74]==names.index(team))*np.clip(1+(1950-ratings['Paraguay'])*.00094,.8,1.22)
   losses=losses-.32*(r[-74]==names.index(team))*np.clip(1+(1950-ratings['Paraguay'])*.00094,.8,1.22)
   apps=apps-.32
  rate=(wins*gw+losses*gl)*(mult if k=='Messi' else 1)
  # Player form uncertainty
  goals=g+rng.poisson(rate*rng.gamma(18,1/18,N))
  assists=a+rng.poisson(ar*apps)
  minutes=m+apps*85+rng.normal(0,19,N)
  values.append(goals+assists/10-minutes/100000)
 print('Messi multiplier',mult,dict(zip(players,(np.bincount(np.argmax(values,axis=0),minlength=len(players))/N).round(3))))
