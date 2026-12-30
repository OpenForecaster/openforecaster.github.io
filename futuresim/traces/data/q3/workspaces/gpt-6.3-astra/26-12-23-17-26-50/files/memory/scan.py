"""Find new mentions of question subjects and incumbent picks in a single day's articles.
Numbers on the left are zero-based in the original market file. Article numbers are per file.
"""
import csv, json, glob, re, sys, os, unicodedata, collections, datetime, pathlib
day = sys.argv[1]
def flat(s):
 return ' '.join(re.findall('[a-z0-9]+',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode('ascii').lower()))
def read(day):
 with open('articles/'+day.replace('-','/')+'/articles.jsonl') as f:
  return list(map(json.loads,f))
with open('memory/forecasts_2026-06-24.csv',encoding='utf-8-sig') as f:
 rows=list(csv.DictReader(f))
with open('market.csv') as f:
 active={r['qid'] for r in csv.DictReader(f) if r['is_resolved']=='False'}
latest={}
for path in sorted(glob.glob('predictions/*.json')):
 if os.path.basename(path)[:10]>day:continue
 with open(path) as f:
  for p in json.load(f):latest[p['question_id']]=p['outcomes']
articles=read(day)
if len(sys.argv)>2 and sys.argv[2].isdecimal():
 for k in sys.argv[2:]:
  a=articles[int(k)]
  if a['date_publish']<=day:print(k,a['title'],a['url'],(a['content'] or '')[:3400])
 sys.exit()
