"""Use price-implied scoring rates for leg one and vary the assumed home advantage for the return leg.
Transfer Site Aug 15 prices include draw and over/under. Extra time played in Austria, no away goals.
"""
import numpy as np
from scipy.stats import skellam, poisson
from scipy.optimize import least_squares
price=1/np.array([1.65,3.75,4.50])
match=price/price.sum()
over=2/(1.80+2)
def objective(v):
    c,l=v
    return np.array([skellam.sf(0,c,l)-match[0], skellam.cdf(-1,c,l)-match[2],poisson.sf(2,c+l)-over])
c,l=least_squares(objective,[1.76,.97],bounds=(.05,4)).x
print('Market probabilities',match,'goals',c,l)
for edge in [.32,.45,.56,.67]:
    # The change of venue moves total goal differential by twice the single-leg home advantage.
    a,b=c-edge,l+edge
    et=skellam.sf(0,a/3,b/3)+.50*skellam.pmf(0,a/3,b/3)
    print('Edge',edge,'away win',skellam.sf(0,a,b),'qualify',skellam.sf(0,c+a,l+b)+et*skellam.pmf(0,c+a,l+b))
