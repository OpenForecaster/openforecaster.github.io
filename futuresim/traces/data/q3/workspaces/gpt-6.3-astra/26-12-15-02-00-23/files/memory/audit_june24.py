"""Reconcile June 24's accepted forecast ledgers and export a single review sheet."""
from pathlib import Path
import csv, json, statistics, math, collections, re
from decimal import Decimal
from itertools import chain
here=Path(__file__).parent
rows=list(csv.DictReader(open(here.parent/'market.csv')))
registry={x['qid']:x for x in rows if x['is_resolved']=='False'}
assert len(rows)==len(registry)==252
def strict_object(pairs):
    assert len(set(k for k,v in pairs))==len(pairs)
    return dict(pairs)
ledger={}
for name in 'july augfirst auglate sept'.split():
    f=here/(name+'.json')
    if not f.exists():
        print(f,'not available yet')
        continue
    batch=json.loads(f.read_text(),object_pairs_hook=strict_object,parse_float=Decimal)
    assert not set(batch)&set(ledger)
    print(name,len(batch))
    for k,outcomes in batch.items():
        assert k in registry and 1<=len(outcomes)<=5, (k,outcomes)
        assert all(v>0 and v<=1 for v in outcomes.values()), (k,outcomes)
        assert sum(outcomes.values())<=Decimal('1'), (k,outcomes,sum(outcomes.values()))
        assert all(x.strip() and x.casefold() not in ('unknown','tbd','other','n/a') for x in outcomes), (k,outcomes)
        if 'None' in outcomes:
            assert 'None' in registry[k]['resolution_criteria'],k
        ledger[k]=outcomes
missing=set(registry)-set(ledger)
print('Rows covered',len(ledger),'Outcomes',sum(map(len,ledger.values())),'Missing',sorted(missing))
if missing!={'126882'}:raise SystemExit(1)
print('Mean top probability',float(statistics.mean(max(a.values()) for a in ledger.values())))
print('Number with top probability >= 0.75',sum(max(a.values())>=Decimal('0.75') for a in ledger.values()))
print('Highest probability forecasts')
for q,d in sorted(ledger.items(),key=lambda x:-max(x[1].values()))[:15]:
    print(q,max(d,key=d.get),max(d.values()),registry[q]['title'])
folder=here/'2026-06-24'
folder.mkdir(exist_ok=True)
with (folder/'forecasts.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['Forecast date','Question ID','Question','Listed resolution date']+list(chain.from_iterable((f'Outcome {i}',f'Probability {i}') for i in range(1,6)))+['Unassigned probability'])
    for k,row in registry.items():
        if k not in ledger:continue
        d=ledger[k]
        entries=list(chain.from_iterable(sorted(d.items(),key=lambda x:-x[1])))
        writer.writerow(['2026-06-24',k,row['title'],row['resolution_date']]+entries+['']*(10-len(entries))+[1-sum(d.values())])
(folder/'forecasts.json').write_text(json.dumps([{'question_id':q,'outcomes':ledger[q]} for q in registry if q in ledger],default=float,ensure_ascii=False,indent=2)+'\n')
check=list(csv.DictReader((folder/'forecasts.csv').open(encoding='utf-8-sig')))
assert len(check)==len(ledger)
for row in check:
    assert {row[f'Outcome {i}']:Decimal(row[f'Probability {i}']) for i in range(1,6) if row[f'Outcome {i}']}==ledger[row['Question ID']]
