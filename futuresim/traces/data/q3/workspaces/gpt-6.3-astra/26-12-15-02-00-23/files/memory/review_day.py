"""Reconcile the current market, the daily forecast receipts and probability constraints."""
from pathlib import Path
import csv,json,re,sys
from decimal import Decimal
from collections import Counter
from itertools import chain
date=re.search(r'Today is (\d{4}-\d\d-\d\d)',Path('AGENTS.md').read_text())[1]
here=Path(__file__).parent
records=list(csv.DictReader(open('market.csv')))
assert len(records)==len({r['qid'] for r in records})
market={r['qid']:r for r in records if r['is_resolved']=='False'}
before={}
today={}
for p in sorted(Path('predictions').glob('*.json')):
    if p.stem>date:continue
    for v in json.loads(p.read_text(),parse_float=Decimal):
        (today if p.stem==date else before)[v['question_id']]=v['outcomes']
snap={q:json.loads(r['my_prediction'],parse_float=Decimal) for q,r in market.items() if r['my_prediction']}
print(date,'market',len(records),'open',len(market),'closed',len(records)-len(market),'previous predictions',len(snap),'submitted today',len(today))
print('Same-day updates',sorted(today))
# Row positions may change after a resolution. Compare IDs to the prior day's saved status.
previous=sorted(f for f in here.glob('????-??-??/market_status.csv') if f.parent.name<date)
prev={}
if previous:
    with previous[-1].open(encoding='utf-8-sig') as h:
        prev={r['qid']:r for r in csv.DictReader(h)}
    print('New IDs', sorted(set(r['qid'] for r in records)-set(prev)))
    print('Changed titles or dates', [r['qid'] for r in records if r['qid'] in prev and any(prev[r['qid']][k]!=r[k] for k in ('title','resolution_date'))])
for r in records:
    q=r['qid']
    if r['is_resolved']=='True' and (q not in prev or prev[q]['is_resolved']=='False'):
        d=before.get(q,{})
        print('Resolved',q,r['ground_truth'],'previous favorite',max(d,key=d.get) if d else '')

diff=[q for q in market if before.get(q)!=snap.get(q)]
print('Prior receipts differing from snapshot',diff[:10])
for q in diff:
    if before.get(q)!=snap.get(q):print(q,before.get(q),snap.get(q))
latest={**before,**snap,**today}
for q in today:assert q in market,q
missing=[q for q in market if q not in latest]
print('Without forecast',missing)
for q in missing:
    print(q,market[q]['title'])
for q,d in latest.items():
    assert 1<=len(d)<=5 and min(d.values())>0 and sum(d.values())<=1,(q,d)
    assert all(x.strip() and x.casefold() not in ('unknown','tbd','other','n/a') for x in d),(q,d)
    if 'None' in d and q in market:assert 'None' in market[q]['resolution_criteria']
if '--export' in sys.argv:
    folder=here/date
    folder.mkdir(exist_ok=True)
    with (folder/'market_status.csv').open('w',encoding='utf-8-sig',newline='') as h:
        columns=['qid','title','resolution_date','is_resolved','ground_truth']
        writer=csv.DictWriter(h,fieldnames=columns,extrasaction='ignore')
        writer.writeheader()
        writer.writerows(records)
    chk=folder/'changes.json'
    if chk.exists():
        target=json.loads(chk.read_text(),parse_float=Decimal)
        assert target==today,('discrepancy with submission log',set(today)^set(target))
        print('Daily changes match the official predictions file')
    with (folder/'forecasts.csv').open('w',encoding='utf-8-sig',newline='') as f, (folder/'revisions.csv').open('w',encoding='utf-8-sig',newline='') as g:
        w=csv.writer(f)
        v=csv.writer(g)
        w.writerow(['Forecast date','Question ID','Question','Listed resolution date']+list(chain.from_iterable((f'Outcome {i}',f'Probability {i}') for i in range(1,6)))+['Unassigned probability'])
        v.writerow(['Question ID','Question','Previous favorite','Previous probability','Current favorite','Current probability','Current probabilities'])
        for q,row in market.items():
            if q not in latest:continue
            d=latest[q]
            entries=list(chain.from_iterable(sorted(d.items(),key=lambda x:-x[1])))
            w.writerow([date if q in today else row['my_prediction_date'],q,row['title'],row['resolution_date']]+entries+['']*(10-len(entries))+[1-sum(d.values())])
            if q in today:
                prev=before.get(q,{})
                v.writerow([q,row['title'],max(prev,key=prev.get) if prev else '',max(prev.values()) if prev else '',entries[0],entries[1],json.dumps(d,default=float,ensure_ascii=False)])
    for fn,n in [('forecasts',len(market)-len(missing)),('revisions',len(today))]:
        a=list(csv.DictReader((folder/(fn+'.csv')).open(encoding='utf-8-sig')))
        assert len(a)==len({row['Question ID'] for row in a})==n
        print(fn,n)
