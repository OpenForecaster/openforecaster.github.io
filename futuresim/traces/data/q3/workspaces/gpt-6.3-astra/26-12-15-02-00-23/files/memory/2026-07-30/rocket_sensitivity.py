"""Detroit. July 27 full book, then first-round leaderboard through 6:11pm ET on July 30.
Use under par as positive. Blank scores are integrated over an approximate conditional distribution.
"""
from pathlib import Path
import numpy as np,json
from scipy.special import ndtri,ndtr
board=json.loads((Path(__file__).parent.parent/'2026-07-27/rocket.json').read_text())
names,odds=zip(*[(n, min(o,100000)) for n,o in board])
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
result={'Peter Malnati':9,'Ryan Gerard':7,'Rickie Fowler':7,'Patrick Cantlay':6,'Patrick Fishburn':6,
        'Michael Brennan':5,'Keegan Bradley':5,'Seamus Power':-3}
# Golfweek names just two golfers at -6 and has a group tied at -5.
def run(mean,sd,formweight):
 rng=np.random.default_rng(730)
 skill=theta*(sd/2)
 expected=mean+skill
 known=np.asarray([name in result for name in names])
 wins=np.zeros(len(names))
 for k in range(18):
    r1var=rng.random((5500,len(names)))
    # sample conditional on R1 not above the reported leaders
    first=np.round(expected+sd*ndtri(r1var*ndtr((5.5-expected)/sd)))
    first[:,known]=[result[x] for x in names if x in result]
    # modest persistent effect from observed first round
    remaining=3*(expected+formweight*(first-expected))+rng.standard_normal(first.shape)*sd*np.sqrt(3)
    total=first+remaining
    wins+=np.bincount(total.argmax(axis=1),minlength=len(names))
 print(mean,sd,formweight,[(names[i],round(float(wins[i]/wins.sum()),4)) for i in np.argsort(-wins)[:6]])
for setting in [(1.15,2.7,.04),(.55,2.5,.07),(1.55,2.85,.02)]:
 run(*setting)
