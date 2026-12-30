"""Look up older public reporting on selected legal and political items."""
import json,re,pathlib
patterns={
 'christa':r'Christa (?:Gail )?Pike',
 'senators':r"\b(?:Tillis|Cornyn|Murkowski|Bill Cassidy|Rand Paul|John Curtis|Susan Collins|Lindsey Graham)\b",
 'tactics':r"\b(?:Houthi|Houthis)\b",
 'mbappe':r"Mbapp[eé]",
 'atletico':r"(?:Juli[aá]n [ÁA]lvarez|Barrios).{0,80}(?:injur|muscle|derby|injury)",
 'openai':r"(?:ChatGPT|OpenAI)",
 'mona':r"2029 (?:World Athletics|World Championships)|World Athletics Championships.{0,30}2029|World Athletics.{0,20}2031",
 'law':r"Rwandan genocide|Krist[oó]f Szalay|Gergely Guly[aá]s|P[eé]ter Szijjarto|J[aá]nos L[aá]z[aá]r|Hank[oó] Bal[aá]zs|immunity (?:vote|lifted)|Artemis Accords|Niger State|NSCDC"}
conds={'senators':r"Russian oligarch|Russia\b|\bPutin|Ukraine|president.s (?:family|son)|Trump Jr|Trump.s (?:son|family)|Senate Judiciary Committee|Trump Organization|World Liberty Financial|Trump family|Donald Jr|Trump.s (?:critics|business|financ)|Donald Trump.s family|\bKremlev|Trump.*ethics", 'openai':r"(?:attorneys? general|lawsuit|state prosecutor|sue[ds]? OpenAI|moratorium on AI)",'mbappe':r"\bNike\b|\bAdidas\b|sportswear|sponsorship", 'tactics':r"(?:Chinese|Beijing|Islamabad|Pakistani|Pakistan|China).{0,60}(?:[hH]outhis|mediation|fighting in Yemen|Saudi appeal|Houthi)"}
out={k:open('/tmp/f914-'+k,'w') for k in patterns}
p={k:re.compile(v, re.I) for k,v in patterns.items()}
c={k:re.compile(v, re.I) for k,v in conds.items()}
seen=set()
fast=re.compile(rb'Pike|Guly|L.z.r|immunity |Artemis|Niger State|NSCDC|Szijj|Szalay|Rwanda|World Athletics|2029 World|Tillis|Cornyn|Murkowski|Bill Cassidy|Rand Paul|John Curtis|Susan Collins|Lindsey Graham|Houthi|Mbapp|OpenAI|ChatGPT|Barrios|lvarez')
for f in sorted(pathlib.Path('articles/2026').glob('??/??/articles.jsonl')):
 dt='-'.join(f.parts[-3:-1])
 if not '06-24'<dt<='09-14':continue
 for i,l in enumerate(f.open('rb')):
  if not fast.search(l):continue
  r=json.loads(l)
  t=r.get('title') or ''
  if t in seen:continue
  seen.add(t)
  b=(t+' '+(r.get('content') or '')).replace('\n',' ')
  for k,reg in p.items():
   if k in ('tactics','openai','senators','atletico') and dt<'08-25':continue
   if k=='senators' and not any(w in l for w in [b'Tillis',b'Cornyn',b'Murkowski',b'Cassidy',b'Paul',b'Curtis',b'Collins',b'Graham']):continue
   m=reg.search(b)
   if not m:continue
   if k in c and not c[k].search(b):continue
   if k in ('mbappe','tactics'):m=c[k].search(b)
   print(dt,i,t[:82],b[max(m.start()-88,0):m.end()+185],file=out[k])
