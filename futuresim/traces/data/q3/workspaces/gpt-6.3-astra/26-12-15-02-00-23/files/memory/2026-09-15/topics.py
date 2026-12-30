"""Look for updates on September markets via local daily archive."""
import sys,re
sys.path.insert(0,'memory')
from today import *
topics={
'legal':'NSCDC|Aniviye|Niger State|Mining Marshal|interior minister.{1,25}miner|Donald Trump Jr|Don Jr|Kremlev|Trump.{0,8}son.{1,20}(deal|gift|wedding)|Tillis|Senate Judiciary|Bill Cassidy|Murkowski|Rand Paul|Cornyn|Grassley|Naouar|Wael Nawar|Henchiri|Boughdiri|[Hh]unger strike|Bajinya|Nteziryayo|Mutabaruka|Ugirashebuja|Munyaneza|Rwanda.{0,30}genocide|prosecut.{0,30}rwanda|Kalshi|Christa Pike|embez[z]le|Jellinek|Janos Lazar|Peter Szijjarto|Gulyas|mentelmi jog|parliamentary immunity|TikTok.{1,60}(litigation|safety|attorney|suit|settle)|attorney.{1,40}tiktok|openai.{1,85}(court|safety|state attorney|lawsuit|settle)|(?:attorney general|sue|judge).{1,35}(openai|chatgpt)|Chatgpt.{1,50}(state of|lawsuit|safety|attorney)',
'world':'UN general assembly|Yemeni.led|Sudanese.led|peace process.{1,30}(sudan|yemen)|civil society organi[sz]ations|humanitarian (?:and|appeal|organ[is]|groups|agencies|access|aid.{1,20}(organi|group))|NGOs|Iran.{1,30}(GDP|economic output|growth|industrial production)|Artemis Accords|Berlin election|Die Linke|Rhein.Ruhr|Munich.{1,50}Olympic|Summer Olympics.{0,50}Munich|DOSB|Ramallah.{1,50}(office|status|diplomat)|diplomatic status|representative office|settlement (?:trade|imports|goods)|Morocc.{1,40}elect|Lekjaa|Benkirane|Istiqlal',
'sport':'asian games|asiad |Gilas|Puyo|campeones|cruz azul|inter miami|Hammamy|amina orfi|qatar (?:classic|squash)|watanabe|sivasangari|squash (?:player|event|champ)|eain yow|noor zaman|anahat|mbappe|derbi madrileno|atletico madrid|Real Madrid|Kohli|Rohit Sharma|one.day (?:world cup|international.{1,25}world cup)|last world cup|retire.{1,35}odi|nations league|sindhu|yu zidi|ohashi|yiting|mirabai|boonson|tada shuhei|nishioka|Ngetich|Rengeruk|Tesfay|world athletics road|copenhagen half|half marathon|Nadeem|pathirage|Pantoja|Joshua Van|UFC 331|Tsarukyan|Ruffy|Aston Martin|Fernando Alonso|Norris|Baku.{1,50}(GP|prix)|Antonelli|Formula (?:1|One)|Ronaldo|Kane injured|Tuchel|Lee Young.jun'}
ps={k:re.compile(norm(v)) for k,v in topics.items()}
for i,r in unique():
 t=norm(r['title'])
 s=t+' '+norm(r['content'])
 for k,p in ps.items():
  m=p.search(s)
  if m:print(i,k,m.group()[:33],t[:85])
 if 'houthi' in s or 'yemen' in s:
  if re.search(r'beijing|islamabad|pakistan|chinese|china|re[i]?n in|mediat|ankara|restrain|saudi appeal|contact.{1,12}iran|talks.{1,15}iran|asked iran|phone call|wang yi|tehran.{1,35}urg|turkiye|calls on iran|foreign ministry.{0,40}iran',s):
   print(i,'houthis',t[:85])
