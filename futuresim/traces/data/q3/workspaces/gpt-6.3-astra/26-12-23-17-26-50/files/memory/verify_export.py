"""Cross-check every active export with the latest per-day records."""
from pathlib import Path
import csv,json,sys
d=sys.argv[1]
rows=list(csv.DictReader(open('/mnt/data/forecasts_'+d+'.csv',encoding='utf-8-sig')))
ids={r['qid'] for r in csv.DictReader(open('market.csv')) if r['is_resolved']=='False'}
assert len(rows)==len(ids) and set(r['Question ID'] for r in rows)==ids
priors={}
for f in sorted(Path('predictions').glob('????-??-??.json')):
 if f.stem>d:continue
 for u in json.load(open(f)):
  priors[u['question_id']]=(f.stem,u['outcomes'])
for r in rows:
 assert (r['Forecast date'],{r[f'Outcome {i}']:float(r[f'Probability {i}']) for i in range(1,6) if r[f'Outcome {i}']})==priors[r['Question ID']]
print(len(rows),'exported forecasts match latest records')
