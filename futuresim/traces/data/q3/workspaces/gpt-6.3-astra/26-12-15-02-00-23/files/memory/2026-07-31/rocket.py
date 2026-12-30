"""Detroit. July 27 full book, then second-round top 20 on July 31.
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
result={'Cameron Young': 10, 'Patrick Cantlay': 10, 'Patrick Fishburn': 10, 'Matt Wallace': 9, 'Rickie Fowler': 9, 'Michael Brennan': 8, 'Michael Kim': 8, 'Peter Malnati': 8, 'Chris Kirk': 8, 'Xander Schauffele': 8, 'Davis Riley': 8, 'Ryan Gerard': 8, 'Doug Ghim': 8, 'Justin Lower': 7, 'Michael Thorbjornsen': 7, 'Jacob Bridgeman': 7, 'Luke Clanton': 7, 'Emiliano Grillo': 7, 'Keegan Bradley': 7, 'Stephan Jaeger': 7}
def run(mean,sd,formweight):
 rng=np.random.default_rng(731)
 skill=theta*(sd/2)
 expected=2*(mean+skill)
 known=np.asarray([name in result for name in names])
 wins=np.zeros(len(names))
 for k in range(18):
    r1var=rng.random((5500,len(names)))
    # sample conditional on 36-hole score not above the reported leaders
    first=np.round(expected+sd*np.sqrt(2)*ndtri(r1var*ndtr((6.5-expected)/(sd*np.sqrt(2)))))
    first[:,known]=[result[x] for x in names if x in result]
    # modest persistent effect from observed first two rounds
    remaining=expected+formweight*(first-expected)+rng.standard_normal(first.shape)*sd*np.sqrt(2)
    total=np.where(first<1.,-100.,first+remaining)
    wins+=np.bincount(total.argmax(axis=1),minlength=len(names))
 print(mean,sd,formweight,[(names[i],round(float(wins[i]/wins.sum()),4)) for i in np.argsort(-wins)[:11]])
for setting in [(1.15,2.7,.04),(.55,2.5,.07),(1.55,2.85,.02)]:
 run(*setting)
