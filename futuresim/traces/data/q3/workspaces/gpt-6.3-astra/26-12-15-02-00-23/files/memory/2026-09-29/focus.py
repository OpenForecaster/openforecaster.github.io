"""Scan the entire daily file including updated headlines, by topic."""
import sys
sys.path.insert(0,'memory')
from today import *
raw={
'pike':r'\bpike\b|christa|death row|execut(?:ion|e[sd]?) (?:of |a )?(?:woman|female)|lethal injection|stay (?:of |the )?execution|slemmer|tadaryl|stephen ferrell|bill lee\b|tn supreme court|tennessee.{0,80}(?:court|supreme|execution|death|capital punishment|clemency|repriv|repriev)|sixth circuit|6th circuit|(?:SCOTUS|supreme court|circuit court|appeals court).{0,80}(?:tennessee|death|reprieve|execut)|kelley? gleason|knoxville job corps',
'football':r'\bu[- ]?2[13]\b|lee min.?sung|(?:asian games|asiad).{0,80}(?:soccer|football)|(?:football|soccer).{0,100}(?:asian games|asiad)|(?:china|chinese|korea|uzbekistan|japan|thailand|dprk).{0,68}(?:football|soccer|osaka|quarter.?final|semi.?final)|(?:soccer|football|semi.?final|quarter.?final).{0,50}(?:china|south korea|japan|uzbekistan|thailand|north korea|dprk)|eom ji.?sung|nagai stadium|li hao\b|antonio puche|taegeuk warriors|kim myeong.?jun|lee young.?jun|(?:japan|north korea|dprk).{0,60}(?:uzbek|white wolves)|(?:uzbekistan|uzbeks).{0,60}(?:japan|north korea|dprk)|中国男足|亚运男足',
'resolved':r'lekjaa|lakjaa|el[- ]mansouri|fernando alonso|lance stroll|aston martin'
}
pat={k:re.compile(v) for k,v in raw.items()}
for i,a in enumerate(art):
 b=norm((a['title'] or '')+' '+(a['content'] or '').replace('\n',' '))
 for k,p in pat.items():
  m=p.search(b)
  if m:print(i,k,m.group()[:37],(a['title'] or '')[:85])
