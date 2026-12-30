"""197 & 246. Judgemental javelin model. See August 28 #862, August 21 #1594,
August 17 #1163 and August 1 #1121. Most form information consists of meeting
bests. Approximate mean attempt by deducting about 2.4m from expected best.
In Budapest assume 2 attempts for 8, 1 for 6 and 1 for 4, best carries over.
Aug 29 #867,1120. Chopra withdrew for the season. Model an alternate in Budapest.
Indian PBs 87.68 for Rohit, 85.41 Yashvir. Other entrants uncertain. Individual throwing and meet effects are separate.
"""
import numpy as np
rng=np.random.default_rng(20260829)
def meet(budapest,adjustment,n=95000):
 if budapest:
  names=['Pathirage','Weber','alternate','Peters','Walcott','Nadeem','A','B']
  best=[89.65+adjustment,88.10,84.38,86.18,85.0,84.8,84.65,84.35]
  foul=[.208,.171,.143,.163,.208,.204,.16,.16]
  cuts=[8,8,6,4]
 else:
  names=['Pathirage','Rohit','Nadeem','replacement','A1','A','B','C']
  best=[89.65+adjustment,84.52,85.10,83.36,82.2,81.97,81.78,81.02]
  foul=[.208,.143,.204,.182,.177,.16,.16,.16]
  cuts=[8]*6
 # Broader performance uncertainty in late September and on Nadeem.
 volatility=np.array([1.73,1.87,1.83,1.81,1.98,2.1,1.95,1.95])
 if not budapest:volatility[:3]=[1.87,2.01,2.49]
 form=np.array(best)-2.4+rng.normal(0,volatility,(n,8))
 high=np.full((n,8),-1.)
 survive=np.ones((n,8),bool)
 for keep in cuts:
  if keep<8:
   threshold=np.partition(high,8-keep,axis=1)[:,8-keep]
   survive &= high>=threshold[:,None]
  trial=form+rng.normal(0,2.17,(n,8))
  high=np.where(survive & (rng.random((n,8))>=foul),np.maximum(high,trial),high)
 wins=np.bincount(high.argmax(1),minlength=8)/n
 return names,wins
if __name__=='__main__':
 for budapest in (True,False):
  print('Budapest' if budapest else 'Asian Games')
  for adj in (-.8,0,.8):
   names,win=meet(budapest,adj)
   print(adj,dict(zip(names,win.round(3))))
