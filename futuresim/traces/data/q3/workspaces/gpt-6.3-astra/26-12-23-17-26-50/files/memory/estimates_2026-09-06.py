"""Small scenario updates for September 6, using judgments about margins and form.
These inputs are assumptions for sensitivity analysis, not observed polling or xG.
"""
import numpy as np
from statistics import NormalDist
from math import exp,factorial
# Okinawa. Yomiuri has Koja ahead, Kyodo neck-and-neck. Simulate different
# translations of qualitative reports into implied final margin, allowing
# polling error shared across reports plus uncertainty about late turnout.
for lead in [2,4,6]:
 for err in [4.5,6.0]:
  mu=.405*lead+.405*.45-.19*.7
  print('Koja',lead,err,round(NormalDist(0,err).cdf(mu),3))
# Small changes to league forecasts given airport travel and level of performance.
# Retain previous draw calibration. Incremental difference only.
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for k,wgt,left,right,dx,dy in [
 ('Aston Villa vs Forest',[.435,.284,.281],1.44,1.10,-.04,.02),
 ('Man City at United',[.485,.251,.264],1.68,1.19,.065,.005),
 ('Miami vs Cruz Azul',[.538,.462],1.59,1.46,-.01,.04)]:
 for mult in [.5,1,1.5]:
  d=wd(left+mult*dx,right+mult*dy)-wd(left,right)
  if len(wgt)==2:d=np.array([d[0]+d[1]/2,d[2]+d[1]/2])
  print(k,mult,(d+wgt).round(3))
