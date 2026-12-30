"""September 27 sensitivity checks. Inputs are judgmental scenario estimates.
Article indices and reasons in 2026-09-27.md."""
from math import exp,factorial
from pathlib import Path
import numpy as np
def display(k,v): print(k,np.round(v,4))
# 245. The latest pause in training increases interest in court intervention.
# Consider a motion in a pre-existing US state case (only Florida known),
# an investigation becoming a suit, and an independent new filing.
conditional=np.array([
 [.965,.003,.003,.005,.004,.003,.017],
 [.193,.232,.185,.054,.084,.025,.227],
 [.117,.061,.041,.217,.108,.122,.234]])
for weights in [(.33,.44,.23),(.46,.31,.23),(.59,.22,.19)]:
 display('FL AL IA CA TX NY remaining',np.array(weights)@conditional)
# 247. Prior already accounts for Mbappe missing. Test the impact of
# midfield, defense and attack changes, offset by fresh legs.
prior=Path(__file__).with_name('estimates_2026-09-25.py').read_text()
exec(prior[prior.index('def group('):prior.index('res=[group(')])
pg=[]
for f,b in [(0,0),(-.055,.028),(-.12,.071)]:
 res=[group(fr+f,be+b) for fr,be in [(1.41,1.35),(1.59,1.225),(1.78,1.132)]]
 pg.append(np.average(res,weights=[.23,.56,.21],axis=0))
display('France Belgium Draw',pg)
avg=np.average(pg,weights=[.23,.55,.22],axis=0)
display('France Belgium Draw weighted',avg);display('Belgium leads',1-avg[0])
# 248. Alonso still wants to race but has an option outside F1 and Baku
# was another double retirement. Contract confirmations at Cadillac and
# Red Bull further narrow the options. A team apparently still waiting for
# Alonso is less likely to announce a replacement in two days than a renewal.
pm=[]
for stay,likelihood in [(.49,1.68),(.63,2.50),(.75,3.8)]:
 pm.append(stay*likelihood/(stay*likelihood+1-stay))
display('Alonso given near-term announcement',pm)
p=np.average(pm,weights=[.22,.55,.23])
display('Alonso Ocon Tsunoda Crawford Lawson remaining',np.r_[p,(1-p)*np.array([.53,.215,.084,.061,.11])])
