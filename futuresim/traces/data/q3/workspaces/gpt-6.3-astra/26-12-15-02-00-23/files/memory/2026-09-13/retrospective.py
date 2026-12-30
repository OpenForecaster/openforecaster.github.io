"""Look for updates on longer-running questions in past snapshots, including
economic data reported after the quarter. Restrict results to the simulation date."""
from pathlib import Path
import re, json
from itertools import chain
stop='2026-09-13'
patts={
 'iran':r"iran.{0,30}(?:gdp|oil (?:production|output)|crude (?:production|output)|industrial (?:production|output)|factory output|steel (?:production|output)|cement production|manufacturing|economy (?:contract|shrank|shrunk))|(?:gdp|industrial production|oil (?:production|output)|crude (?:production|output)).{0,35}iran",
 'games':r'puripol|shuhei tada|nishioka.{0,23}100|ng eain yow|noor zaman|veer chotrani|sivasangari|eain yow|yuki kurihara|shin ohashi|yu yiting|Kang Dong-shin|Sindhu.{1,55}(?:Asiad|Asian Games)',
 'nasa':r'artemis accords',
 'law':r'kalshi.{0,39}(?:appeals|sixth|fourth|fourth circuit|sixth circuit)|(?:court of appeals|fourth circuit|sixth circuit).{0,35}kalshi|NSCDC|aniviye|niger state.{1,34}(?:custody|mining|min[ei]r|detained)|(?:miners?|detainees).{0,45}Niger State|(?:Bajinya|Nteziryayo|Mutabaruka|Ugirashebuja|Munyaneza)|(?:rwanda|rwandan genocide).{0,30}(?:UK court|British|Met Police|charged by)',
 'germany':r'DOSB|(?:Olympic bid|bid for the Olympics|summer Olympics).{0,35}(?:Munich|Rhine-Ruhr)|(?:Munich|Rhine.Ruhr).{0,55}(?:Olympic bid|summer olympics)'}
files=sorted(Path('articles/2026').glob('??/??/articles.jsonl'))
for category,pattern in patts.items():
 p=re.compile(pattern,re.I)
 quick={'iran':b'iran','games':b'Asian Games|[Pp]uripol|[Ss]ivasangari|Tada|[Ss]indhu|[Yy]iting|Kurihara|Ohashi|[Ee]ain [Yy]ow|Zaman|Chotrani|Nishioka|Dong-shin','nasa':b'Artemis|artemis','law':b'Kalshi|NSCDC|Aniviye|Niger State|Bajinya|Nteziryayo|Mutabaruka|Ugirashebuja|Munyaneza|Rwanda','germany':b'DOSB|Munich|Rhine.Ruhr'}[category]
 q=re.compile(quick)
 seen=set()
 with open('/tmp/f913-'+category,'w') as stream:
  for f in files:
   dt='-'.join(f.parts[-4:-1])
   if not '2026-06-24'<dt<=stop:continue
   for i,line in enumerate(f.open('rb')):
    if category=='iran':
     if not (b'Iran' in line and (b'output' in line or b'production' in line or b'GDP' in line or b'manufacturing' in line or b'contracted' in line)):continue
    elif not q.search(line):continue
    v=json.loads(line)
    t=v.get('title') or ''
    if t in seen:continue
    b=t+'\n'+(v.get('content') or '')
    m=p.search(b)
    if m:
     seen.add(t)
     print(dt[5:],i,t[:85],b[max(m.start()-68,0):m.end()+138].replace('\n',' '),file=stream)
