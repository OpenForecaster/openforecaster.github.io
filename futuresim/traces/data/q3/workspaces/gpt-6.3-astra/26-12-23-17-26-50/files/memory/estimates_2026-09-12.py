"""September 12. Tennis and F1 prices are from sources_2026-09-12.json.
These are sensitivities using judgmental assumptions and same-day evidence.
"""
import numpy as np
from math import factorial
rng=np.random.default_rng(20260912)
n=180000
# Budapest. Sprint means are subjective, incorporating the 100m and 200m form.
# Dambile benefits from a day without a race. Vary Bednarek's recovery.
def sprint(ken):
 names=['Bednarek','Dambile','Figueroa','Tebogo','De Grasse','Charamba','Hssine','Hicklin','Levell','Ogando','Brown','Lindsey','Onwuzurike','Mumenthaler','Taylor','King']
 means=np.array([ken,19.845,19.986,19.872,19.958,19.967,20.051,20.07,19.991,20.048,20.128,20.097,20.101,20.18,20.15,20.20])
 sd=np.array([.126,.115,.126,.148,.136,.119,.113,.122,.14,.12,.12,.14,.14,.12,.115,.132])
 # Partially correlated rounds. Vary the fields of the heats.
 form=rng.normal(0,.66*sd,(n,16))
 semis=rng.normal(means,.85*sd,form.shape)+form
 semis[rng.random(form.shape)>.973]=30
 order=rng.permuted(np.broadcast_to(np.arange(16),form.shape), axis=1)
 ix=np.take_along_axis(semis,order,axis=1).reshape(n,2,8)
 threshold=np.partition(ix,3,axis=-1)[:,:,3:4]
 finalists=(ix<=threshold).reshape(n,16)
 final=rng.normal(means,.75*sd,form.shape)+form
 final=np.take_along_axis(final,order,axis=1)
 final[(~finalists)|(rng.random(final.shape)>.991)]=30
 p=np.bincount(order[np.arange(n),final.argmin(1)],minlength=16)/n
 print('200m',ken,dict(zip(names,p.round(3))))

for center in [19.65,19.69,19.73]:
 sprint(center)

def prices(m):
 a=1/np.array(m)
 return (a/a.sum(axis=1,keepdims=True)).mean(axis=0)
tennis=prices([[1+100/152,2.24],[1+100/146,2.22],[1+100/152,2.26]])
print('Zverev/Shelton',tennis, .75*tennis+.25*np.array([.612,.388]))
print('City/United/Draw',.62*np.array([.471,.282,.247])+.38*np.array([.442,.316,.242]))
# Madrid. Assume a combined .835 for the front 3. Odds aggregated on
# relative basis. Small adjustment for restricted passing and the start.
front=prices([[2.45,2.45,8],[2.5,2.25,7]])
for mass in [.80,.835,.86]:
 print('NOR ANT VER',mass,(mass*front+np.array([.016,-.016,0])).round(3))
# Real-Atletico. Calibrate prior home draw via low score adjustment.
def scores(r):
 return np.array([np.exp(-r)*r**i/factorial(i) for i in range(16)])
for r,a in [(1.55,1.275),(1.605,1.265)]:
 p=np.outer(scores(r),scores(a))
 raw=np.array([np.tril(p,-1).sum(),np.trace(p),np.triu(p,1).sum()])
 print('Real/Draw/Atletico',r,a,raw,raw+np.array([-.010,.020,-.010]))
