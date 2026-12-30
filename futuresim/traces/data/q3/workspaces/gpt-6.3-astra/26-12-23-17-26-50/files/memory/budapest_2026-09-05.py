"""Brussels results via 191 #1, 192 #1,2,5 and Reuters 712,730,795.
197,192 assume 2 attempts for 8 then 1 for 6 and 1 for 4 as Aug 29 model.
Latest Pathirage series 80.42,79.73,89.04 shows cost of slow starts.
The final entry lists remain uncertain. Meeting-level and throw noise.
201 excludes Lyles and adds Charamba. Unknown individual health and entry
are modelled as probability of a competitive appearance and extra variability.
"""
import numpy as np
rng=np.random.default_rng(20260905)
n=130000
def throws(women,adjust):
 if women:
  names=['Yan','Kitaguchi','Vilagos','Tzengko','Ruiz','Borge','A','B']
  form=np.array([67.94+adjust,64.78,65.11,64.39,63.53,62.93,62.23,62.52])
  foul=np.array([.177,.144,.146,.175,.18,.18,.167,.167])
  sd=np.array([1.98,1.88,1.82,1.92,1.89,2.,2.,2.])
 else:
  names=['Pathirage','Weber','Peters','Walcott','Wegner','Nadeem','A','B']
  form=np.array([89.77+adjust,88.07,85.88,84.8,85.42,84.67,84.5,84.4])
  foul=np.array([.202,.171,.163,.208,.172,.204,.16,.16])
  sd=np.array([1.77,1.98,1.81,1.94,1.88,2.1,1.95,1.95])
 means=form-2.4+rng.normal(0,sd,(n,8))
 high=np.full((n,8),-1.)
 survive=np.ones((n,8),bool)
 slow=rng.random(n)<.152
 for rnd,keep in enumerate([8,8,6,4]):
  if keep<8:survive &= high>=np.partition(high,8-keep,axis=1)[:,[8-keep]]
  trial=means+rng.normal(0,2.08 if women else 2.21,(n,8))
  if not women and rnd<2:trial[:,0]-=slow*3.1
  high=np.where(survive & (rng.random((n,8))>=foul),np.maximum(high,trial),high)
 print(adjust,dict(zip(names,(np.bincount(high.argmax(1),minlength=8)/n).round(3))))
def sprint(ken):
 names=['Bednarek','Tebogo','Dambile','Reid','Charamba','Kaalund']
 means=np.array([ken,19.863,19.884,19.91,19.966,19.99]+[20.035]*6)
 sd=np.array([.126,.148,.113,.148,.119,.122]+[.137]*6)
 start=np.array([.969,.917,.953,.72,.74,.62]+[1.]*6)
 times=rng.normal(means,sd,(n,len(sd)))
 times[rng.random(times.shape)>start]=30
 p=np.bincount(times.argmin(1),minlength=len(sd))/n
 print('200m',ken,dict(zip(names,p.round(3))))
if __name__=='__main__':
 for women in (False,True):
  for adj in [-.8,0,.8]:throws(women,adj)
 for ken in (19.672,19.727,19.782):sprint(ken)
