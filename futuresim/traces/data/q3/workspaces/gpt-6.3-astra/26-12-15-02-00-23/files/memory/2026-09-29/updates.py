"""Small September 29 updates. The likelihood ratios are estimates."""
import numpy as np
from pathlib import Path
import json
latest={r['question_id']:r['outcomes'] for r in json.loads(Path('predictions/2026-09-28.json').read_text())}
def norm(x):return x/x.sum()
# Only one court reported still considering a stay with a day left.
# No positive evidence of a separate federal case or state reconsideration.
# Thin coverage, so keep substantial weight on a completely uninformative day.
c=latest['138739']
p=np.array([*c.values(),1-sum(c.values())])
adj=[norm(p*np.array(x)) for x in [[1,1,1,1,1,1],[1,.81,.88,.84,.83,1],[1,.57,.67,.67,.58,1]]]
q=np.average(adj,axis=0,weights=[.427,.427,.146])
print(list(c),q.round(5))
# Group reports still give Sep 30 despite storm and multiple disruptions.
# Keep the entire Sep 28 bracket and strength assumptions. Reduce only
# a small part of the uncertainty that the dates might be unreliable.
p=latest['889545']
k=p['South Korea']
new=np.average([k,k/(k+(1-k)*.9),k/(k+(1-k)*.80)],weights=[.424,.42,.156])
v=np.array([new]+[p[key]*(1-new)/(sum(p.values())-k) for key in list(p)[1:]])
print(list(p),v.round(5))
