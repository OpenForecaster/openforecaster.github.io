"""Subjective latitudes for the coast near Zhejiang and Fujian.
These are rough city bands and uncertainty assumptions for August 7, not a meteorological product.
Official provincial Cangnan to Xiangshan range higher weight, some southern and northern alternatives.
"""
from statistics import NormalDist
bounds=[24.6,26.35,27.15,28.27,29.16,30.58,31.9,37]
cities=['Fuzhou or farther south','Ningde','Wenzhou','Taizhou','Ningbo','Shanghai','Farther north']
members=[(.59,28.21,.75),(.28,27.28,.78),(.13,29.38,1.05)]
for spread in [.82,1.,1.22]:
 p=[sum(w*(NormalDist(m,sd*spread).cdf(y)-NormalDist(m,sd*spread).cdf(x))
        for w,m,sd in members) for x,y in zip(bounds,bounds[1:])]
 print('Latitude estimates',list(zip(cities,[round(x,3) for x in p])))
