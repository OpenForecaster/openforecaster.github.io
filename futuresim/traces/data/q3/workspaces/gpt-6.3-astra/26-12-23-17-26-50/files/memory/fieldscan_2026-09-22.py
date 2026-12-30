from pathlib import Path
import json,re
pat=re.compile(rb'(?i)wijayana|suthasini|fang wan.ling|kaeosingkhon|song.gum|mirabai chanu|ri song gum|wang junteng|yu zongda|dong zhihao|qin haiyang|shin ohashi|ng eain yow|eain yow ng|ashab irfan|ve[e]r chotrani|noor zaman|tsz kwan lau|satomi kaido|satomi watanabe|alex lau|ar[t]emis accords|naouar|henchiri|channoufi|boughdiri')
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
 d='2026-'+f.parts[2]+'-'+f.parts[3]
 if d>'2026-09-22':continue
 for i,l in enumerate(f.open('rb')):
  if not pat.search(l):continue
  r=json.loads(l)
  if (r['date_publish'] or d)>'2026-09-22':continue
  c=(r['title'] or '')+' '+(r['content'] or '')
  for m in re.finditer(pat.pattern.decode(),c):
   v=c[max(m.start()-70,0):m.end()+140].replace('\n',' ')
   if v[:120] in seen:continue
   print(d[5:],i,m.group(),v)
   seen.add(v[:120])
