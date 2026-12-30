import re, json, glob,sys
day=sys.argv[1]
seen=set()
tn=re.compile(r'(?:[Ss]ince (?:the |[0-9]+ )?(?:beginning of |onset of )?(?:th[e] )?(?:July|[Jj]une|monsoon)|death (?:toll|count)|fatalities|lives lost|deaths? (?:due|from|so far|caused|have been|recorded)|deaths? in (?:the |this |rain)|at least \d+ (?:dead|killed))',re.I)
for p in sorted(glob.glob('articles/2026/07/*/articles.jsonl')):
 if p.split('/')[3]>day[-2:]:continue
 for j,row in enumerate(open(p)):
  if not any(w in row.lower() for w in ['monsoon','landslide','flood','rain-related']):continue
  x=json.loads(row)
  if x['date_publish']>day or x['title'] in seen:continue
  raw=x['title']+'. '+(x['content'] or '')
  if not re.search(r'Gujarat|Surat|Assam|Himachal|Indian state|[nN]orth.*India|Uttarakhand|Maharashtra|Kerala|Karnataka|Uttar Pradesh|Bihar|Rajasthan|Madhya Pradesh|Nagaland|Mizoram|Andhra Pradesh|Mumbai',raw,re.I): continue
  seen.add(x['title'])
  s=[s for s in re.split(r'(?<=[.!?]) |\n',raw) if tn.search(s) and re.search(r'[0-9]|deaths|toll',s)]
  if s:print(p[17:19],j,x['title'][:37],(' '.join(s))[:375])
