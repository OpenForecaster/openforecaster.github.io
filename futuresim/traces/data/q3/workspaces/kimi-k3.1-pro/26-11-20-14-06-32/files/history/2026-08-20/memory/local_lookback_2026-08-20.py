"""Look back over all available local articles, strict publication cutoff.
No network, forecast, clock or market modifications. Bounded, not absence proof.
"""
from pathlib import Path
import json,hashlib
w=Path('/agent/workspace');m=w/'memory';DAY='2026-08-20'
queries={
 '461239':lambda t:'abraham lincoln' in t,
 '874244':lambda t:('moscow' in t and any(x in t for x in ['witkoff','jared kushner','marco rubio','scott bessent','jd vance'])),
 '903529':lambda t:('measles' in t and any(x in t for x in ['death','died','dead','fatality','fatal'])),
 '964047':lambda t:('eurovision' in t and 'boycott' in t),
 'retrospective_846721':lambda t:any(x in t for x in ['rocha moya','bonilla valverde']),
 'retrospective_916964':lambda t:('hezbollah' in t and any(x in t for x in ['designation','designated','sanction'])),
 '120116':lambda t:any(x in t for x in ['king harald','harald v']),
}
hits={q:[] for q in queries};seen=0;future=0;files=[]
for p in sorted((w/'articles').glob('2026/*/*/articles.jsonl')):
 files.append(str(p.relative_to(w)))
 for n,line in enumerate(p.read_text().splitlines(),1):
  try:r=json.loads(line)
  except json.JSONDecodeError:continue
  pub=str(r.get('date_publish') or '')[:10]
  if pub>DAY:future+=1;continue
  seen+=1;text=((r.get('title') or '')+'\n'+(r.get('content') or '')).lower()
  for q,match in queries.items():
   if not match(text):continue
   if q=='874244' and not str(r.get('source') or '').endswith('cbsnews.com'):continue
   rec={'file':str(p.relative_to(w)),'line':n,'date_publish':r.get('date_publish'),'title':r.get('title'),'source':r.get('source'),'url':r.get('url'),'date_crawl':r.get('date')}
   textkey=((rec['title'] or '')+' '+(rec['url'] or '')).lower()
   if not any(x['title']==rec['title'] and x['url']==rec['url'] for x in hits[q]):hits[q].append(rec)
out={'simulation_date':DAY,'evidence_cutoff':DAY,'search_api_units':0,'records_seen':seen,'after_cutoff_records_excluded':future,'files':files,'method':'All available local article JSONL, publication-date filtered, targeted substring conditions; bounded and not proof of absence. Titles are unverified discovery only; parent must inspect full body.','hits':hits}
(m/f'local_lookback_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for q,arr in hits.items():
 print('\n',q,'unique',len(arr))
 for x in arr[:50]:print(json.dumps(x,ensure_ascii=False))
print('SEEN',seen,'future excluded',future,'files',len(files))
