"""Reconcile today's market with the full submission history and the previous export."""
import csv,json,glob,ast,sys
from datetime import date,timedelta
day=sys.argv[1]
a=list(csv.DictReader(open('memory/forecasts_2026-06-24.csv',encoding='utf-8-sig')))
cur={x['qid']:x for x in csv.DictReader(open('market.csv'))}
h={}
files=[f for f in sorted(glob.glob('predictions/????-??-??.json')) if f[-15:-5]<day]
for f in files:
 for p in json.load(open(f)):
  h[p['question_id']]=(p['outcomes'],f[-15:-5])
for q,x in cur.items():
 if q in h:assert (ast.literal_eval(x['my_prediction']),x['my_prediction_date'])==h[q],q
print('New market IDs',set(cur)-{x["Question ID"] for x in a},'missing forecasts',set(cur)-set(h))
print('Titles changed',[x["Question ID"] for x in a if cur.get(x["Question ID"],{}).get('title')!=x['Question']])
prior={r['Question ID'] for r in csv.DictReader(open('memory/forecasts_'+str(date.fromisoformat(day)-timedelta(days=1))+'.csv',encoding='utf-8-sig'))}
print(len(files),"files",len(cur),"questions",sum(x['is_resolved']=='True' for x in cur.values()),"resolved, new resolutions",[(q,cur[q]['ground_truth']) for q in prior if cur[q]['is_resolved']=='True'])
print("eligible articles",sum((json.loads(l)['date_publish']<=day) for l in open('articles/'+day.replace('-','/')+'/articles.jsonl')))
