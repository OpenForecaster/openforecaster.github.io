"""Detroit. July 27 full book, then third-round top 10 on August 1.
Use under par as positive. Blank scores are integrated over an approximate conditional distribution.
"""
from pathlib import Path
import numpy as np,json
from scipy.special import ndtri,ndtr
board=json.loads((Path(__file__).parent.parent/'2026-07-27/rocket.json').read_text())
# Lower missing from the July 27 odds list. Assign a long-shot prior.
board.append(['Justin Lower',65000])
names,odds=zip(*board)
p=(100/(np.array(odds)+100))**1.089595
p/=p.sum()
# Recover round ability from approximate inversion of 72-hole win probabilities.
# Integrate the independent normal distributions of the rest of the field.
grid=np.arange(-6.,9.,.025)
theta=ndtri(p);theta-=np.mean(theta)
for _ in range(10):
 x=grid[:,None]-theta
 Fx=np.clip(ndtr(x),1e-30,1)
 phi=np.exp(-x*x/2)/np.sqrt(2*np.pi)
 win=(phi*np.prod(Fx,axis=1)[:,None]/Fx).sum(axis=0)*.025
 theta+=.74*(ndtri(p)-ndtri(win))
 theta-=theta.mean()
half={'Cameron Young': 10, 'Patrick Cantlay': 10, 'Patrick Fishburn': 10, 'Matt Wallace': 9, 'Rickie Fowler': 9, 'Michael Brennan': 8, 'Michael Kim': 8, 'Peter Malnati': 8, 'Chris Kirk': 8, 'Xander Schauffele': 8, 'Davis Riley': 8, 'Ryan Gerard': 8, 'Doug Ghim': 8, 'Justin Lower': 7, 'Michael Thorbjornsen': 7, 'Jacob Bridgeman': 7, 'Luke Clanton': 7, 'Emiliano Grillo': 7, 'Keegan Bradley': 7, 'Stephan Jaeger': 7}

result={'Davis Riley':15,'Michael Brennan':14,'Cameron Young':12,'Rickie Fowler':12,'Chris Kirk':12,'Rasmus Højgaard':12,
 'Xander Schauffele':11,'Michael Thorbjornsen':11,'Kristoffer Ventura':11,'Michael Kim':11,'Peter Malnati':4}
assert all(x in names for x in result)
def run(mean,sd,formweight,shrink):
 rng=np.random.default_rng(801)
 skill=theta*(sd/2)*shrink
 expected=mean+skill
 known=np.asarray([name in result for name in names])
 halfway=np.asarray([name in half for name in names])
 wins=np.zeros(len(names))
 for k in range(22):
    u=rng.random((4750,len(names)))
    # Condition on scores outside R2 top 20 then outside R3 top 10
    second=np.round(2*expected+sd*np.sqrt(2)*ndtri(u*ndtr((6.5-2*expected)/(sd*np.sqrt(2)))))
    second[:,halfway]=[half[x] for x in names if x in half]
    third=second+np.round(expected+sd*ndtri(rng.random(u.shape)*ndtr((10.5-second-expected)/sd)))
    third[:,known]=[result[x] for x in names if x in result]
    # Some persistence for current form. Random tiebreaker approximates playoffs.
    remaining=expected+formweight*(third-3*expected)/3+rng.standard_normal(u.shape)*sd
    total=np.where((second<1.)&(~known),-100.,third+np.round(remaining))
    total+=rng.random(u.shape)+.04*skill
    wins+=np.bincount(total.argmax(axis=1),minlength=len(names))
 print(mean,sd,formweight,shrink,[(names[i],round(float(wins[i]/wins.sum()),4)) for i in np.argsort(-wins)[:10]])
for setting in [(1.15,2.7,.1,.91),(.55,2.5,.15,.78),(1.55,2.9,.04,1.)]:
 run(*setting)
