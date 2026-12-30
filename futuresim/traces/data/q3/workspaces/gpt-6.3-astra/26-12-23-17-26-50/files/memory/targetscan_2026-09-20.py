from pathlib import Path
import json,re
pat={
224:r"(?i)Bajinya|Banzegamaso|Mutabaruka|Munyaneza|Nteziryayo|Ugirashebuja|Bazaramba|(?:Rwanda.{0,30}genocide|genocide.{0,24}Rwanda).{0,180}(?:UK\b|England|Metropolitan Police|Britain|London|CPS|British)|(?:UK\b|England|Metropolitan Police|Britain|London|CPS|British).{0,180}(?:Rwanda.{0,30}genocide|genocide.{0,24}Rwanda)",
231:r'(?i)artemis accords|artemis.{1,18}signator|artemis.{1,16}acuerd',
237:r'(?i)(?:last|final|2027|goodbye|retir\w*|swansong).{0,36}(?:world cup|worldcup|showpiece|show piece)|(?:World Cup|worldcup).{0,45}(?:last|final for india|2027|retir\w*|swansong|farewell)',
233:r'(?i)boonson|puripol|shuhei tada|nishioka.{0,45}100m|deng xinrui|yanagita',
243:r'(?i)ng eain yow|noor zaman|ve[ei]r chotrani|abha[yi] singh',
225:r'(?i)\bHank[oó]\b|(embezzl\w*|suspension|immunity).{0,100}(?:hungar|szijj|fidesz)|(?:hungar|szijj|fidesz).{0,100}(?:embezzl\w*|suspension|immunity)',
232:r'(?i)(?:youth safety|attorney general|suit|settle\w+).{0,110}tiktok|tiktok.{0,110}(?:safety|attorney general|suit|settle\w+)',
250:r'(?i)Christa Pike|(?:Pike.{0,100}(?:Tennessee|execution|death row)|(?:Tennessee|execution|death row).{0,100}Pike)',
251:r'(?i)korea.{0,28}(?:qatar|saudi arabia|tajikistan|uae|united arab emirates|pakistan)|China.{0,60}(?:Iran|Myanmar|syria|football team|soccer team)|football.{0,16}under.23|China.{1,15}North Korea|Asian Games.{0,30}men.s (?:football|soccer)'}
patterns={k:re.compile(v) for k,v in pat.items()}
seen=set()
for f in sorted(Path('articles/2026').glob('??/??/articles.jsonl')):
 day='2026-'+f.parts[2]+'-'+f.parts[3]
 if day>'2026-09-20':continue
 for i,line in enumerate(f.open('rb')):
  loc=line.lower()
  targets=[]
  if any(k in loc for k in (b'rwanda',b'bajinya',b'munyaneza',b'ugirashebuja',b'mutabaruka',b'nteziryayo')):targets.append(224)
  if b'artemis' in loc: targets.append(231)
  if b'pike' in loc: targets.append(250)
  if b'tiktok' in loc:targets.append(232)
  if b'hanko' in loc or b'hank\xc3\xb3' in loc or b'hungar' in loc or b'fidesz' in loc or b'szijj' in loc:targets.append(225)
  if day>='2026-09-01' and (b'crick' in loc or b'odi' in loc) and (b'2027' in loc or b'world cup' in loc) and b'india' in loc:targets.append(237)
  if b'squash' in loc or b'eain yow' in loc: targets.append(243)
  if day>='2026-09-14' and (b'asian games' in loc or b'asiad' in loc or b'under-23' in loc or b'u-23' in loc) and (b'football' in loc or b'soccer' in loc):targets.append(251)
  if b'sprint' in loc or b'boonson' in loc:targets.append(233)
  if not targets:continue
  a=json.loads(line)
  if (a['date_publish'] or day)>'2026-09-20':continue
  content=(a['title'] or '')+' '+(a['content'] or '')
  for k in targets:
   for j in patterns[k].finditer(content):
    sn=content[max(j.start()-95,0):j.end()+110].replace('\n',' ')
    if k==237 and not re.search('(?i)rohit|kohli|jadeja|bumrah|shami|pandya|rahul|retire|final (?:ODI )?World Cup|last (?:ODI )?World Cup',sn): continue
    if (k,sn[:155]) in seen:continue
    print(k,day,i,sn)
    seen.add((k,sn[:155]))
