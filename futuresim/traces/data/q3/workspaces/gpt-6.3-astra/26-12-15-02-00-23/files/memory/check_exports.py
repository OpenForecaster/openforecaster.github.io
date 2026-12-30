"""Cross-check the exported forecasts, revisions, and results against all dated receipts and the read-only market. Run after review_day.py --export and export_results.py."""
import csv,json,re
from pathlib import Path
from decimal import Decimal
def read(p):
    return json.loads(p.read_text(),parse_float=Decimal)
day=re.search(r'Today is (\d{4}-\d\d-\d\d)',Path('AGENTS.md').read_text())[1]
folder=Path(__file__).parent/day
logs=sorted(f for f in Path("predictions").glob('*.json') if f.stem<=day)
updates=read(folder/'changes.json')
receipts={r['question_id']:r['outcomes'] for r in read(logs[-1])} if logs[-1].stem==day else {}
assert updates==receipts
market=list(csv.DictReader(open('market.csv')))
active={r['qid'] for r in market if r['is_resolved']=='False'}
scores=read(folder/'scores.json')
assert set(updates)<=active
latest={r['question_id']:(t.stem,r['outcomes']) for t in logs for r in read(t)}
for name,ids in [('forecasts',active),('revisions',set(updates)),('resolutions',set(scores))]:
    path=Path('/mnt/data')/(name+'-'+day+'.csv')
    assert path.read_bytes()==(folder/(name+'.csv')).read_bytes()
    rows=list(csv.DictReader(path.open(encoding='utf-8-sig')))
    assert len(rows)==len(ids) and {r['Question ID'] for r in rows}==ids
    print(name,len(ids),'verified')
    if name=='revisions':
        for r in rows:
            assert json.loads(r['Current probabilities'],parse_float=Decimal)==updates[r['Question ID']]
            if r['Previous favorite']!=r['Current favorite']:
                print('lead changed',r['Question ID'],r['Previous favorite'],r['Current favorite'])
    if name=='forecasts':
        for r in rows:
            p={r[f'Outcome {i}']:Decimal(r[f'Probability {i}']) for i in range(1,6) if r[f'Outcome {i}']}
            assert (r['Forecast date'],p)==latest[r['Question ID']] and sum(p.values())+Decimal(r['Unassigned probability'])==1
        print('All probabilities and dates agree with latest receipts.')
print('logs',len(logs))
if (folder/'sources.json').exists():
    news=read(folder/'sources.json')
    print('queries',len(news),'hits',sum(len(v['hits']) for v in news.values()))
