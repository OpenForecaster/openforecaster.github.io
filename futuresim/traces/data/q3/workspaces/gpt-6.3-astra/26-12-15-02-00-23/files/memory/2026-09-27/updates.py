"""Forecast adjustments on September 27. The scenarios and likelihood
ratios are estimates. References and reasons in notes.md."""
from pathlib import Path
import math,numpy as np
def avg(x,w):
    return np.average(x,weights=w,axis=0)
def norm(x):
    return np.array(x)/sum(x)
# A1. Keep the Sep 25 starting assumptions incl the loss of Mbappe.
# Zidane says he'll rotate given travel and four games, but France has
# great depth. Van Bommel intends to keep the attack which may increase
# goals or leave space for France. Allow some benefit from fresh players.
b=Path('memory/2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
p=[]
for fr,be in [(2100,1926),(2120,1916),(2055,1931)]:
    for loss,boost in [(30,7),(53,18),(74,30)]:
        d=((fr-loss)-(be+boost)-57)*.00178
        a,b=1.32*math.exp(d),1.32*math.exp(-d)
        p.append(avg([soccer(a+df,b+db) for df,db in [(.048,.008),(-.029,.041),(-.081,.089)]],[.25,.515,.235]))
r=avg(p,np.outer([.49,.265,.245],[.27,.48,.25]).ravel())
print('France Belgium Draw',r.round(4),'Leader Belgium France',np.round([1-r[0],r[0]],4))
# State lawsuits. More weight on a possible claim concerning development
# safety in light of the firm's second training pause under safeguards
# language. An unrelated chatbot case or more general claim is possible.
# Florida was also in the 15-state letter. No official state filing found.
print('AL FL NY TX MA remainder',avg([[.711,.115,.04,.05,.009,.075],
       [.112,.604,.088,.033,.076,.087],
       [.197,.241,.15,.111,.084,.217]],[.646,.214,.14]).round(4))
# Another day past China's QF. No known result and the question is open.
# Partial update to reflect possible delay. SF and final weights held
# constant relative to one another.
prev=np.array([.929,.019,.018,.017,.016,.001])
p=avg([norm(prev*[1,1,1,r,1,1]) for r in [.031,.32,.88]],[.34,.40,.26])
print('Korea Uzb China win Thailand Japan DPRK',p.round(4))
