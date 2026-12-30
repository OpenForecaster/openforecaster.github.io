"""LASK are 17/20, draw 27/10, Celtic 5/2 at bet365 via Racing Post.
Solve for skellam rates from margin-adjusted prices and use the 3-0 aggregate cushion.
Run sensitivity at different expected goal totals. Include some chance of an outlier
due to tactical changes, variance of finishing rates or a red card.
"""
import numpy as np
from scipy.stats import skellam
from scipy.optimize import least_squares,brentq
book=1/np.array([1.85,3.7,3.5])
book/=book.sum()
def market(mu):
    h,a=mu
    return np.array([skellam.sf(0,h,a),skellam.pmf(0,h,a),skellam.cdf(-1,h,a)])
h,a=least_squares(lambda m:market(m)-book,[1.7,1.3]).x
def progress(h,a):
    et=skellam.sf(0,a/3,h/3)+.50*skellam.pmf(0,a/3,h/3)
    return skellam.sf(-3,a,h)+et*skellam.pmf(-3,a,h)
print('prices',book,'fitted xG',h,a,progress(h,a))
mix=0
for total,wt in [(h+a,.5),(2.77,.16),(3.36,.25),(4.13,.09)]:
    home=brentq(lambda x:skellam.sf(0,x,total-x)-book[0],.1,total-.1)
    away=total-home
    # Slightly heavier tails if LASK score early and take more risks.
    p=.74*progress(home,away)+.13*progress(home*1.35,away*.71)+.13*progress(home*.65,away*1.29)
    print(total,home,away,p)
    mix+=p*wt
print('Champions League',mix)
