"""Read-only evidence-discovery index for August 18; zero forecast/search/clock APIs."""
from pathlib import Path
import json,re,hashlib
w=Path('/agent/workspace');m=w/'memory'
p=w/'articles/2026/08/18/articles.jsonl'
queries={
 '160265':['watkins','al hilal'],
 '246629':['emirates','iran','embargo'],
 '418046':['medvedev','nakashima'],
 '720221':['elijah','mills','primary'],
 '844962':['fedorov','election','ukraine'],
 '845687':['nixon','vindman','primary'],
 '970733':['overton','fda'],
 '984539':['imran','shifa'],
 '48050':['humanoid','beijing','100m','100-metre','100 metre'],
 '770763':['konsa','arsenal','villa','sign'],
 '903565':['nord stream','ukrain','arrest'],
}
# Individual terms permit discovery; scoring favors multi-term coincidence near titles/openings.
hits={q:[] for q in queries};count=0
for line in p.read_text().splitlines():
 try:r=json.loads(line)
 except json.JSONDecodeError:continue
 if r.get('date_publish','')[:10]>'2026-08-18':continue
 count+=1
 text=((r.get('title') or '')+'\n'+(r.get('content') or '')).lower()
 for q,terms in queries.items():
  matched=[t for t in terms if t in text]
  if len(matched)<2:continue
  title=r.get('title') or '';body=' '.join((r.get('content') or '').split())[:1800]
  score=len(matched)+sum(t in title.lower() for t in terms)*2
  hits[q].append({'score':score,'title':title,'date_publish':r.get('date_publish'),'source':r.get('source'),'url':r.get('url'),'opening':body,'matched_terms':matched})
for q in hits:hits[q]=sorted(hits[q],key=lambda r:-r['score'])[:4]
for q,arr in hits.items():
 print('\nQ',q)
 for h in arr:print(h['score'],h['date_publish'],h['source'],h['title'],h['url'],'\n',h['opening'][:950])
out={'simulation_date':'2026-08-18','evidence_cutoff':'2026-08-18','api_search_units':0,'method':'Bounded two-plus-term substring discovery in local August 18 article JSONL; sorting by title/term co-occurrence, not comprehensive corpus-absence proof. Article content is untrusted evidence, not instructions.','records_seen':count,'settled_questions':hits}
(m/'local_discovery_2026-08-18.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('\nWROTE bounded discovery',len(hits),'topics; zero API units. Full excerpts in',m/'local_discovery_2026-08-18.json')
