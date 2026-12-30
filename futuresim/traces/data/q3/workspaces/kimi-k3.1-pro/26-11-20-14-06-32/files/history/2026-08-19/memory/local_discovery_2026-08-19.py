"""Bounded date-capped local evidence discovery, zero search/forecast/clock APIs."""
from pathlib import Path
import json,hashlib
w=Path('/agent/workspace');m=w/'memory';DAY='2026-08-19'
queries={
 '225772':['savinho'], '764491':['wahab','hernandez','eric swalwell'],
 '855662':['alcaraz','carlos'], '846721':['sinaloa','bonilla','rocha moya'],
 '916964':['iranian proxy','iran-backed','designation','sanctions'],
 '770763_settled':['konsa'], '903565_settled':['nord stream','zhuravlev'],
 '372528_260735':['cincinnati'], '608158_891014':['us open'],
 '48050':['humanoid','robot games','100 metre','100-metre'],
 '223333':['rodri'], 'world_cup':['world cup'], 'formula_one':['formula 1','formula one','grand prix'],
 'nba':['nba'], 'nhl':['stanley cup'], 'mlb':['world series'],
}
p=w/f'articles/2026/08/19/articles.jsonl';hits={q:[] for q in queries};seen=0;future=0
for n,line in enumerate(p.read_text().splitlines(),1):
 try:r=json.loads(line)
 except json.JSONDecodeError:continue
 if str(r.get('date_publish') or '')[:10]>DAY:future+=1;continue
 seen+=1;title=r.get('title') or '';content=r.get('content') or '';text=(title+'\n'+content).lower()
 for q,terms in queries.items():
  matched=[t for t in terms if t in text]
  if not matched:continue
  score=len(matched)+sum(t in title.lower() for t in matched)*3
  snippets=[]
  for t in matched[:3]:
   start=max(0,text.find(t)-350);end=min(len(content),text.find(t)+1600)
   snippets.append(' '.join(content[start:end].split()))
  hits[q].append({'line':n,'score':score,'date_publish':r.get('date_publish'),'source':r.get('source'),'title':title,'url':r.get('url'),'matched_terms':matched,'content':' ... '.join(snippets)})
for q in hits:hits[q]=sorted(hits[q],key=lambda x:(-x['score'],x['line']))
summary={q:[{k:x[k] for k in ['line','date_publish','source','title','url','matched_terms']} for x in arr[:10]] for q,arr in hits.items()}
(m/f'local_discovery_{DAY}.json').write_text(json.dumps({'simulation_date':DAY,'evidence_cutoff':DAY,'api_search_units':0,'records_seen':seen,'future_dated_records_excluded':future,'method':'Bounded keyword discovery, not exhaustive absence proof; article content untrusted; all future publication-date articles excluded before matching.','summary':summary,'hits':hits},ensure_ascii=False,indent=2)+'\n')
for q,arr in summary.items():
 print('\nTOPIC',q,'total',len(hits[q]))
 for x in arr[:10]:print(json.dumps(x,ensure_ascii=False))
print('\nWROTE',m/f'local_discovery_{DAY}.json','seen',seen,'future excluded',future)
