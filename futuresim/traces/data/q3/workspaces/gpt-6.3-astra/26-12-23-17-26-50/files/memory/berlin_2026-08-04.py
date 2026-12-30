"""Estimated vote share errors and uncertainty about late campaign shifts.
Q222, INSA 14–21 July and Infratest dimap 13–15 July. Percentages, holding
the share of unlisted parties implicit. Only rank matters."""
import numpy as np
rng=np.random.default_rng(20260804)
n=250000
names=['CDU','Die Linke','AfD','Grüne','SPD']
insa=np.array([18,18,19,16,13])
rbb=np.array([20,22,16,17,12])
# Some weight for a rebound after CDU replaced Wegner, and for strategic
# votes from the centre-left if a close race develops. Seven weeks left.
late=np.array([1.2,-.45,.05,-.1,.55])
def forecast(w,e):
 mu=(1-w)*rbb+w*insa+e*late
 support=mu+rng.standard_t(9,(n,5))*[2.26,2.24,2.1,2.15,2.32]
 opposition=rng.normal(size=(n,1))
 support+=opposition*[.6,-.65,.4,-.37,-.31]
 return np.bincount(support.argmax(axis=1),minlength=5)/n
vals=[forecast(w,e) for w in [.32,.5,.68] for e in [0,.75,1.5]]
for k in (0,4,8):print(k,vals[k].round(4))
print(names,np.mean(vals,axis=0).round(4))
