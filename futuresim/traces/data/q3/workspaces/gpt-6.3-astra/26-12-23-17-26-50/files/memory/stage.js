async day=>{
const staging=await tools.exec_command({cmd:`python - <<'PY'
import csv,json,glob,ast
m=list(csv.DictReader(open('market.csv')))
a=list(csv.DictReader(open('memory/forecasts_2026-06-24.csv',encoding='utf-8-sig')))
cur={x['qid']:x for x in m}
h={}
for f in sorted(glob.glob('predictions/????-??-??.json')):
 if f[-15:-5]>='${day}':continue
 for p in json.load(open(f)):
  h[p['question_id']]=(p['outcomes'],f[-15:-5])
for x in m:
 if x['is_resolved']=='False' and x['qid'] in h:assert h[x['qid']]==(ast.literal_eval(x['my_prediction']),x['my_prediction_date']),x['qid']
print(json.dumps({i:x['Question ID'] for i,x in enumerate(a) if x['Question ID'] in cur and cur[x['Question ID']]['is_resolved']=='False' and cur[x['Question ID']]['title']==x['Question']}))
PY`});if(staging.exit_code) {text(staging);return}
let ids=JSON.parse(staging.output);let updates = Object.entries(load('u'+day.slice(-2))).map(([i,outcomes])=>({question_id:ids[i],outcomes}));if(updates.some(c=>!c.question_id))throw Error('Missing id');let r=await tools.exec_command({cmd:"cat > memory/updates_"+day+".json <<'ENDJSON'\n"+JSON.stringify(updates,null,1)+"\nENDJSON\npython memory/check_changes.py "+day});text(r)
}
