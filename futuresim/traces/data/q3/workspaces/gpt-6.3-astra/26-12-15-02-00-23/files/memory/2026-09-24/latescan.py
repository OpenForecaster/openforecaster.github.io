"""Look for overlooked context from the available local archive up to Sep 24."""
from pathlib import Path
import json,re,unicodedata
cats={
'sindhu':r'(?:chen yu.?fei.{0,400}sindhu|sindhu.{0,400}chen yu.?fei|chen yu.?fei.{0,70}(?:championship|ranking|defeat|loss|beat|final|form))',
'legal':r'(?:(?:tiktok|tik tok).{0,85}(?:attorney general|settle(?:ment)?|youth safety|settled|arkansas|nebraska|kentucky|texas lawsuit|utah|litigation|ag james)|(?:attorney general|settles?|settlement|lawsuit|youth.safety|arkansas|nebraska|kentucky|utah|texas).{0,90}(?:tiktok|tik tok)|(?:kalshi|prediction markets?).{1,100}(?:circuit|apel(l|l)ate|appeals court|judges?|maryland|ohio|tennessee)|(?:appeals court|appellate|circuit|ohio|kentucky|tennessee|maryland).{1,80}(?:kalshi|prediction market)|christ[aie]+ pike|tennessee.{0,60}(?:death row|executions?))',
'other':r'(?:(?:squash|asiad|asian games).{0,165}(?:zaman|eain yow|irfan muhammad|ryunosuke|tsukue|abhay singh|chotrani|alex lau|sivasangari|watanabe)|(?:zaman|eain yow|irfan muhammad|ryunosuke|tsukue|abhay singh|chotrani|alex lau).{0,90}(?:squash|asiad|asian games|psa|singles)|yuki koike|keli zeng|zeng keli|malham al|shuhei tada|xie zhenye|puyo puyo|(?:russell|mercedes).{1,95}(?:power unit|engine penalty|grid penalty)|(?:grid penalty|equipment change).{1,88}(?:russell|baku))',
'office':r'(?:ramallah.{1,74}(?:diplomat|mission|embassy|office|consul|visa)|(?:representative office|diplomat|mission|embassy|consul|visa).{1,74}(?:ramallah)|revoke.{1,36}(?:diplomatic|diplomats)|(?:canadian|irish|dutch|british|belgian) diplomat.{1,75}(?:israel|palestin|ramallah)|(?:pam|royal palace|minister).{1,65}(?:lekjaa|mansouri|bensaid|ouahbi))',
'world':r'(?:2027.{1,69}(?:my last|my final|would be his last|will be his last|could be his last|his final (?:odi |men.s )?world cup|my fifth|my retirement)|(?:last|final|retir\w*) (?:odi )?world cup.{1,70}(?:2027|kohli|rohit|jadeja|bumrah|shami)|(?:kohli|rohit|jadeja|bumrah|shami).{1,75}(?:my last|my final|final odi world cup|last odi world cup)|(?:2027 (?:odi )?world cup).{1,69}(?:retire|farewell|retirement))'
}
quick=re.compile(br'Yufei|Yu Fei|Sindhu|TikTok|Tiktok|Kalshi|kalshi|prediction market|Pike|Tennessee|Asian Games|[Ss]quash|Eain Yow|Zaman|Abhay Singh|Sivasangari|Puyo|Zhenye|Koike|Shuhei|Zeng|[Rr]ussell|grid penalty|Ramallah|[Dd]iplomat|[Ll]ekjaa|[Mm]ansouri|Bensaid|Ouahbi|2027|Kohli|Rohit|Jadeja')
p={k:re.compile(v) for k,v in cats.items()}
out={k:open('/tmp/f924-'+k,'w') for k in p}
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
 dt='/'.join(f.parts[-3:-1])
 if not '06/24'<=dt<='09/24':continue
 for i,line in enumerate(f.open('rb')):
  if not quick.search(line):continue
  x=json.loads(line)
  t=x['title'] or ''
  if t in seen:continue
  b=' '.join((t+' '+(x['content'] or '')).lower().split())
  seen.add(t)
  for k,q in p.items():
   m=q.search(b)
   if m:print(dt,i,t[:65],b[max(m.start()-29,0):m.end()+92].replace('\n',' '),file=out[k])
