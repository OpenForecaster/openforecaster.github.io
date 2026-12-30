import re,json
from pathlib import Path
terms={
 'swim':r"breaststroke|Cho Sung-jae|Jo Sung-jae|Choi Dong-yeol|Cho Seong-jae|Shin Ohashi|Yu Zidi|Yu Yiting|Ke Wenxi",
 'hang':r"Bal.zs Hank[oó]|Hank[oó] Bal.zs|National Cultural Fund|h.tlen kezel.s|former.{0,30}minister.{0,40}immunity|Szijj.rt.{1,60}(fraud|criminal|immunity|probe|investigation)",
 'yemen':r"Yemeni-led|Yemen-led|Yemeni owned|Sudanese-led|Sudan-led|Sudanese owned|Yemen INGO|NGO forum|UNGA.{0,50}(Yemen|Sudan)|(?:Yemen|Sudan).{0,55}UNGA",
 'hoops':r"Korean? (?:men.s )?basketball|Chinese Taipei.{0,60}Japan|China.{1,40}Bahrain.{1,30}games|basketball.{1,50}Nagoya",
 'games':r"Boonson|Nishioka.{1,31}sprint|Shuhei Tada|Qatar Classic|Eain Yow|Hammamy|Amina Orfi|Ng Ka Long|Ngetich|Loleo|Rengeruk|Fotyen Tesfay|Arshad Nadeem|Kang Dong-shin|Nations League.{1,45}England"}
ps={k:re.compile(v,re.I) for k,v in terms.items()}
out={k:open('/tmp/f915-'+k,'w') for k in terms}
fast=re.compile(rb'breaststroke|Sung-jae|Dong-yeol|[Ss]eong-jae|Ohashi|Yu Zidi|Yu Yiting|Ke Wenxi|Hank|Cultural Fund|immunity|Szijj|Yemen|Sudan|UNGA|NGO [Ff]orum|basketball|Chinese Taipei|Bahrain|Boonson|Nishioka|Tada|Qatar Classic|Eain Yow|Hammamy|Amina Orfi|Ngetich|Loleo|Rengeruk|Tesfay|Arshad Nadeem|Dong-shin|Nations League')
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
 d='-'.join(f.parts[-3:-1])
 if not '08-15'<=d<='09-15':continue
 for j,line in enumerate(f.open('rb')):
  if not fast.search(line):continue
  r=json.loads(line)
  t=r.get('title') or ''
  if t in seen:continue
  seen.add(t)
  b=(t+' '+(r.get('content') or '')).replace('\n',' ')
  for k,p in ps.items():
   m=p.search(b)
   if m:print(d,j,t[:61],b[max(m.start()-75,0):m.end()+111],file=out[k])
