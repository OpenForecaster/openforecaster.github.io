"""August 22. Known starting grid, low rain risk, sprint pace, grid dependence and
book odds. Scale inputs are scenarios, not measurements of race speeds.
"""
import numpy as np
rng=np.random.default_rng(20260822)
names=['Norris','Russell','Antonelli','Piastri','Hamilton','Leclerc','Verstappen','field']
raw=1/np.array([2.625,3.,3.4,26.,17.,21.,41.,75.])
book=raw/raw.sum()
print('Race odds, margin removed',dict(zip(names,book.round(4))))
# Norris rear tyre degradation vs Mercedes pace. Low chance of rain per Motorsport.
def main(grid_cost,wet,fade):
    n=160000
    pace=np.array([fade,.005,0,.07,.07,.044,.175,.42])
    if wet:pace[6]-=.10
    grid=np.arange(8)[None,:].repeat(n,axis=0)
    grid=grid+rng.normal(0,.68 if wet else .47,(n,8))
    # Increased weight on front row start with few natural passing spots.
    loss=pace+grid_cost*grid+rng.normal(0,.29 if wet else .186,(n,8))
    loss+=1.3*(rng.random(loss.shape)<(.154 if wet else .089))
    return np.bincount(loss.argmin(axis=1),minlength=8)/n
sim=np.mean([.83*main(c,False,d)+.17*main(.072,True,d) for c in [.114,.145,.176] for d in [.037,.10]],axis=0)
print('Scenario blend',dict(zip(names,sim.round(4))))
post=.65*book+.35*sim
print('Sunday',dict(zip(names,post.round(4))))
# Other circuits should reflect pace and recent form, not the Zandvoort starting grid.
pace=np.array([1.23,1.14,.981,1.074,.89,.965,.79,1.])
for label,w,p in [('Italian',.4,[.074,.176,.318,.038,.132,.148,.092,.022]),
                  ('Spanish',.55,[.114,.151,.284,.067,.136,.136,.092,.02]),
                  ('Azerbaijan',.39,[.091,.156,.271,.058,.121,.164,.111,.029])]:
    tilt=np.array(p)*pace**w
    print(label,dict(zip(names,(tilt/tilt.sum()).round(3))))
