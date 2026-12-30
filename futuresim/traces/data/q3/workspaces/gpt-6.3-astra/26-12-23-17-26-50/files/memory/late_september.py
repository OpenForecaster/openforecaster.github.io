"""Look for event results and domain vocabulary for remaining September markets.
Only date-eligible articles, with original offsets. Run alongside scan.py.
"""
import json,re,sys,unicodedata,csv
day=sys.argv[1]
active={r['qid'] for r in csv.DictReader(open('market.csv')) if r['is_resolved']=='False'}
ix=list(csv.DictReader(open('memory/forecasts_2026-06-24.csv',encoding='utf-8-sig')))
terms={
216:r'ufc 331|pantoja|flyweight|tsarukyan|mauricio ruffy|joshua van',
218:r'madrid derby|derbi madrileno|atletico madrid|julian alvarez',
219:r'(?:iran|tehran).{0,70}(?:gdp|economic contraction|statistics centre|economy shrank|economic growth|statistical cent)|(?:gdp|economic growth|economic contraction|statistical cent).{0,65}(?:iran|tehran)',
220:r'(?:bronze|japan|korea|china|iran).{0,60}basketball|basketball.{0,60}(?:asian games|asiad|japan|korea|china|iran)',
221:r'road running|half.marathon|(?:ngetich|ng etich|rengeruk|loleo|jerono|fotyen|gidey|chebet)\b',
222:r'berlin.{0,60}(?:poll|election|linke|cdu|evers|afd)|(?:afd|linke|election|cdu|poll).{0,60}berlin',
223:r'medley|yu zidi|yu yiting|ke wenxi|mio narita|ohashi|watanabe|breaststroke',
224:r'(?:rwanda|kigali).{0,60}(?:extradit|arrest|genocide|charged)|1994 genocide|bajinya|mutabaruka|munyaneza|nteziryayo|ugirashebuja',
225:r'hanko\b|szijjarto|fidesz|embezzlement.{0,50}hungar|parliamentary immunity',
227:r'naouar|naouwar|henchiri|boughdiri|channoufi|(?:tunisia|flotilla).{0,80}(?:hunger|strike|activist)',
228:r'weightlift|mirabai|song gum|sukcharoen|huihua|zhihui|shumiao',
230:r'uefa nations league|(?:ronaldo|portugal|wales|tuchel|de la fuente|spain|england|israel|ireland|les bleus|azzurri|belgium|montella).{0,56}(?:squad|nations league|call up|withdrew|injury|pulls out)',
231:r'artemis accords|artemis sign|(?:signatory|signatories).{0,42}(?:nasa|space)',
232:r'(?:attorney general|settle|lawsuit).{0,90}(?:tiktok|chatgpt|openai)|(?:tiktok|chatgpt|openai).{0,90}(?:settle|suit|attorney general|state court|injunction|halt development)',
233:r'boonson|puripol|shuhei tada|nishioka|deng xinrui|yanagita|(?:asian games|asiad).{0,100}(?:sprint|100m|100 metres)',
234:r'kalshi|cftc|event contracts',
236:r'baku|azerbaijan grand prix|stroll.{0,30}(?:teammate|partner)|aston martin|fernando alonso',
237:r'(?:world cup|retir\w+).{0,60}(?:rohit|kohli|jadeja|shami)|(?:rohit|kohli|jadeja|shami).{0,60}(?:world cup|retir)|last odi world cup',
238:r'dosb|olympic bid|munich.{0,30}olympic|rhine ruhr|rhein ruhr|german olympic|2036 olympic',
239:r'puyo|kurihara|yuuki|kang dong|paritosh',
241:r'sindhu|wang zhiyi|an se young|akane yamaguchi|women s singles badminton',
242:r'sivasangari|siva sangari|satomi watanabe|anahat|eain yow|noor zaman|chotrani|(?:asian games|asiad).{0,75}squash|squash.{0,60}(?:asian games|asiad|gold|malaysia)',
244:r'(?:mission|diplomat|representative office|expel).{0,75}(?:ramallah|palestinian authority|west bank)|ramallah.{0,75}(?:mission|diplomat|representative office|expel)',
246:r'javelin|pathirage|arshad nadeem',
249:r'lekjaa|lakjaa|el mansouri|chouki|chaouki|istiqlal|benkirane|morocc\w*.{0,62}(?:poll|vote|election|prime minister|new government)',
250:r'christa pike|tennessee.{0,57}(?:execution|death row|lethal injection)|(?:execution|death row).{0,56}tennessee',
251:r'(?:asian games|asiad|korea|china).{0,50}(?:men s football|under 23|u23|men s soccer)|(?:men s football|men s soccer|soccer team|football team).{0,55}(?:asian games|asiad|nagoya|aichi)',
}
# Some shared keyword lists remain relevant after the first market closes.
terms[225]+=r'|orban|panyi miklos|pocs janos|kocsis mate|mentelmi|hungar.{0,70}immunity'
terms[223]+=r'|zhihao|haiyang|shin ohashi|oohashi|watanabe ippei|narita mio'
terms[228]+=r'|weight lifting|49kg|ri song|songgum|chanu'
terms[230]+=r'|ronaldo|jorge jesus|tuchel|de la fuente|zidane|mancini|hallgrimsson|nations league'
terms[231]+=r'|artemis.{0,15}accord|(?:lunar|moon).{0,26}(?:sign|accord)'
terms[233]+=r'|100 meter sprint|100 metre sprint|kiryu|abdulla abkar|tetsuo|tada shuhei'
terms[234]+=r'|prediction market.{0,60}(?:court|appeal|gambling|betting)'
terms[236]+=r'|antonelli|alons[oó]|mclaren|f1 grand prix'
terms[237]+=r'|2027 odi|final world cup|last world cup|(?:world cup|retir\w+).{0,56}(?:shami|rahul|bumrah|india s)|2027 world cup'
terms[241]+=r'|badminton|an seyoung'
terms[242]+=r'|abhay singh|saurav ghosal|ivan yuen|azman|zaman noor'
terms[251]+=r'|(?:china|chinese|iran|korea|saudi arabia|saudis|japan|uzbekistan).{0,75}(?:football|soccer).{0,60}(?:nagoya|asian games|asiad)|u 23|under 23|kariya|miz[u]+ho stadium'
groups={223:[226,229],230:[235,240,247],232:[245],236:[248],242:[243]}
patterns={i:re.compile(r'\b(?:'+rx+')') for i,rx in terms.items() if any(ix[j]['Question ID'] in active for j in [i]+groups.get(i,[]))}
results={i:[] for i in patterns}
for k,line in enumerate(open('articles/'+day.replace('-','/')+'/articles.jsonl')):
 a=json.loads(line)
 if (a['date_publish'] or day)>day: continue
 t=' '.join(re.findall('[a-z0-9]+',unicodedata.normalize('NFKD',str(a['title'])+' '+str(a['content'])).encode('ascii','ignore').decode().lower()))
 for i,r in patterns.items():
  m=r.search(t)
  if m:results[i].append((k,m.group(),a['title']))
for i,items in results.items():
 for k,term,title in items:print(i,k,term[:36],str(title)[:85])
