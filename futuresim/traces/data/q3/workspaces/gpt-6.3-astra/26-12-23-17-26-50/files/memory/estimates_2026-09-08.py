"""Match probability sensitivity. Changes in scoring rates are judgments
informed by UEFA results and reports 446,515,519,702,776,814,1200.
Apply small Poisson increments to previous estimates and preserve league
and venue assumptions. Orders are left, draw, right.
"""
import numpy as np
from math import exp,factorial
def wd(a,b):
 def pmf(r):return np.array([exp(-r)*r**i/factorial(i) for i in range(19)])
 scores=np.outer(pmf(a),pmf(b))
 return np.array([np.tril(scores,-1).sum(),np.trace(scores),np.triu(scores,1).sum()])
for k,wgt,left,right,dx,dy in [
 ('Aston Villa vs Forest',[.420,.287,.293],1.40,1.12,-.054,.031),
 ('Man City at United',[.499,.246,.255],1.745,1.195,.078,.007),
 ('Real at Atletico',[.419,.273,.308],1.52,1.26,.028,-.025),
 ('Republic of Ireland vs Israel',[.382,.269,.349],1.34,1.27,.047,.005)]:
 for mult in [.5,1,1.5]:
  d=wd(left+mult*dx,right+mult*dy)-wd(left,right)
  print(k,mult,(d+wgt).round(3))
