import re, json, glob, sys,datetime,os
seen=set()
for f in sorted(glob.glob('articles/*/*/*/articles.jsonl'),reverse=True):
 d='-'.join(f.split('/')[1:4])
 for i,l in enumerate(open(f)):
  a=json.loads(l)
  if (a['date_publish'] or d)>d or a['title'] in seen:continue
  if (sys.argv[1]=='all' and re.search(sys.argv[2],a['title']+' '+a['content'],re.I)) or (sys.argv[1]=='headline' and re.search(sys.argv[2],a['title'],re.I)):print(i,a['source'],a['title'])
  if sys.argv[1]=='show' and str(i) in sys.argv[2:]:print(a['title'],a['content'][:3000])
  seen.add(a['title'])
