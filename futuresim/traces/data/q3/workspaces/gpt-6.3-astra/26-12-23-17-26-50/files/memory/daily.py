"""Audit the harness record and export forecasts. Uses IDs so reordering or resolution is safe."""
import argparse, csv, json, glob, re, sys, pathlib, os
from collections import Counter
from decimal import Decimal
from datetime import date
root=pathlib.Path('memory')
parser=argparse.ArgumentParser()
parser.add_argument("day",help="Forecasting date in YYYY-MM-DD format")
parser.add_argument("--export",action="store_true")
parser.add_argument("--agenda",type=int,default=0,help="Show active questions coming due within this number of days")
args=parser.parse_args()
day=date.fromisoformat(args.day)
market=list(csv.DictReader(open("market.csv")))
rows={x['qid']:x for x in market}
assert len(rows)==len(market)
active={k for k,x in rows.items() if x['is_resolved'].lower()=='false'}
latest={}
for path in sorted(pathlib.Path("predictions").glob("????-??-??.json")):
 if path.stem>args.day:continue
 for p in json.load(open(path)):
  latest[p['question_id']]=(p['outcomes'],path.stem)
def check(qid,d):
 assert 1<=len(d)<=5,(qid,d)
 assert len({k.casefold().strip() for k in d})==len(d)
 assert all(k.strip() and not re.fullmatch('unknown|other|n/a|tbd',k.strip(),re.I) for k in d)
 assert all(0<v<=1 for v in d.values()) and sum(Decimal(str(v)) for v in d.values())<=1, (qid,d)
 for name in d:
  if name=='None':assert '“None”' in rows[qid]['resolution_criteria'],qid
for q in active & latest.keys():check(q,latest[q][0])
print(f'{day}  Active {len(active)}  Covered {len(active & latest.keys())}  Uncovered {len(active-latest.keys())}')
if active-latest.keys():print('Missing',sorted(active-latest.keys()))
if args.agenda:
 for x in sorted(market,key=lambda x:x['resolution_date']):
  q=x['qid']
  if q not in active or (date.fromisoformat(x['resolution_date'])-day).days>args.agenda: continue
  odds,stamp=latest.get(q,({},''))
  label,prob=max(odds.items(),key=lambda t:t[1],default=('',0))
  print(f"{x['resolution_date']} {q:>6} {x['title']}  {label} {prob:.1%} ({stamp})")
if args.export:
 assert not active-latest.keys()
 out=root/f'forecasts_{day}.csv'
 with out.open("w",encoding='utf-8-sig',newline="") as f:
  writer=csv.writer(f)
  writer.writerow(['Question ID','Question','Listed resolution date','Forecast date']+[label+' '+str(j) for j in range(1,6) for label in ('Outcome','Probability')]+['Unassigned probability'])
  for x in market:
   q=x['qid']
   if q not in active:continue
   outcomes,stamp=latest[q]
   pairs=sorted(outcomes.items(),key=lambda p:-p[1])
   cells=[v for p in pairs for v in p]
   residual=Decimal('1')-sum(Decimal(str(a)) for a in outcomes.values())
   writer.writerow([q,x['title'],x['resolution_date'],stamp]+cells+['']*(10-len(cells))+[f'{residual:.3f}'])
 print('Wrote',out)
 with out.open(encoding='utf-8-sig') as f:
  data=list(csv.reader(f))[1:]
  assert len(data)==len(active)
  for line in data:
   assert len(line)==15
   assert {line[i]:float(line[i+1]) for i in range(4,14,2) if line[i]}==latest[line[0]][0]
   assert sum(Decimal(line[i]) for i in (5,7,9,11,13,14) if line[i])==1
 print('CSV round trip verified')
