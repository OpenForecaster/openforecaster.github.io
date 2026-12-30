#!/usr/bin/env python3
"""Audit market forecasts after each daily market.csv refresh (stdlib only)."""
import csv,json,datetime,pathlib,sys
root=pathlib.Path('/agent/workspace')
rows=list(csv.DictReader((root/'market.csv').open(encoding='utf-8')))
active=[r for r in rows if r['is_resolved'].lower()=='false']
missing=[r for r in active if not r['my_prediction']]
resolved=[r for r in rows if r['is_resolved'].lower()=='true']
print(f'TOTAL {len(rows)} | ACTIVE {len(active)} | ACTIVE WITH FORECAST {len(active)-len(missing)} | MISSING {len(missing)} | RESOLVED {len(resolved)}')
print('\nMISSING ACTIVE:')
for r in missing:print(r['qid'],r['resolution_date'],r['title'])
print('\nNEXT DEADLINES:')
for r in sorted(active,key=lambda x:x['resolution_date'])[:40]:
 print(r['qid'],r['resolution_date'],r['title'],'\n  ',r['my_prediction'])
print('\nRECENTLY RESOLVED:')
for r in sorted(resolved,key=lambda x:x['resolution_date'],reverse=True)[:50]:
 print(r['qid'],r['resolution_date'],'TRUTH=',r['ground_truth'],'PRED=',r['my_prediction'],'TITLE=',r['title'])
pred_dir=root/'predictions'
print('\nPREDICTION FILES:')
for f in sorted(pred_dir.glob('*.json')): print(f.name, f.stat().st_size)
# Parse all daily prediction files and flag invalid structures, sum, placeholders.
seen={}
for f in sorted(pred_dir.glob('*.json')):
 try:
  for entry in json.load(f.open()):
   q=entry.get('question_id'); out=entry.get('outcomes',{})
   assert q and isinstance(out,dict) and 0<len(out)<=5, (f,q,'count')
   assert all(isinstance(v,(int,float)) and 0<=v<=1 for v in out.values()),(f,q,'prob')
   assert sum(out.values())<=1.000001,(f,q,'sum')
   assert not any(str(k).strip().lower() in {'unknown','other','tbd','n/a','none',''} for k in out),(f,q,'placeholder')
   seen.setdefault(q,[]).append((f.name,out))
 except Exception as e:print('INVALID',f,e)
print('Questions ever seen in prediction files:',len(seen))
