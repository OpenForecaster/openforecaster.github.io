"""Celtic at LASK after the 3-0 in Glasgow (article 283). Aggregate before extra time.
Prior first leg 1.76 vs 0.86. Reverse venue, vary tactical effect of visitors defending
the lead and hosts getting two efforts ruled out in first leg. Include penalties.
"""
from scipy.stats import skellam
def progress(a,b):
 et=skellam.sf(0,a/3,b/3)+.49*skellam.pmf(0,a/3,b/3)
 return skellam.sf(-3,a,b)+et*skellam.pmf(-3,a,b)
for a,b in [(1.33,1.29),(1.32,1.54),(1.21,1.67),(1.20,1.94),(1.55,1.95)]:
 print(a,b,progress(a,b))
