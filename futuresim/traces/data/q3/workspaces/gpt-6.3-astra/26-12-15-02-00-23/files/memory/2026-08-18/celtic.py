"""Combine infobetting.it and rg.org Aug 17 and 18 moneylines and estimate both legs.
No away goals. Vary home advantage and allow for possible overestimation of Celtic strength.
"""
import numpy as np
from scipy.stats import skellam, poisson
from scipy.optimize import least_squares
price=1/np.array([[1.63,4,5.1],[1.65,3.75,4.50],[1.57,4.05,5.25],[1.57,3.75,5.25],
 [1.60,3.9,4.95],[1.53,4.10,5.8],[1.50,3.95,5.5],[1.621,4.285,5.69],[1.58,4.16,5.50],[1.63,4.1,5.4]])
match=(price/price.sum(axis=1,keepdims=True)).mean(axis=0)
print('avg market',match)
over=2/(1.80+2)
def objective(v):
    c,l=v
    return np.array([skellam.sf(0,c,l)-match[0],skellam.cdf(-1,c,l)-match[2],poisson.sf(2,c+l)-over])
c,l=least_squares(objective,[1.76,.97],bounds=(.05,4)).x
print('goals',c,l)
def qualify(edge,downgrade=0,diff=None):
    a,b=c-edge-downgrade,l+edge+downgrade
    et=skellam.sf(0,a/3,b/3)+.50*skellam.pmf(0,a/3,b/3)
    if diff is not None:return skellam.sf(-diff,a,b)+et*skellam.pmf(-diff,a,b)
    return skellam.sf(0,c-downgrade+a,l+downgrade+b)+et*skellam.pmf(0,c-downgrade+a,l+downgrade+b)
for dow in [0,.03,.075]:
    print('downgrade each rate',dow,[round(qualify(e,dow),3) for e in (.35,.45,.55,.65)])
print('first-leg goal margin -> estimates after match',[(k,round(qualify(.49,.03,k),3)) for k in range(-3,4)])
