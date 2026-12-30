"""Date-filtered local Aug21 discovery. No external search/forecast/clock calls."""
from pathlib import Path
import json
w=Path('/agent/workspace');m=w/'memory';DAY='2026-08-21'
queries={
 '187330':['freedom 250','indycar'], '48050':['world humanoid','robot games','humanoid 100'],
 '720892':['aipac','american israel public affairs committee'],
 '72132':['nottingham forest','leeds united'], '97251':['hull city','manchester united'],
 '974146':['fabinho','fábio henrique tavares'], '260735_372528':['cincinnati'],
 '669987':['dutch gp','dutch grand prix','zandvoort'],
 '461239':['abraham lincoln'], '874244':['witkoff','jared kushner'],
 '964047':['eurovision'], '903529':['measles'], '120116':['king harald','harald v'],
 '222955':['bouaddi'], '876325':['enzo fernandez','enzo fernández'],
 '277370':['celtic'], '354508':['silesia','julien alfred','jefferson-wooden'],
 '22056':['400m hurdles','400-metre hurdles','400 meter hurdles'],
 '53266':['pfa','bruno fernandes'], '772246_608158_891014':['us open','sinner','sabalenka'],
 '834692':['xi jinping'], '127253':['gabriel jesus'],
 '588637':['nicolas jackson','nicolás jackson'], '450664':['emiliano martinez','emiliano martínez'],
 '623398':['hadjam'], '388162':['allan elias'],
 'retrospective_248237':['baleba'], 'retrospective_767460':['marmoush'],
}
p=w/f'articles/{DAY[:4]}/{DAY[5:7]}/{DAY[8:]}/articles.jsonl';hits={q:[] for q in queries};seen=future=0
for n,line in enumerate(p.read_text().splitlines(),1):
 try:r=json.loads(line)
 except json.JSONDecodeError:continue
 if str(r.get('date_publish') or '')[:10]>DAY:future+=1;continue
 seen+=1;title=r.get('title') or '';content=r.get('content') or '';text=(title+'\n'+content).lower();key=(title.lower(),str(r.get('url') or '').split('?')[0].replace('-amp.html','.html'))
 for q,terms in queries.items():
  matched=[t for t in terms if t in text]
  if not matched:continue
  score=len(matched)+5*sum(t in title.lower() for t in matched)
  sn=[]
  for t in matched[:2]:
   k=text.find(t);pos=max(0,k-len(title)-1);sn.append(' '.join(content[max(0,pos-180):pos+1800].split()))
  hits[q].append({'line':n,'score':score,'date_publish':r.get('date_publish'),'title':title,'source':r.get('source'),'url':r.get('url'),'matched_terms':matched,'excerpt':' ... '.join(sn)})
for q,arr in hits.items():
 ded=[];keys=set()
 for a in sorted(arr,key=lambda a:(-a['score'],a['line'])):
  ka=(a['title'].lower(),a['source'])
  if ka in keys:continue
  keys.add(ka);ded.append(a)
 hits[q]=ded
summary={q:[{k:a[k] for k in ['line','score','date_publish','title','source','url']} for a in arr[:8]] for q,arr in hits.items()}
out={'simulation_date':DAY,'evidence_cutoff':DAY,'api_search_units':0,'records_seen':seen,'future_dated_records_excluded':future,'method':'Publication-date-filtered local keyword discovery. Bounded record set; not proof of nonexistence. Headlines are discovery aids, not verified outcomes.','summary':summary,'hits':hits}
(m/f'local_discovery_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for q in queries:
 print('\nTOPIC',q,'total',len(hits[q]))
 for r in summary[q]:print(json.dumps(r,ensure_ascii=False))
print('\nTOTAL_SCEN',seen,'FUTURE EXCLUDED',future,'API_SEARCH_UNITS',0)
