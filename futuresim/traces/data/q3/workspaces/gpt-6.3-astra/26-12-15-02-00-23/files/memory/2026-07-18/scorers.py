"""Golden Boot after England 6-4 France. Use estimated rates conditional on Argentina winning the final.
Tiebreak by official assists and then fewer minutes. Test the impact of credit for Barcola's goal.
"""
import numpy as np
rng=np.random.default_rng(718)
n=400000
won=rng.random(n)<.414
et=rng.random(n)<.267
early=rng.random(n)<.035
minutes=620+np.where(early,rng.integers(10,78,n),np.where(et,119,90))
for ma in (4,3):
 for mult in (.80,1.,1.25):
  # Spain have allowed only one goal. Assume full-duration scoring rate close to the odds.
  exposure=(minutes-620)/97.
  g=8+rng.poisson(mult*exposure*np.where(won,.80,.29)*.81*rng.gamma(18,1./18,n))
  a=4+rng.poisson(np.where(won,.39,.16)*exposure)
  og=5+rng.poisson(np.where(won,.24,.67)*.88*rng.gamma(18,1./18,n))
  oa=1+rng.poisson(.14,n)
  scores=np.array([np.full(n,10+ma/100-698/1e6),g+a/100-minutes/1e6,og+oa/100-630/1e6])
  win=np.bincount(np.argmax(scores,axis=0),minlength=3)/n
  print('Mbappe assists',ma,'Messi multiplier',mult,'P(1+)',round((g>8).mean(),4),'P(2+)',round((g>=10).mean(),4),'Mbappe, Messi, Oyarzabal',win.round(5))
