from pathlib import Path
import json,re
targets={
 '232':r'TikTok.{0,70}(?:safety|settle|lawsuit|addict|teen|youth|harm|minors)|(?:attorney general|safety|settle|lawsuit|addict|teens|youth|harm|children).{0,80}TikTok',
 '233':r'puripol|boonson|xie zhen|tada shuhei|shuhei tada|nishioka|zeng keli|keli zeng|[Bb]alushi.{0,15}10[.]',
 '234':r'kalshi.{0,300}(?:circuit|appeals court|Ohio|Maryland)|(?:circuit|appeals court|Ohio|Maryland).{0,300}kalshi',
 '239':r'(?:puyo|puzzle game|[YK]uki [K]urihara|dong.?shin|Paritosh.{0,30}esports)',
 '241':r'Sindhu.{0,130}(?:Chen Yu|Wang Zhi|medal|quarter|round of)|(?:chen yu|quarter.final|round of 16).{0,110}sindhu|(?:badminton|shuttlers?).{0,100}(?:sept.? ?2[789]|septem\w* 2[789])',
 '244':r'(?:Israeli|Isra[ée]l|settlements?|West Bank|Sa.ar).{0,150}(?:Ramallah office|representative office|diplomatic status|boycott|diplomatic visa|Dutch|Netherlands|settlement trade|revoke|sanction.{0,20}trade|visas for|[Ii]rish diplomat|accreditation)|(?:retaliat\w*|boycott|ban on trade|visa[s]?|withdraw\w*|diplomatic status|sanctions?).{0,100}(?:[Ss]ettlement[s]?|Ramallah|West Bank|Dutch|[Ii]sraeli goods)',
 '245':r'(?:state attorney general|attorney general|Florida|California|(?:New York|Delaware|Texas) AG).{0,120}(?:[Cc]hat[Gg][Pp][Tt]|[Oo]pen[Aa][Ii])|(?:[Cc]hatGPT|OpenAI).{0,130}(?:[Aa]ttorney [Gg]eneral|Florida|state lawsuit)',
 '246':r'nadeem.{0,75}throw|pathirage|rumesh|rohit yadav',
 '248':r'Fernando Alonso|[Ll]ance [Ss]troll|Aston Martin.{0,65}2027',
 '249':r'Lekjaa|el mansouri',
 '250':r'Christa [A-Za-z ]{0,9}Pike|Slemmer|Tennessee.{0,100}(?:clemency|execution|death row|lethal injection)',
}
rx={k:re.compile(v,re.I) for k,v in targets.items()}
fos={k:open('/tmp/f0924_'+k,'w') for k in targets}
seen=set()
for f in sorted(Path('articles/2026/09').glob('??/articles.jsonl'),reverse=True):
 d='2026-09-'+f.parts[3]
 if d>'2026-09-24':continue
 for i,l in enumerate(f.open('rb')):
  low=l.lower()
  if not any(w in low for w in [b'kalshi',b'sindhu',b'kurihara',b'puyo',b'paritosh',b'puripol',b'boonson',b'shuhei',b'nishioka',b'xie zhen',b'zeng ',b'balushi',b'badminton',b'shuttler',b'israel',b'settlement',b'ramallah',b'west bank',b'openai',b'chatgpt',b'lekjaa',b'mansouri',b'slemmer',b'christa',b'tennessee',b'tiktok',b'alonso',b'hirage',b'rumesh',b'rohit yadav',b'nadeem',b'stroll',b'aston martin']): continue
  r=json.loads(l)
  if (r['date_publish'] or d)>'2026-09-24':continue
  t=' '.join(((r['title'] or '')+'. '+(r['content'] or '')).split())
  for k,reg in rx.items():
   for m in reg.finditer(t):
    s=t[max(0,m.start()-80):m.end()+155]
    if s[:132] in seen:continue
    print(d[-2:],i,s,file=fos[k]);seen.add(s[:132])
