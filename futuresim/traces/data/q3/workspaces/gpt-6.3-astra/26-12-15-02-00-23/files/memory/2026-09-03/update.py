"""Model sensitivity to today's reports on fixtures, the grid, new polling
and squad confirmation. Changes in match goal rates, campaign trend, 
engine effect and points of polling error are assumptions."""
import numpy as np
from statistics import NormalDist
from pathlib import Path
day=Path(__file__).parent
src=(day.parent/'2026-09-02'/'football.py').read_text()
exec(src[src.index('from math'):src.index('pts=')])
# Three Spanish publications forecast Cucho. English preview expects Parrott.
print('Betis match',dict(zip(labels,np.average([first(*row) for row in [
    (2.38,1.02,.504,.93),(2.16,1.14,.483,.832),(2.02,1.26,.45,.69)]],weights=[.24,.54,.22],axis=0).round(4))))
exec(src[src.index('def derby'):src.index("print('Madrid derby")])
# Expected negative impact of Rodon's absence for Wales. Draw vs match winner.
pb=derby(2.06,.688)
pc=derby(2.149,.681)
a=np.array([.19,.181,.119,.072,.058])
a[0]+=pc[2]-pb[2]
a[1:]*=pc[0]/pb[0]
print('Portugal before and after Welsh injury',pb,pc,a.round(4))
# Okinawa. JX internet poll called tied. Kadota corrected his internal poll
# numbers. Other reported LDP lead discounted, probably preliminary or a subset.
for swing in [-.55,.37,1.25]:
    pt=sum(w*NormalDist(0,sd).cdf(lead-swing) for w,lead,sd in [
        (.50,0.,4.6),(.37,1.6,4.9),(.055,-3.2,6.1),(.075,-.3,6.1)])
    print('Tamaki',swing,round(.997*pt,4))
# Ferrari upgrade and insider assessment of fifth or sixth for Antonelli.
# Keep pre-weekend prices dominant until qualifying or practice.
base=np.array([.29,.255,.122,.121,.073,.139])
def monza(m):
    adj=base*np.array(m)
    return adj/adj.sum()
print('Monza',np.average([base,monza([1.,1.,1.21,1.21,.6,1]),monza([1,1,1.40,1.40,.38,1.04])],weights=[.53,.34,.13],axis=0).round(4))
# Javelin. Re-run Aug 29 model with Singh confirmed and Sachin out.
s=(day.parent/'2026-08-29'/'throws.py').read_text()
exec(s.replace('alt=rng.random(n)<[.15,.25,.35][h]','alt=rng.random(n)<0.0'))
