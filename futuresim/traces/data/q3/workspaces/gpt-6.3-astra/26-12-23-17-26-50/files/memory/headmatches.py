"""List matched article titles once per day for a subset of June 24 question numbers."""
import re,sys,json
date,filename=sys.argv[1:3]
a=list(map(json.loads,open('articles/'+date.replace('-','/')+'/articles.jsonl')))
used=set()
for line in open(filename):
 if line.startswith('    '):continue
 i=int(line.split()[0])
 if not any((o.split('-')[0].isdigit() and int(o.split('-')[0])<=i<=int(o.split('-')[-1])) for o in sys.argv[3:]):continue
 for j in map(int,line.split()[-1].split(',')):
  if j in used or a[j]['date_publish']>date:continue
  print(f"{i:3} {j:4}",a[j]['title'][:99])
  used.add(j)
