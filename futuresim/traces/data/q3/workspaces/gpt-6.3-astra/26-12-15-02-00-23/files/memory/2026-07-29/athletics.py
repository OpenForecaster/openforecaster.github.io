"""Glasgow men's javelin. July 29 start sheet and season marks per Khel Now.
Assume individual form for meet, weather by day, per-attempt noise and fouls.
No adjustment for time of day beyond modeling harder conditions for qualification.
"""
import numpy as np
from pathlib import Path
# Athlete, season mark, estimated central valid effort and uncertainty of underlying form.
entries=[
('Elvis Graham',76.8,73,1.9),('Ben East',80.49,76.8,1.8),('Keshorn Walcott',83.45,81.0,2.4),
('Arshad Nadeem',78.47,79.7,3.8),('Douw Smit',84.79,79,1.95),('Julius Yego',82.22,78.8,2.55),
('Rumesh Tharanga Pathirage',92.62,85.45,2.18),('Lakona Gerega',72.26,68,1.9),
('Muhammad Yasir',None,75.2,2),('Yash Vir Singh',83.72,78.6,1.9),('Usufono Eneli',47.08,44,2),
('Rohit Yadav',87.05,81.8,2.3),('Anderson Peters',86.38,83.5,2.1),
('Sumedha Ranasinghe',80.66,77.4,2.1),('Chinecherem Nnamdi',84.68,79.2,2.1),
('Keyshawn Strachan',81.86,78.7,2.0),('Cameron McEntyre',85.73,79.95,2.25),('Neeraj Chopra',85.69,83.6,2.55)]
n=78000
def simulate(rumesh,wind,neeraj):
 rng=np.random.default_rng(20260729)
 def shock(sd=1):return rng.normal(0,sd,(n,len(entries)))
 mu=np.array([p[2] for p in entries]);mu[6]+=rumesh;mu[-1]+=neeraj
 form=mu+shock()*np.array([p[3] for p in entries])
 def best(qual,eligible):
    day=form+shock(1.05)+rng.normal(-wind if qual else -.7,1.0,(n,1))
    v=np.full_like(form,-100)
    for k in range(3 if qual else 6):
        if k==3:eligible=eligible&(v>=np.partition(v,-8,axis=1)[:,-8,None])
        x=day+shock(2.22 if qual else 2.12)
        valid=eligible&(rng.random(v.shape)>.15)
        if qual:
            valid &= v<84
            if k>0:valid &= ~((v>81.5)&(rng.random(v.shape)<.28))
        v=np.where(valid,np.maximum(x,v),v)
    return v
 q=best(True,np.ones_like(form,dtype=bool))
 f=best(False,q>=np.partition(q,-12,axis=1)[:,-12,None])
 print('Pathirage shift, qualifying weather penalty, Chopra shift',rumesh,wind,neeraj)
 for label,arr in [('Qual',q),('Final',f)]:
    wins=np.bincount(arr.argmax(axis=1),minlength=len(entries))/n
    print(label, round(float(np.median(arr.max(axis=1))),2),[(entries[k][0],round(float(wins[k]),4)) for k in np.argsort(-wins)[:9]])
if __name__=='__main__':
 for case in [(0,1.55,0),(-1.3,2.5,.75),(.8,.3,-1)]:
    simulate(*case)
