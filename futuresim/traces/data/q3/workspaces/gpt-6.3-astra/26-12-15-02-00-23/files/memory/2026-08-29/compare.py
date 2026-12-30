"""Look up earlier evidence for the Sept Iran GDP and Asian Games forecasts."""
import re, json, glob
terms=[r"(?:Iran.{1,22}econom|Iranian economy|Tehran|Iran.S oil|Iranian oil).{0,95}(?:shrank|contraction|GDP|shrink|barrels per day|mbpd|industry fell|percent smaller|constrict|bpd|recession|statistical cent|dropped.{0,30}percent|contracted|factory output|manufacturing output|industrial production)",r"(?:OPEC survey|Iran oil output|Iran.s crude output|Iranian oil production|Iran.s oil production|Iran.s oil output|GDP in Iran|Iran.s GDP|Iranian GDP|Iranian manufacturing|Statistical Cent.{1,2} of Iran)",r"Arshad Nadeem|Yuta Sakiyama|Genki Dean|Chao-Tsun Cheng|Rohit Yadav",r"Gabriel Jesus"]
seen=set()
for f in reversed(sorted(glob.glob('articles/2026/*/*/articles.jsonl'))):
 for j,l in enumerate(open(f)):
  m=l.lower()
  if not any(w in m for w in ['iran','tehran','rohit yadav','genki dean','nadeem','yuta sakiyama','chao-tsun cheng','gabriel jesus']):continue
  a=json.loads(l)
  if a['url'] in seen:continue
  seen.add(a['url'])
  t=(a['title'] or '')+' '+(a['content'] or '').replace('\n',' ')
  for i,s in enumerate(terms):
   if i==0 and not re.search('Iran|Tehran',t): continue
   h=re.search(s,t,re.I)
   if h:print(f[14:19],i,j, (a['title'] or '')[:52],t[max(0,h.start()-47):h.end()+162])
