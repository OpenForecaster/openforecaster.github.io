"""Find up to N recent archived articles per regex with context. Usage: day N regex ..."""
import sys,subprocess,re,json,glob,pathlib
day,cap,*terms=sys.argv[1:]
cap=int(cap)
f=sorted(x for x in glob.glob('articles/*/*/*/articles.jsonl') if '-'.join(x.split('/')[1:4])<=day)
rx=[re.compile(t,re.I) for t in terms]
hits=[[] for _ in terms]
out=subprocess.Popen(['rg','--no-heading','-i','-n','-H','-e','|'.join(f'(?:{t})' for t in terms),'--',*f],stdout=subprocess.PIPE,text=True)
for line in out.stdout:
 path,n,raw=line.split(':',2); a=json.loads(raw)
 if (a['date_publish'] or '9')>day:continue
 title=a['title'] or ''
 txt=a['content'] or ''
 for i,x in enumerate(rx):
  m=x.search(txt)
  if not m and not x.search(title):continue
  start=max(m.start()-52,0) if m else 0
  stop=(m.end() if m else 0)+96
  hits[i].append((a['date_publish'],'-'.join(path.split('/')[2:4]),int(n)-1,title[:56],txt[start:stop].replace('\n',' ')))
assert out.wait()<=1
for regex,source in zip(terms,hits):
 print(regex,len(source))
 for entry in sorted(source,reverse=True)[:cap]:print(*entry)
