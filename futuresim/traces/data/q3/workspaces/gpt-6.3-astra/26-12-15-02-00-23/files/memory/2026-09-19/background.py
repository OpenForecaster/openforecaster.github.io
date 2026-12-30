"""Look through earlier English reports for indicators of Iran's quarterly
production by sector, and the backstory of the hunger strike in Tunisia."""
from pathlib import Path
import re,json
fast=re.compile(rb'Iran|Tehran|Tunis|Naouar|Henchiri|Channoufi|Boughdiri')
indicators=re.compile(r'industrial production|construction sector|real estate market|(?:output|production|steel|cement|capacity|manufacturing|factory output|oilfields?|freight|gas extraction|industry|GDP|shut.ins?).{0,55}(?:shr[ai]nk|f[ae]ll|slump|dropped|declin|declaring|declared|fell|(?:\d|per) ?cent|\d%|barrels (?:a|per) day|halved|stopp|contract|lower)|(?:contract|plunge|fall|dropped|declin|halt|slump|shr[ai]nk|halv|percent|\d%).{0,45}(?:industry|output|production|industries|steel|cement|operating capacity|extraction|gas fields?|construction|manufacturing)|Statistical Cent(?:er|re) of Iran',re.I)
ir=re.compile(r'\biran(?:ian[\'s]*)?\b|\btehran\b',re.I)
tn=re.compile(r'Naouar|Henchiri|Boughdiri|Channoufi|Wael Nawar|hunger strike.{0,60}flotilla|flotilla.{0,60}hunger strike',re.I)
seen=set()
with open('/tmp/f919-iran','w') as stream,open('/tmp/f919-tun','w') as tf:
 for fn in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
  day='-'.join(fn.parts[-4:-1])
  if not '2026-06-24'<=day<='2026-09-19':continue
  for i,line in enumerate(fn.open('rb')):
   if not fast.search(line):continue
   a=json.loads(line)
   t=a['title'] or ''
   if t in seen:continue
   seen.add(t)
   s=(t+'. '+(a['content'] or '')).replace('\n',' ')
   m=tn.search(s)
   if m:print(day[5:],i,t[:55],s[max(0,m.start()-80):m.end()+140],file=tf)
   if b'Iran' not in line or not (b'output' in line or b'steel' in line or b'production' in line or b'GDP' in line or b'industr' in line or b'construction' in line or b'manufactur' in line or b'cement' in line):continue
   for m in indicators.finditer(s):
    if ir.search(s[max(0,m.start()-170):m.end()+140]):
     print(day[5:],i,t[:55],s[max(0,m.start()-105):m.end()+110],file=stream)
