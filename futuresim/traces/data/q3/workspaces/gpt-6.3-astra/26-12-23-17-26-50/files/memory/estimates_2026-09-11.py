"""Sep 11. Javelin four-round format, 8/8/6/4 (192 #1-5).
Estimated marks, early trouble rates, variability are assumptions.
Quoted prices from 194p #1,3 and 195 #1,3. Weights below are judgments.
"""
import numpy as np
rng=np.random.default_rng(20260911)
n=180000
def throws(women,adjust):
 if women:
  names=['Yan','Kitaguchi','Vilagos','Little','Ruiz','Borge','Moorby','Sietina']
  # Five DL wins by an average of 4.82m. Only Ruiz has beaten Yan's
  # worst 2026 result. Kitaguchi now back to 65m. Still allow early exit.
  form=np.array([68.96+adjust,65.02,64.63,62.12,64.76,63.22,61.17,61.17])
  foul=np.array([.158,.144,.146,.175,.18,.18,.167,.167])
  sd=np.array([1.54,1.76,1.78,1.92,1.85,2.,2.,2.])
 else:
  names=['Pathirage','Weber','Peters','Walcott','Wegner','Nadeem','Thompson','Yego']
  # Pathirage over 88 in last five meets, Weber built late to 89.54
  # in Berlin. Brussels PB for Wegner. Thompson sub-75 twice.
  form=np.array([89.89+adjust,88.55,85.88,84.6,86.05,83.5,81.97,82.52])
  foul=np.array([.202,.171,.163,.208,.172,.204,.234,.16])
  sd=np.array([1.52,1.97,1.81,1.94,1.89,2.1,2.98,1.95])
 means=form-2.4+rng.normal(0,sd,(n,8))
 high=np.full((n,8),-1.)
 survive=np.ones((n,8),bool)
 slow=rng.random(n)<.152
 late=rng.random(n)<.34
 for rnd,keep in enumerate([8,8,6,4]):
  if keep<8:survive &= high>=np.partition(high,8-keep,axis=1)[:,[8-keep]]
  trial=means+rng.normal(0,2.02 if women else 2.21,(n,8))
  if not women:
   if rnd<2:trial[:,0]-=slow*3.1
   trial[:,1]-=late*(2.45 if rnd<2 else .81)
  high=np.where(survive & (rng.random((n,8))>=foul),np.maximum(high,trial),high)
 print(adjust,dict(zip(names,(np.bincount(high.argmax(1),minlength=8)/n).round(3))))
for w in (True,False):
 for adj in [-.75,0,.75]:throws(w,adj)
def prices(m):
 a=1/np.array(m)
 return (a/a.sum(axis=1,keepdims=True)).mean(axis=0)
for label,book,ind,w in [
 ('Villa/D/Forest',[[2.25,3.4,3.2],[2.16,3.4,3.20],[2.25,3.3,3.1],[2.2,3.4,3.25]],[.388,.301,.311],.75),
 ('United/D/City',[[3.25,3.8,2.1]],[.253,.239,.508],.7),
 ('Sabalenka/Rybakina',[[1+100/146,2.22],[1+100/145,2.19]],[.581,.419],.76)]:
 p=prices(book)
 print(label,'fair',p.round(4),'blend',(w*p+(1-w)*np.array(ind)).round(4))
# Madrid practice, damped relative likelihoods vs pre-Friday.
# Russell set pace in first session, Antonelli 2-1 in first and second,
# Ferrari 2-3 in FP2 and 3-4 in FP1, Norris gearbox, tyre wear uncertain.
prior=np.array([.289,.157,.111,.097,.204,.076,.066])
for scale in [.62,.86,1.14]:
 w=prior*np.array([1.53,1.68,1.68,1.57,.58,.86,.75])**scale
 print('ANT RUS LEC HAM NOR VER remaining',np.round(w/w.sum(),3))