subjects=r'''Jaylen Brown
Palestinian Football|Jibril Rajoub
Khamenei.{0,70}funeral|funeral.{0,80}Khamenei
Trey Alexander
cyclospor
T20 World Cup
British Grand Prix|Silverstone
women.{0,10}T20
trade deficit
Farage|Rupert Lowe|by election
Hannah Dugan
Munteanu
Liberty Investigates
Boston.{0,22}quarterfinal
SK hynix|Alibaba.{0,20}IPO
India.{0,16}England.{0,12}T20
Bavi
Wimbledon
Kansas City.{0,20}quarterfinal
Typhoon Bavi
Wimbledon
Seahawks
Wimbledon
MotoGP
Brent Taylor|Todd Warner
MLB All Star|All Star ballot
Jo Yong Won|Zhao Leji
data cent.{0,60}moratorium|moratorium.{0,85}data cent
Dallas.{0,22}semifinal
Tour de France
Atlanta.{0,22}semifinal
World Cup.{0,25}referee|referee.{0,40}World Cup
most valuable (company|public)|market cap
Open Championship
Gaza.{0,25}strike
Morgan Rogers
third place play
Plessis|Kamaru Usman
mile world record|Josh Kerr
Golden Boot
World Cup.{0,28}(odds|favo.rite)
F1 standings|Antonelli
Golden Ball
National Security Bureau|Anas Khattab
Section 338
Syrsk
Typhoon Noul
monsoon.{0,45}(dead|deaths|flood)
Zimbabwe.{0,35}T20
wildfires
OPCW
gymnastics
Vozinha
LeBron
Hungarian Grand Prix
Bahrain Grand Prix|Bahrain GP
Hungary.{0,20}F1
Diomande
West Indies.{0,55}Test
Peru.{0,30}foreign minister|Fujimori
Houthis|Iraqi militias|Iran backed militias
Red Sea.{0,55}coalition
Hammack|Kashkari|Lorie Logan
Myanmar refugees|Rohingya
McCullum
UN Secretary General.{0,35}(selection|candidate|replace)|Grynspan
Cernavoda|Danube|Paks
javelin
Bruno Guimaraes
Glasgow.{0,65}Commonwealth
Skubal
ICE arrests
Rocket Classic
Mubadala
DC Open
Suu Kyi
Raja Shehadeh
RSF commander
Kansas.{0,20}Senate
Mohamed Salah
sea mines|mine clearance
Sarah Khalifa
Michigan.{0,24}Senate
Pakistan.{0,20}West Indies
Ye Win Oo
Rodri
Joseph Parker
Andy Ogles
Kashmir.{0,25}election
payrolls
Kate.{0,37}Gaza|aid boat|freedom flotilla|Gaza.{0,50}flotilla
Manor Solomon
Typhoon Dolphin
MotoGP
Golan Heights
Rhett Marques
Shakhtar|Shakhtyor
nuclear.{0,28}drought|Cernavoda|Danube|Paks\b|Nuclearelectrica|Kozloduy|Krsko
Ferran Torres
NextVision|Save the Children Norway|Redd Barna|Norway.{0,50}(pension fund|wealth fund)
Djed Spence
Caroline Bezengi
Africa Cup of Nations|WAFCON
Leagues Cup
Venezuela.{0,48}opposition|Figuera|Venezuela.{0,40}talks
Canadian Open|National Bank Open|WTA Toronto
Spanish Super Cup|Supercopa de Espana|Spanish Supercup
Bangladesh.{0,45}Test
strawweight
Cincinnati Open|Cincinnati Masters|Tirante|Choinski|Nakashima|Cincinnati.{0,40}(ATP|WTA|Djokovic|tennis)|Djokovic.{0,65}Cincinnati
Makhachev|Ian Garry|Ian Machado Garry|UFC 330
Nashville SC|Inter Miami|Messi.{0,45}(retire|return|leave|training)
Indonesia.{0,40}quake|quake.{0,40}Indonesia
Pan Pacific|Pan Pacs|Gretchen Walsh|Kate Douglass
Ledecky
Community Shield
WAFCON
St Jude Championship|FedEx St Jude|TPC Southwind
Pape Thiaw|Senegal.{0,65}(head coach|manager|coach)
hockey World Cup
Japan.{0,20}GDP
Ollie Watkins
embargo.{0,30}Iran
Medvedev
Cory Mills
Ukrain.{0,40}elections
Vindman
FDA commissioner|Makary
Imran Khan
Ezri Konsa
Nord Stream
Savinho
Aisha Wahab
Sinaloa
Alcaraz
Iranian proxy|Iranian proxies|Houthi attack|Houthi missile|Houthi.{0,60}(designat|sanction|aramco|refinery)|Kata.?.?ib Hezbollah
Baleba
Marmoush
Freedom 250
humanoid
AIPAC
Nottingham Forest
Hull City
Fabinho
400m hurdles
Bouaddi|Bouadi
Cincinnati Open|Cincinnati Masters|Tirante|Choinski|Nakashima|Cincinnati.{0,40}(ATP|WTA|Djokovic|tennis)|Djokovic.{0,65}Cincinnati
Silesia
Sinner
Dutch Grand Prix
Allan Elias
USS Abraham Lincoln
Hadjam
Eurovision
Celtic.{0,25}Champions League
PFA Player|PFA men
mixed doubles
Moscow.{0,40}(envoy|Witkoff)
measles
Nicolas Jackson
Xi.{0,35}Middle East
Barcola
Emiliano Martinez|Emi Martinez
Enzo Fernandez
King Harald
SCO summit
Martinelli
Sydney Marathon
Sydney Marathon
Gabriel Jesus
Raam|Mansour Abbas
Aston Villa
Elliot Anderson
Queiroz
Smotrich|Ben Gvir|Gamliel
Food Price Index
wildfire haze|haze.{0,80}(Malaysia|Indonesia|Sarawak|Singapore)|air quality.{0,45}Sarawak
Real Betis
bank.{0,45}Iran
MAGA Inc
La Liga
Ebola
Italian Grand Prix
Liverpool.{0,30}sponsor
Andrei Rodrigues
2030 census
England.{0,40}Pakistan
Mayun Island|Perim Island|Mayyun|Bab al Mand.{0,50}island
fuel stations
Donnarumma
US Open
5000m
Ultimate Championship
Venice Film Festival
Nottingham Forest
US Open
trilateral.{0,20}talks|Zelenskyy.{0,75}(proposal|talks)|Witkoff
javelin
Spanish Grand Prix
Manchester derby
Okinawa
200m
Alcaraz
Emmy
Emmy
Champions League final
weapons in (Earth )?orbit
Emmy
World Athletics Championships|2029 World Championships
UN General Assembly
rein in.{0,26}Houthi|Pakistan.{0,90}(Houthi|Saudi Arabia)|Houthi.{0,90}Pakistan
Campeones|Inter Miami|Cruz Azul
Niger State
squash
Mbappe.{0,40}(Nike|sponsor)
Trump Jr
UFC 331|Pantoja|Joshua Van
UFC 331|Tsarukyan|Ruffy
Madrid derby
Iran.{0,20}GDP
Asian Games
half marathon
Berlin.{0,30}election
individual medley
Rwandan genocide
Hanko|Szijjarto|Janos Lazar
individual medley
Sumud
weightlifting
breaststroke
Nations League
Artemis Accords
TikTok.{0,35}lawsuit
Asian Games
Kalshi
Nations League
Azerbaijan Grand Prix
last World Cup|retirement.{0,30}(Kohli|Sharma)
DOSB
Puyo Puyo
Nations League
Sindhu
squash
squash
Ramallah
sue.{0,36}OpenAI|halt.{0,55}ChatGPT
javelin
Nations League
Lance Stroll|Fernando Alonso
Morocc.{0,20}(election|prime minister)
Christa Pike
Asian Games'''.splitlines()
assert len(subjects)==len(rows),len(subjects)
view={}
seen=set()
for k,x in enumerate(articles):
 if (x['date_publish'] or day)>day or x['title'] in seen:continue
 seen.add(x['title'])
 view[k]=' '+flat((x['title'] or '')+' '+(x['content'] or ''))+' '
