from pathlib import Path
import json,re
targets=[b'nadeem',b'yashvir singh',b'puripol',b'boonson',b'xie zhen',b'tada shuhei',b'nishioka',b'pu yo',b'puyo puyo',b'kurihara',b'dong zhihao',b'wang junteng',b'qin haiyang',b'ohashi',b'koichi fukasawa',b'campo grande',b'ganbold',b'on strol',b'ocon ',b'lance stroll',b'fernando alonso']
rx=re.compile('(?i)'+ '|'.join(w.decode() for w in targets))
keep=re.compile(r'(?i)athlet|javelin|sprint|swim|breaststroke|stroll|alonso|aston martin|puyo|japan.{0,30}100m|formula one|bakan|puzzle|[78]\d\.\d{2} *m|throw|esports')
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
 d='2026-'+f.parts[2]+'-'+f.parts[3]
 if d>'2026-09-23':continue
 for i,l in enumerate(f.open('rb')):
  low=l.lower()
  if not any(w in low for w in targets):continue
  r=json.loads(l)
  if (r['date_publish'] or d)>'2026-09-23':continue
  c=(r['title'] or '')+' '+(r['content'] or '')
  if not keep.search(c):continue
  for m in rx.finditer(c):
   v=c[max(m.start()-75,0):m.end()+155].replace('\n',' ')
   if v[:120] in seen:continue
   print(d[5:],i,m.group(),v)
   seen.add(v[:120])
