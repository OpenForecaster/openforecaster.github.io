"""Glasgow men's javelin. July 30 finalists from July 29 start sheet and season marks per Khel Now.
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

# Only actual finalists are included. Qualifying results from Outlook India,
# Al Jazeera and Times of India. Athletic form is correlated across the two days.
idx=[6,12,4,1,17,16,3,15,11,9,2,14]
finalists=[entries[i] for i in idx]
obs=np.array([82.84,81.29,80.64,80.38,79.61,78.91,78.63,78.60,78.37,78.36,78.26,75.27])
# Approximate extra distance from taking the best of multiple attempts.
bonus=np.array([0,1.3,0,1.5,1.0,1.5,1.5,1.5,1.5,1.5,1.5,1.5])
n=95000
def simulate(penalty=3.9,noise=3.1,shift=0):
 rng=np.random.default_rng(20260730)
 mu=np.array([x[2] for x in finalists])
 mu[0]+=shift
 v=np.square([x[3] for x in finalists])
 # Normal update allowing for easy effort once qualification seemed likely.
 w=v/(v+noise**2)
 posterior=mu+w*(obs+penalty-bonus-mu)
 def shock():return rng.standard_normal((n,len(idx)))
 form=posterior+shock()*np.sqrt(v*(1-w)+1.2**2)
 best=np.full_like(form,-100)
 live=best<0
 for k in range(6):
    if k==3:live=best>=np.partition(best,-8,axis=1)[:,-8,None]
    mark=form+2.32*shock()
    best=np.where(live&(rng.random(form.shape)>.15),np.maximum(mark,best),best)
 wins=np.bincount(best.argmax(axis=1),minlength=len(idx))/n
 print('Qualification conditions penalty, noise, Pathirage shift',penalty,noise,shift)
 print([(finalists[k][0],round(float(wins[k]),4)) for k in np.argsort(-wins)[:9]])
for v in [(3.9,3.1,0),(4.9,2.4,-1.15),(3.1,3.8,.4)]:simulate(*v)