index=collections.defaultdict(set)
for k,content in view.items():
 for word in set(content.split()):index[word].add(k)
starts=collections.defaultdict(set)
hits=collections.defaultdict(set)
use_names='--names' in sys.argv
for i,r in enumerate(rows):
 if r['Question ID'] not in active:continue
 pat=subjects[i].lower()
 if i in (84,85,143,166):pat=r'\b'+pat+r'\b'
 # First words narrow the search if all alternatives have a complete first word.
 alternatives=pat.split('|')
 heads=[re.match(r'^([a-z0-9]+) ',a) for a in alternatives]
 pool=set().union(*(index[h[1]] for h in heads)) if all(heads) else view
 if re.fullmatch('[a-z0-9 ]+',pat):
  pool=index[pat.split()[0]] if ' ' in pat else view
  matching=[k for k in pool if ' '+pat in view[k]]
 else:
  rx=re.compile(r'\b(?:'+pat+')')
  matching=[k for k in pool if rx.search(view[k])]
 for k in matching:
  starts[i].add(k)
  hits[i,k].add(subjects[i])
 if not use_names:continue
 for name in latest.get(r['Question ID'],{}):
  nn=flat(name)
  if len(nn)>8 and ' ' in nn and nn not in ('united states','united kingdom','saudi arabia','new zealand','south africa','south korea','north korea','united arab emirates','manchester city','manchester united','real madrid','west indies','hong kong','new york','el salvador','middle east','los angeles','domestic demand','south sudan','supreme court','central sulawesi','new york city','costa rica','third place match','lawful permanent residency','sri lanka','no qualifying minister','united nations','vladimir putin','prince harry','donald trump','marco rubio','jd vance','xi jinping','keir starmer','university of oxford','life imprisonment','new york university','columbia university','five years in prison','death penalty','semifinals','round of 16','round of 32','community service','tamil nadu'):
   for k in index[nn.split()[0]]:
    if ' '+nn+' ' in view[k]:
     starts[i].add(k)
     hits[i,k].add(nn)
for i in sorted(starts):
 l=sorted(starts[i])
 print(f'{i:3} {subjects[i][:23]:23} {len(l):3}',','.join(map(str,l[:14])))
 if '--detail' in sys.argv:
  for k in l:print(f'     {k} {articles[k]["title"][:112]}',','.join(hits[i,k]))
