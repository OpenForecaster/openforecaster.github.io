"""Field update as of September 7 from entry lists 191 #1,3,4.
Subjective strength estimates. Keep prior 2+1+1 throws and early cut model.
Simulate two 200m heats followed by final. Allow a small chance injuries
or withdrawals affect sprint performance. Vary race tactics in the 5000.
"""
import numpy as np
rng=np.random.default_rng(20260907)
n=130000
def throws(women,adjust):
 if women:
  names=['Yan','Kitaguchi','Vilagos','Little','Ruiz','Borge','Moorby','Sietina']
  form=np.array([67.94+adjust,64.83,65.1,62.95,64.56,63.52,61.17,61.80])
  foul=np.array([.177,.144,.146,.175,.18,.18,.167,.167])
  sd=np.array([1.98,1.88,1.82,1.92,1.89,2.,2.,2.])
 else:
  names=['Pathirage','Weber','Peters','Walcott','Wegner','Nadeem','Thompson','Yego']
  form=np.array([89.77+adjust,88.27,85.88,84.8,85.42,83.5,85.32,82.52])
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
 names=['Bednarek','Dambile','Figueroa','Tebogo','De Grasse','Charamba','Hssine','Hicklin','Levell','Ogando','Brown','Lindsey','Onwuzurike','Mumenthaler','Taylor','King']
 means=np.array([ken,19.877,19.986,19.856,19.958,19.967,20.051,20.07,19.991,20.048,20.128,20.097,20.101,20.18,20.15,20.20])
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
def distance():
 # Conditional chances by race type rather than treating times set in
 # paced Diamond League meetings as equivalent to championship form.
 names=['Ingebrigtsen','Hocker','Yihune','Wolfe','Fisher','Blanks','Ntakarutimana','Mehary','Kemboi','Young','Robinson','Krop']
 fast=np.array([14,8,15,7,9,10,11,8,7,6,3,2],dtype=float)
 kick=np.array([34,24,8,10,6,4,3,3,2,3,2,1],dtype=float)
 for p in [.38,.60,.78]:
  w=p*kick/kick.sum()+(1-p)*fast/fast.sum()
  print('5k',p,dict(zip(names,w.round(3))))
if __name__=='__main__':
 for women in (False,True):
  for adj in [-.8,0,.8]:throws(women,adj)
 for ken in (19.672,19.719,19.768):sprint(ken)
 distance()
