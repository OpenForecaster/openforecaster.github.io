"""222. Infratest Sep 2, taz on latest two polls (222 #1,2). Preserve
polling uncertainty. Modest range for turnout shifts after Saxony-Anhalt,
a different electorate. No assumption of identical polling miss.
"""
import numpy as np
rng=np.random.default_rng(20260907)
n=180000
names=['CDU','Die Linke','AfD','Grüne','SPD']
recent=np.array([21,19,18,18,11])
aug=np.array([.35,.45,.20])@np.array([[20,19,17,16,15],[18,22,18,16,12],[19,21,18,17,12]])
def forecast(w,e):
 mu=(1-w)*aug+w*recent+[.18,0,.14,0,.28]
 # Sensitivity to eastern German vote and counter-mobilisation
 mu+=e*np.array([-.43,.23,.49,.10,-.25])
 support=mu+rng.standard_t(9,(n,5))*[1.93,2.0,1.98,1.93,2.12]
 opposition=rng.normal(size=(n,1))
 support+=opposition*[.55,-.62,.35,-.32,-.28]
 return np.bincount(support.argmax(axis=1),minlength=5)/n
vals=[forecast(w,e) for w in [.49,.65,.81] for e in [-.5,.4,1.3]]
for k in (0,2,4,6,8):print(k,vals[k].round(4))
print(names,np.mean(vals,axis=0).round(4))
