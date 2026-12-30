"""Publication-date-filtered local discovery on Aug20; zero external APIs."""
from pathlib import Path
import json
w=Path('/agent/workspace');m=w/'memory';DAY='2026-08-20'
queries={
 '248237':['baleba'], '767460':['marmoush'],
 '48050':['humanoid','robot games','world humanoid','100-metre','100 metre'],
 '72132':['nottingham forest','leeds united'], '97251':['hull city','manchester united'],
 '187330':['freedom 250','alex palou','kyle kirkwood'],
 '720892':['aipac','john deaton','mike collins'], '974146':['fabinho'],
 '22056':['warholm','dos santos','400m hurdles'], '222955':['bouaddi'],
 '260735_372528':['cincinnati'], '354508':['silesia','julien alfred','jefferson-wooden'],
 '669987':['dutch gp','dutch grand prix','zandvoort'], '388162':['allan elias'],
 '461239':['abraham lincoln','port call'], '623398':['hadjam'], '964047':['eurovision'],
 '53266':['pfa', 'players’ player', "players' player"], '277370':['celtic'],
 '772246_608158_891014':['djokovic','sabalenka','us open'],
 '874244':['witkoff','moscow'], '903529':['measles'], '588637':['nicolas jackson','nicolás jackson'],
 '834692':['xi jinping'], '450664':['emiliano martinez','emiliano martínez'],
 '876325':['enzo fernandez','enzo fernández'], '127253':['gabriel jesus'],
 'retrospective_225772':['savinho'], 'retrospective_764491':['wahab'],
 'retrospective_846721':['sinaloa','rocha moya','bonilla valverde'],
 'retrospective_855662':['alcaraz'], 'retrospective_916964':['hezbollah'],
}
p=w/f'articles/{DAY[:4]}/{DAY[5:7]}/{DAY[8:]}/articles.jsonl';hits={q:[] for q in queries};seen=future=0
for n,line in enumerate(p.read_text().splitlines(),1):
 try:r=json.loads(line)
 except json.JSONDecodeError:continue
 if str(r.get('date_publish') or '')[:10]>DAY:future+=1;continue
 seen+=1;title=r.get('title') or '';content=r.get('content') or '';text=(title+'\n'+content).lower()
 for q,terms in queries.items():
  matched=[t for t in terms if t in text]
  if not matched:continue
  score=len(matched)+3*sum(t in title.lower() for t in matched)
  snippets=[]
  for t in matched[:2]:
   k=text.find(t);pos=max(0,k-len(title)-1)
   snippets.append(' '.join(content[max(0,pos-200):pos+1900].split()))
  hits[q].append({'line':n,'score':score,'date_publish':r.get('date_publish'),'title':title,'source':r.get('source'),'url':r.get('url'),'matched_terms':matched,'excerpt':' ... '.join(snippets)})
for q in hits:hits[q]=sorted(hits[q],key=lambda x:(-x['score'],x['line']))
summary={q:[{k:r[k] for k in ['line','score','date_publish','title','source','matched_terms']} for r in arr[:8]] for q,arr in hits.items()}
out={'simulation_date':DAY,'evidence_cutoff':DAY,'api_search_units':0,'records_seen':seen,'future_dated_records_excluded':future,'method':'Bounded keyword local discovery after publication-date filtering. Not proof of nonexistence. Labels group related queries and are not assertions about questions or outcomes.','summary':summary,'hits':hits}
(m/f'local_discovery_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for q,arr in summary.items():
 print('\nTOPIC',q,'total',len(hits[q]))
 for r in arr:print(json.dumps(r,ensure_ascii=False))
print('\nWROTE',m/f'local_discovery_{DAY}.json','seen',seen,'future excluded',future)
