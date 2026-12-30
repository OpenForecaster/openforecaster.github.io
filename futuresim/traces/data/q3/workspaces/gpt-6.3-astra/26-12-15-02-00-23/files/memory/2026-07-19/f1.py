"""Re-estimate future race winners from rolling team strengths and driver shares.
All races through Spa are already partly in the previous forecast. Use a small effective weight to avoid counting them twice.
"""
import json
from pathlib import Path
import numpy as np
initial=json.loads(Path(__file__).with_name('f1_prior.json').read_text())
items=['Kimi Antonelli','George Russell','Charles Leclerc','Lewis Hamilton','Max Verstappen']
# Ten rounds through Spa include six Antonelli wins and two Russell wins, both Ferraris one apiece.
# Team-level forward estimates give Ferrari and Red Bull more credit for their latest race pace.
teams=np.array([.518,.274,.122,.086])
share=(5*.5+6)/(5+8)
print('Antonelli share if Mercedes wins, shrunk toward 50%',round(share,3))
for qid,track,scale,shift,local,weight in [
    ('594916','Hungary',[.93,1.08,1.01,1.22],.005,.055,.73),
    ('669987','Netherlands',[.96,.89,1.24,1.27],0,.015,.67),
    ('668636','Italy',[1.04,1.01,.92,.89],0,.055,.61),
    ('48458','Spain',[.985,1.0,1.01,1.12],-.01,.025,.59),
    ('447470','Azerbaijan',[.94,1.06,1.05,1.19],-.02,.091,.58)]:
    z=teams*scale
    mer,fer,rb,rest=z/z.sum()
    split=share+shift
    update=np.array([mer*split,mer*(1.-split),fer*(.50+local),fer*(.50-local),rb*.955])
    base=np.array([initial[qid][name] for name in items])
    estimate=(1-weight)*base+weight*update
    print(qid,track,dict(zip(items,estimate.round(3))), 'unallocated',round(1-estimate.sum(),3))
