"""Find archived articles containing exact names or phrases since the last forecast.
Run python memory/mentions.py [2026-07-12] for a shorter scan. Results show today's row index, date, archive line and headline.
"""
import csv, json, re, glob, sys, unicodedata
from collections import defaultdict, Counter
from pathlib import Path
day=re.search(r'Today is (\d{4}-\d\d-\d\d)',Path('AGENTS.md').read_text())[1]
start=sys.argv[1] if len(sys.argv)>1 else '2026-06-24'
m=list(csv.DictReader(open('market.csv')))
def norm(s):return ' '.join(re.findall('[a-z0-9]+',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()))
ignore={'new york','new jersey','united states','hong kong','saudi arabia','united arab emirates','south africa','south korea','north korea','new zealand','united kingdom','north carolina','supreme court','red sea','sri lanka','sri lankan','prime minister','federal reserve','european union','us open','quarter finals','asian games','commonwealth games','real madrid','chief justice','san francisco','new york city','west bank','west indies','secretary general','los angeles','high court','white house','nations league','round of 16','round of 32','round of 64','round of 128','middle east','prime minister','september 2026','2026 27','2026 27 season','world cup','united nations','iranian government','eastern conference','southeast asia','european country','jammu and kashmir','angola','democratic republic','sudan','world health organization','davis cup','league phase','secretary of state','southern california'}
rare=defaultdict(set)
for i,r in enumerate(m):
 if r['is_resolved']!='False' or not r['my_prediction']: continue
 terms=list(json.loads(r['my_prediction']))+re.findall(r"[A-ZÀ-Þ][\wÀ-ž'-]+(?:[ ]+[A-ZÀ-Þ][\wÀ-ž'-]+){1,4}",r['title'])
 for t in terms:
  s=norm(t)
  if len(s)<6 or s in ignore or len(s.split())<2:continue
  rare[s].add(i)
idx=defaultdict(list)
for name in rare:idx[name.split()[0]].append(name)
hits=defaultdict(dict)
seen=set()
ascii_fold=str.maketrans({'’':"'",'–':'-', '‘':"'"})
for f in reversed(sorted(glob.glob('articles/*/*/*/articles.jsonl'))):
 when='-'.join(f.split('/')[1:4])
 if when>day or when<start:continue
 for j,line in enumerate(open(f)):
  a=json.loads(line)
  title=(a['title'] or '').strip()
  if not title or title in seen:continue
  seen.add(title)
  line=' '+norm((title+' '+(a['content'] or '')[:7200]).translate(ascii_fold))+' '
  z=set(line.split()).intersection(idx)
  for w in z:
   for s in idx[w]:
    if ' '+s+' ' in line:
     for i in rare[s]:
      if when>m[i]['my_prediction_date'] or when==day:
       hits[i].setdefault((when,j,title),set()).add(s)
for i,d in sorted(hits.items()):
 for (when,j,title),terms in list(d.items())[:4]:
  print(f"{i:3} {when[5:]} {j:4} {','.join(sorted(terms))[:45]} | {title[:90]}")
