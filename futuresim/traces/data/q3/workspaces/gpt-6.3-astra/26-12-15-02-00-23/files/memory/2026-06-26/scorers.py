"""Sensitivity test of Golden Boot leaders, conditioned on the simulated knockout path.
Scoring and assist rates are subjective. An unmodeled long tail and UEFA/FIFA assist judgments remain.
"""
import numpy as np
from worldcup import simulate
N=110000
names,r=simulate(N=N,raw=True)
# Country, goals, assists, minutes to date (approx), expected goals in remaining group match, knockout match goal rates on wins and losses, assists per appearance
players={
'Messi':('Argentina',5,0,166,.37,.76,.275,.32),
'Mbappe':('France',4,1,245,0,.91,.33,.23),
'Dembele':('France',4,0,190,0,.58,.21,.24),
'Haaland':('Norway',4,0,175,0,1.05,.395,.13),
'Vinicius':('Brazil',4,1,236,0,.61,.215,.265),
'Kane':('England',2,0,162,.95,.8,.29,.145),
'Oyarzabal':('Spain',2,1,137,.55,.63,.24,.14),
'Undav':('Germany',3,2,100,0,.45,.17,.1),
'David':('Canada',3,0,251,0,.68,.22,.14),
'Cunha':('Brazil',3,0,221,0,.49,.18,.18),
'Saibari':('Morocco',3,0,242,0,.38,.14,.12),
'Ronaldo':('Portugal',2,0,152,.52,.73,.265,.12),
'Brobbey':('Netherlands',3,0,190,0,.49,.18,.12),
'Gakpo':('Netherlands',2,1,228,0,.48,.18,.20)}
rng=np.random.default_rng(625)
for adj in [-.24,0,.24]:
 values=[]
 for k,(team,g,a,m,group,gw,gl,ar) in players.items():
  i=names.index(team)
  wins=sum((r[j]==i).astype(int) for j in range(73,105))
  losses=sum((r[-j]==i).astype(int) for j in range(73,105))
  if k=='Messi':group+=adj
  goals=g+rng.poisson(group+wins*gw+losses*gl)
  assists=a+rng.poisson(ar*(wins+losses+(group>0)*.8))
  minutes=m+(wins+losses)*87+(group>0)*72+rng.normal(0,24,N)
  values.append(goals+assists/10-minutes/100000)
 print('additional Messi group xG',round(adj+.37,2),dict(zip(players,(np.bincount(np.argmax(values,axis=0),minlength=len(players))/N).round(3))))
