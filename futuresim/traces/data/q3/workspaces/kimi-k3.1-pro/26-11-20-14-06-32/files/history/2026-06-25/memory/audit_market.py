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
  entries=json.load(f.open())
 except Exception as e:
  print('INVALID FILE',f,e)
  continue
 for entry in entries:
  q=str(entry.get('question_id','')); out=entry.get('outcomes',{})
  error=None
  if not q or not isinstance(out,dict) or not 0<len(out)<=5:
   error='invalid qid or outcome count'
  elif not all(isinstance(v,(int,float)) and 0<=v<=1 for v in out.values()):
   error='invalid probability'
  elif sum(out.values())>1.000001:
   error='probabilities sum above one'
  elif any(str(k).strip().lower() in {'unknown','other','tbd','n/a',''} for k in out):
   error='placeholder outcome'
  if error:
   print('INVALID RECORD',f,q,error)
   continue
  # Explicit no-event answers are legitimate only where the criteria allow them;
  # report for review without misclassifying them as a missing submission.
  if any(str(k).strip().lower() in {'none','no one'} for k in out):
   print('REVIEW NO-EVENT LABEL',f,q,out)
  seen.setdefault(q,[]).append((f.name,out))
print('Questions ever seen in prediction files:',len(seen))
