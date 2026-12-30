"""Validate the forecasts keyed by the June 24 zero-based row indices."""
import csv, json, os, sys, re, decimal, collections, pathlib
from decimal import Decimal
root=pathlib.Path('memory')
day='2026-06-24'
m=list(csv.DictReader(open('market.csv')))
assert len(m)==252 and len({r['qid'] for r in m})==252
assert m[0]['qid']=='344207' and m[-1]['qid']=='889545'
files=(('july',0,69),('august',70,137),('late_august',138,197),('september',198,251))
def nodup(items):
 d=dict(items)
 if len(d)!=len(items):raise ValueError('duplicate key '+str(items))
 return d
def validate(i,odds):
 r=m[i]
 assert r['is_resolved']=='False'
 assert 0<len(odds)<=5,(i,odds)
 assert all(isinstance(k,str) and k.strip()==k and k and not re.fullmatch(r'other|unknown|tbd|n/a',k,re.I) for k in odds), (i,odds)
 assert all(isinstance(v,(float,int)) and 0<v<=1 for v in odds.values()),(i,odds)
 assert sum(Decimal(str(v)) for v in odds.values())<=1,(i,odds)
 return {'question_id':r['qid'],'outcomes':odds}
def gather():
 results={}
 for f,a,b in files:
  p=root/(f+'.json')
  if not p.exists():continue
  for k,o in json.load(open(p),object_pairs_hook=nodup).items():
   i=int(k)
   assert a<=i<=b,(i,f)
   results[i]=validate(i,o)
 if (root/'revisions.json').exists():
  for k,o in json.load(open(root/'revisions.json'),object_pairs_hook=nodup).items():
   i=int(k)
   results[i]=validate(i,o)
 return dict(sorted(results.items()))
def accepted():
 f=root/('accepted_'+day+'.jsonl')
 return {v['question_id']:v['outcomes'] for v in map(json.loads,f.open())} if f.exists() else {}
if __name__=='__main__':
 results=gather()
 already=accepted()
 pending={k:v for k,v in results.items() if already.get(v['question_id'])!=v['outcomes']}
 if 'pending' in sys.argv:
  print(json.dumps(pending,ensure_ascii=False))
 elif 'inspect' in sys.argv:
  for i,q in results.items():print(i, m[i]['title'][:45], '; '.join('%s %g'%(k,v) for k,v in q['outcomes'].items()))
 else:
  print('Valid',len(results),'accepted',len(already),'pending',len(pending),'missing indices',sorted(set(range(252))-results.keys()))
  if len(results)==252 and not pending:
   assert {r['qid'] for r in m}==set(already)
   with open(root/('forecasts_'+day+'.json'),'w') as f:json.dump(list(results.values()),f,indent=2,ensure_ascii=False)
   print('Mean top probability',sum(max(d.values()) for d in already.values())/252, 'sum expected daily scores',sum(v**2 for d in already.values() for v in d.values()))
