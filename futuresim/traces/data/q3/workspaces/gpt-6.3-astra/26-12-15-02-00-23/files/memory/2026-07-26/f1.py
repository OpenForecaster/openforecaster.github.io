"""Re-estimate F1 strengths after Hungary. These are judgmental race priors.
The previous estimates already incorporate Saturday. Update based on the
size of the winning margin, the second McLaren's pace and driver form.
Preserve separate team prior for tracks less similar to Hungaroring.
"""
import numpy as np
from pathlib import Path
import csv,json
rows={r['qid']:r for r in csv.DictReader(open(Path(__file__).resolve().parents[2]/'market.csv'))}
names=['Kimi Antonelli','George Russell','Charles Leclerc','Lewis Hamilton','Max Verstappen','Lando Norris','Oscar Piastri','rest']
for qid,track,prior_norris,weight,team in [
 ('669987','Netherlands',.102,.69,[.353,.197,.183,.245,.022]),
 ('48458','Spain',.075,.54,[.407,.236,.127,.203,.027]),
 ('447470','Azerbaijan',.070,.48,[.395,.248,.135,.18,.042]),
 ('668636','Italy',.055,.43,[.463,.245,.116,.14,.036])]:
    old=json.loads(rows[qid]['my_prediction'])
    probs=list(old[x] for x in names[:5])+[prior_norris]
    piastri=(1-sum(probs))*.74
    prior=np.array(probs+[piastri,1-sum(probs)-piastri])
    ferrari_split=prior[2]/sum(prior[2:4])
    m,f,r,c,tail=team
    revised=np.array([.656*m,.344*m,f*ferrari_split,f*(1-ferrari_split),r*.975,c*.624,c*.376,tail+.025*r])
    assert abs(sum(revised)-1)<1.e-6
    new=(1-weight)*prior+weight*revised
    print(qid,track,dict(sorted(zip(names,new.round(3).tolist()),key=lambda z:-z[1])))
