from pathlib import Path
import json,re
targets={
 '237':r'(?:2027|(?:last|final|ODI) World Cup).{0,90}(?:Kohli|Rohit|Jadeja|Bumrah|Shami|Rahul)|(?:Kohli|Rohit|Jadeja|Bumrah|Shami|Rahul).{0,90}(?:2027|(?:last|final|ODI) World Cup)',
 '241':r'Chiu Pin|[Ss]indhu.{0,100}[Cc]hiu|(?:badminton|shuttlers?).{0,180}(?:Sep\w*\.? ?(?:2[6789]|30)|(?:Sept?\w*\.? ?|[–-])(?:29|30)\b|September \d\d[-–])|(?:September|Sept\.?|Sept?\.?) ?(?:2[689]|30).{0,160}(?:badminton|shuttle)|[Bb]adminton:.{0,25}[-–] ?(?:Sep|29|30)',
 '242':r'[Ss]ivasangari|[Ss]atomi [WK]|[Aa]nahat.{0,120}(?:[Ww]atanabe|[Kk]aido|[Ss]ivasangari)|Noor Zaman|[Nn]g [Ee]ain|[Aa]shab [Ii]rfan|[Ii]rfan [Mm]uhammad|Abhay Singh.{0,80}(?:rank|best|defeat|won|seed|crash|[Ii]rfan)',
 '239':r'kurihara|(?:puyo puyo|paritosh.{0,20}esport|[Kk]ang [Dd]ong-?[Ss]hin)',
}
rx={k:re.compile(v,re.I) for k,v in targets.items()}
fos={k:open('/tmp/a0925_'+k,'w') for k in targets}
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl'),reverse=True):
 d='2026-'+f.parts[2]+'-'+f.parts[3]
 if d>'2026-09-25':continue
 for i,l in enumerate(f.open('rb')):
  low=l.lower()
  if not (any(w in low for w in [b'pin-chian',b'pin chian',b'sindhu',b'badminton',b'shuttler',b'kurihara',b'puyo puyo',b'paritosh',b'sivasangari',b'ashab irfan',b'watanabe',b'abhay singh',b'eain yow',b'noor zaman',b'anahat',b'irfan muhammad']) or (d>='2026-09-01' and (b'2027' in low or b'world cup' in low) and any(w in low for w in [b'kohli',b'rohit',b'jadeja',b'bumrah',b'shami',b'rahul']))):continue
  r=json.loads(l)
  if (r['date_publish'] or d)>'2026-09-25':continue
  t=' '.join(((r['title'] or '')+'. '+(r['content'] or '')).split())
  for k,reg in rx.items():
   if k=='237' and d<'2026-09-01':continue
   for m in reg.finditer(t):
    s=t[max(0,m.start()-94):m.end()+140]
    if s[:136] in seen:continue
    print(d[5:],i,s,file=fos[k]);seen.add(s[:136])
