"""Look for event entries, form and schedule in the local archive."""
from pathlib import Path
import json,re
patts={
 '100m':r'(?:boonson|puripol|shuhei tada|nishioka naoki|naoki nishioka|kiryu|xie zhenye|deng zhijian|abdul hakim sani|hiroki yanagita|sota miwa|sani.brown)',
 'javelin':r'(?:81\.49m?|arshad nadeem|yashvir singh|rumesh (?:tharanga|pathirage))',
 'football':r'(?:saudi.{1,24}(?:u.?23 |team |Arabia ).{1,40}(?:korea|uzbekistan|asian games)|Uzbekistan.{1,50}(?:Group C|Saudi Arabia|Korea)|china.{1,53}(?:u.?23|football team|group B (?:match|game|encounter)|iran (?:in|at) the asian games)|(?:group B|men.s football|soccer team|u.?23).{0,50}(?:china|south korea|japan|dprk)|Korea.{0,40}(?:Group D|quarterfinals against|u.?23 Saudi|men.s football))',
 'squash':r'(?:eain yow|noor zaman|veer chotrani|abhay singh|sanjay jeeva|sivasangari|satomi watanabe|Rachel Arnold|tomato ho|tanvi khanna|anahat singh)',
 'games':r'(?:Kang Dong.shin|Kurihara|tzu.ang kuo|puyo puyo|Paritosh.{0,40}esports|shin (?:o|ō)hashi|haiyang|dong zhihao)',
}
p={k:re.compile(v,re.I) for k,v in patts.items()}
quick=re.compile(br'Boonson|Puripol|Shuhei|Nishioka|Kiryu|Zhenye|Zhijian|Sani Brown|Sani-Brown|Yanagita|81\.49|Nadeem|Yashvir|Rumesh|Asian Games|Asiad|[Uu]-?23|Eain Yow|Zaman|Chotrani|Abhay Singh|Sivasangari|Watanabe|Rachel Arnold|Jeeva|Anahat|Tomato Ho|Tanvi Khanna|Dong-shin|Kurihara|Puyo|Zhihao|Haiyang|Ohashi')
out={k:open('/tmp/f923-'+k,'w') for k in p}
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
 dt='/'.join(f.parts[-3:-1])
 if not '08/01'<=dt<='09/23':continue
 for i,line in enumerate(f.open('rb')):
  if not quick.search(line):continue
  x=json.loads(line)
  t=x['title'] or ''
  if t in seen:continue
  b=t+' '+(x['content'] or '')
  seen.add(t)
  for k,q in p.items():
   m=q.search(b)
   if m:print(dt,i,t[:65],b[max(m.start()-48,0):m.end()+112].replace('\n',' '),file=out[k])
