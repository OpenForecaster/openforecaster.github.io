"""Check proposed daily submissions against the active CSV, then match the harness if requested."""
import csv,json,sys,ast,decimal,re
day=sys.argv[1]
def safe(seq):
 d=dict(seq)
 assert len(seq)==len(d),'repeated outcome'
 return d
updates=json.load(open(f'memory/updates_{day}.json'),object_pairs_hook=safe)
active={r['qid']:r for r in csv.DictReader(open('market.csv')) if r['is_resolved']=='False'}
assert len({u['question_id'] for u in updates})==len(updates)
for u in updates:
 q,d=u['question_id'],u['outcomes']
 assert q in active
 row=active[q]
 old=ast.literal_eval(row['my_prediction'] or 'None') or {}
 assert d!=old and 0<len(d)<=5
 assert all(isinstance(k,str) and k.strip()==k and k and not re.fullmatch('unknown|tbd|n/a|other',k,re.I) for k in d)
 assert all(isinstance(v,(float,int)) and 0<v<=1 for v in d.values())
 assert sum(decimal.Decimal(str(v)) for v in d.values())<=1,q
 print(q,(max(old,key=old.get) if old else '-'),max(old.values(),default=0),'->',max(d,key=d.get),max(d.values()))
if '--record' in sys.argv:
 actual=json.load(open(f'predictions/{day}.json'))
 latest={u['question_id']:u['outcomes'] for u in actual}
 assert latest=={u['question_id']:u['outcomes'] for u in updates}
 print('Verified',len(updates),'updates.')
