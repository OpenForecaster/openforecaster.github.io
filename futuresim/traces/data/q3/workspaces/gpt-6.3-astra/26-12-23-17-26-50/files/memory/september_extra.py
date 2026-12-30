"""Look for related reports not always identified by the main scan."""
import re,json,collections,sys
day=sys.argv[1]
m=collections.defaultdict(list)
pat=[r"Shirt sponsor|standard chartered|Rodrigues.{0,30}Pol[ií]cia|mendon[cç]a|Donnarumma|Syria.{0,15}trilateral|Saudi Arabia.{0,40}Houthi|Drapatyi|Saudis.{0,50}Houthi|US Congress.{0,60} census|2030 Census|exclud.{0,25}noncitizen|Puyo|Formula (1|One)|Italian Grand Prix|Monza|president.{0,40}peace talks",r"Swiatek|Rybakina|Nakashima|Shelton|Learner Tien|Tiafoe|Taylor Fritz|Alexander Zverev|Gauff|gas stations|petrol station|gas station|service stations|Sumy|Chernihiv|UK sanctions|Feiglin|Ofei|Saintfiet|Black Stars|Ghana.{0,30} coach|\bhaze\b|diplomatic status|Rwanda.? genocide|[Uu]ltimate [Cc]hampionship",r"Enzo Fern|Iliman Ndiaye|Lionel Scaloni|[ÁA]lvarez|Gon[cç]alo Ramos|Bellingham|Emery|Harwood-Bellis|Ronaldo|Kylian|Betis|Rice.{0,16}injury|suspension.{0,25}strike|Sumud|hunger strike|\bISU\b|Verdict.{0,30}Kalshi|ChatGPT.{0,25}(sue|stop)|Indycar|Andrea Kimi|[Mm]orocc.{0,37}election|Somali.{0,38}funding|Berlin state|AIPAC",r"flotilla|execution.{0,30}Tennessee|Niger State|China Games|Asian Games|Olympic bid|DOSB|Elon Musk.{0,30}weapon|Tigray|MAGA Inc\b|bank.{0,50}Iran|tax.{0,20}TikTok|Kalshi|Tillis|Supreme Court Justice.{0,25}Brazil|Kivu|houthi.{0,40}iran"]
regexes=list(map(lambda p:re.compile(p,re.I),pat))
for i,l in enumerate(open("articles/"+day.replace('-','/')+"/articles.jsonl")):
 x=json.loads(l)
 if (x['date_publish'] or day)>day:continue
 t=(x['title'] or '')+' '+(x['content'] or '')
 for k,v in enumerate(regexes):
  z=v.search(t)
  if z:m[k].append((i,z.group(0)[:22],(x['title'] or '')[:72]))
for k,vs in sorted(m.items()):
 print(k,len(vs))
 print('\n'.join(str(i)+' '+b+' '+c for i,b,c in vs))
