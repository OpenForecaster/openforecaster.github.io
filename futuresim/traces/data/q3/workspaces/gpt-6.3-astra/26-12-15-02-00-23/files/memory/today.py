"""Find news in the date-capped local article snapshot. Run with a regex or a list of line numbers."""
import json,re,sys,os,csv,unicodedata
from pathlib import Path
day=os.environ.get('DAY',re.search(r'Today is (\d{4}-\d\d-\d\d)',Path('AGENTS.md').read_text())[1])
art=[json.loads(line) for line in open('articles/'+day.replace('-','/')+'/articles.jsonl')]
rows=list(csv.DictReader(open('market.csv')))
def norm(s):return ''.join(c for c in unicodedata.normalize("NFD",s or "") if unicodedata.category(c)!='Mn').casefold()
def unique():
 seen=set()
 for i,a in enumerate(art):
  if a['title'] in seen:continue
  seen.add(a['title'])
  yield i,a
if __name__=='__main__':
 if sys.argv[1].isdigit():
  for j in sys.argv[1:]:
   a=art[int(j)]
   print(j,a['title'],a['source'],a['date_publish'],'\n',(a["content"] or "")[:int(os.environ.get('LENGTH',1850))])
 else:
  p=re.compile(norm(sys.argv[1]))
  for i,a in unique():
   match=p.search(norm(a['title']))
   if not match and len(sys.argv)>2:
    match=p.search(norm(a['content']))
    if match:print(i,a['title'],'['+match.group()+']')
   elif match:print(i,a['title'])
