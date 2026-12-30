"""222. August polls from sources_2026-08-28 entries 222 #1,2,3,5.
Vote shares plus subjective errors for poll bias and remaining shifts.
Column order is fixed. Other parties have low enough support to neglect.
"""
import numpy as np
rng=np.random.default_rng(20260828)
n=180000
names=['CDU','Die Linke','AfD','Grüne','SPD']
insa=np.array([20,19,17,16,15]) # Aug 7 to 13 n1000
forsa=np.array([18,22,18,16,12]) # Aug 4 to 18 n1535
civey=np.array([19,21,18,17,12]) # early August
# August polls partly reflect CDU rebound after switch from Wegner to Evers.
late=np.array([.68,-.22,.04,-.1,.20])
def forecast(w,e):
 mu=(.8-w)*forsa+w*insa+.2*civey+e*late
 support=mu+rng.standard_t(9,(n,5))*[2.12,2.14,1.98,2.03,2.15]
 opposition=rng.normal(size=(n,1))
 support+=opposition*[.55,-.62,.35,-.32,-.28]
 return np.bincount(support.argmax(axis=1),minlength=5)/n
vals=[forecast(w,e) for w in [.24,.35,.46] for e in [0,.9,1.8]]
for k in (0,4,8):print(k,vals[k].round(4))
print(names,np.mean(vals,axis=0).round(4))
