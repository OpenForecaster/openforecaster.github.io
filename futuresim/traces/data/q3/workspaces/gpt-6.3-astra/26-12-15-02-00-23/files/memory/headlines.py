import re, json, glob, sys
pattern=re.compile(sys.argv[1],re.I)
for p in sorted(glob.glob('articles/*/*/*/articles.jsonl')):
 for i,s in enumerate(open(p)):
  a=json.loads(s)
  if pattern.search(a['title']):print(a['date'],i,a['title'])
