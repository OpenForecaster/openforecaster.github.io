"""Remove market margins then blend with pre-existing estimates.
All odds as reported in the August 18 snapshot, keys 6, 74, 101odds and 103odds.
For other circuits apply only part of the change in estimated relative strength.
"""
import numpy as np
def probs(odds):
    p=1/np.array(odds)
    return p/p.sum()
names=['Antonelli','Russell','Leclerc','Hamilton','Verstappen','Norris','Piastri','field']
odds=[[2.93,8.7,6.65,5.1,10.2,5.6,15],[3,8,6.5,5.5,9,4.5,13],[3,8,6.5,5,10,5,14]]
market=np.mean([probs(o)*.977 for o in odds],axis=0)
m=np.r_[market,.023]
p=np.array([.250,.138,.105,.106,.161,.137,.079,.024])
print('Dutch fair',dict(zip(names,m.round(4))))
for track,weight,prev in [('Dutch',.785,p),('Italian',.33,[.314,.186,.14,.124,.102,.069,.041,.023]),
 ('Spanish',.42,[.28,.163,.127,.127,.114,.103,.062,.024]),
 ('Azerbaijan',.28,[.268,.164,.156,.115,.120,.09,.056,.03])]:
    if track=='Dutch':post=weight*m+(1-weight)*p
    else:
        # Tilt but keep the July 26 circuit dependence. Home driver uplift removed at other tracks.
        adj=m/p
        adj[4]=.94
        post=np.array(prev)*adj**weight
        post/=post.sum()
    print(track,sorted(zip(names,post.round(3)),key=lambda x:-x[1])[:6])
# Indy race winner prices are only a rough guide to qualifying pace.
x=probs([2.4,4.2,8.5,9,13,13,16,16,17,19,21,31,31,51,51,51,61,61,81,101,101,151,151,151,501])
print('Indy race fair',x[:10].round(3))
def am(a):return 1+(a/100 if a>=0 else 100/abs(a))
for a,b in [(-400,315),(-400,300),(-115,-105),(-105,-120),(100,-120)]:print(a,b,probs([am(a),am(b)]).round(3))
