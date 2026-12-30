"""Friday Monza practice. Racing Post quotes bet365 for *qualifying*.
Use soft pace projection with known penalty, race pace and pre-practice
prior. Allow much larger extrapolation for Monza than Baku and Madrid.
"""
import numpy as np
names=['Antonelli','Russell','Leclerc','Hamilton','Norris','Piastri','Verstappen','field']
def norm(x):return x/sum(x)
quali=norm(1/np.array([6.5,2.375,4,6,6.5,26,21,65]))
prior=np.array([.057,.251,.134,.135,.286,.052,.068,.017])
def race(rel):
    return norm(quali*np.array(rel))
scenarios=np.array([race(rel) for rel in [
    [.28,1.04,1.06,1.01,1.18,1.2,1.31,1.04],
    [.42,1.23,1.06,.99,1.,1.16,1.1,.94],
    [.59,1.45,.99,.97,.94,1.05,1.18,.92]]])
post=.81*(np.array([.26,.51,.23])@scenarios)+.19*prior
for label,x in [('qualifying',quali),('Monza',post)]:print(label,dict(zip(names,x.round(4))))
# use only the between-team information and temper it for non-comparable tracks.
def adjust(x,temper):
    ratios=np.array([1.51,1.51,1.265,1.265,.55,.55,.872,1.])
    return norm(np.array(x)*ratios**temper)
print('Baku',dict(zip(names,adjust([.2794,.0836,.1599,.1203,.1649,.065,.0975,.0295],.118).round(4))))
print('Madrid',dict(zip(names,adjust([.2589,.1534,.1165,.116,.1953,.0694,.0709,.0196],.116).round(4))))
