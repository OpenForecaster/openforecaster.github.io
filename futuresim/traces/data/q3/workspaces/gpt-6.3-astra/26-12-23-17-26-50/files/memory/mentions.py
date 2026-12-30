"""Look up subject mentions in dated article files, up to and including the as-of date."""
import json,re,sys,glob,os
end,start,patterns = sys.argv[1:4]
p=re.compile(patterns,re.I)
for a in sorted(glob.glob('articles/*/*/*/articles.jsonl')):
 date='-'.join(a.split('/')[1:4])
 if date<start or date>end:continue
 for i,l in enumerate(open(a)):
  if not p.search(l):continue
  x=json.loads(l)
  if (x["date_publish"] or date)>end:continue
  b=re.sub(r'\s+',' ',x["title"]+' '+(x['content'] or ''))
  m=p.search(b)
  if not m:continue
  print(date[5:],i,x['date_publish'],x['source'],b[max(0,m.start()-68):m.end()+145])
