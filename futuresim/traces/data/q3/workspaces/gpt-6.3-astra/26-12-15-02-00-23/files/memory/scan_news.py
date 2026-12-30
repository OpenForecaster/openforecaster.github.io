"""Find new mentions in the daily snapshot. For a full article use python memory/today.py LINE ..."""
from today import *
from collections import defaultdict, Counter
import glob
phrases=defaultdict(set)
ban=set('if by where the when next january february march april may june july august september october november december who what which whichs as which whichs how who with in whose whom will how of for player fifa f1 uefa china new india japan uk us usa russia germany france brazil israel england ireland south north australia asia africa europe spain tennis t20 italy pakistan canada mexico scotland turkey iran afghanistan egypt yemen uae israel united states country countries court high president government league world cup stage phase one trump joe biden donald trump vladimir putin paul red sea city washington dc none draw final first third men women australian open british american womens national team september day organization new york north carolina rio syria west bank euro european nigeria saudi arabia group seven order no yes court ever september inter race tour after state if winner match election monthly million rate billion party china england military quarterfinals madrid us open general prime minister supreme court supreme court senate pm state house fc qualification summer gaza september international sector team head safety world september appoint announce district july team atlanta boston major middle east war national championship team appointment report key vote last home games central jury sports leading drew team international official vice january annual release trump hong kong fifth west east or club third games men s derby no other funding qualification principal authorities official youth times investigation israel government sanctions armed indian july august federal market rates outgoing emergency royal european ministry democratic republican votes basketball agent rankings football iraq stock flood foot california london capital china turkey journalist theft building mike jennifer tuesday president june once title pair quarterfinal league workers national allied roman political place select coal announced board world judge peace support australia recognition country chief agency strike great heat mission national closed qualifying first support runner meeting nation officials official speech single second us spanish national title final prime minister initial stock star power financial positive total medal manager news award top name new foreign matter elected british takeover june company september office power year record government award women series percent champion parties members national national day announced death standings special runner judge charged coach court son first airline thursday september george high group international increase next chapter september presidency england france us attacks taiwan nepal south new september west chairman month candidate executive appointment front card formula federation secretary first quarter september win boat night chris asked agreement co gold talks united recent leaders development case biggest capitals military government 2026 2027'.split())
exclude=set('united states|south africa|south korea|saudi arabia|north korea|united kingdom|new york|united arab emirates|donald trump|vladimir putin|white house|middle east|world cup|new zealand|gaza city|president donald trump|world cup final|new york city|west bank|united nations|european union|sri lanka|north carolina|west indies|no organization qualified|no qualifying minister|united states of america|new jersey|south carolina|new mexico|israel|palestinian state|los angeles|australian open|no winning scorer|israeli government|supreme court|real madrid|world cup golden boot|africa cup|united states senate|prime minister|new delhi|east coast|white house|world cup semifinal|us open|world cup quarterfinal|world cup final|men s|central america|fifa world cup|south east|middle east|u s|arab world|west africa|gulf of aden|new york times|new york yankees'.split('|'))
def normalize(s):return ' '.join(re.findall(r'[a-z0-9]+',norm(s)))
def add(phrase,i,also_last=False):
 p=normalize(phrase)
 if not p or p in exclude or len(p)<=3 or p.isdigit():return
 words=p.split()
 if len(words)==1 and (p in ban or len(p)<5):return
 if len(words)>5:return
 phrases[p].add(i)
 if also_last and len(words)>1 and len(words[-1])>=6 and words[-1] not in ban and words[-1] not in ['williams','johnson','anderson','edwards','carter','james','jackson','sharma','martin','taylor','roberts','walker','hudson','robinson','kumar','department','houston','sports','singh','transport','harris','miller','jones','morgan','country','palace','supreme','secretary','madrid','william','thompson','bennett','rodriguez','united','julian','ferguson','brown','question','government','constitution','ministry','association','press','office','ball','london','federation','official','general']:phrases[words[-1]].add(i)
for i,r in enumerate(rows):
 if r['is_resolved']!='False' or not r['my_prediction']:continue
 for name in json.loads(r['my_prediction']):add(name,i,r['answer_type']=='string (name)')
 title=r['title']
 for chunk in re.findall(r"(?:[A-ZÀ-Ž][\wÀ-ž'-]*(?:[ ]+|$)){1,6}",re.sub(r"’s\b|['’]s\b",'',re.sub(r'[,?()]',' ',title))):add(chunk.strip(),i)
 for w in re.findall(r"\b[a-zA-Z]{7,}\b",title):
  if normalize(w) not in ban and w[0].isupper():add(w,i)
# Keep supplemental terms attached to question IDs when the market is reordered.
active_index={r['qid']:i for i,r in enumerate(rows) if r['is_resolved']=='False'}
additional={
    'typhoon': ['446236', '66613', '442417', '737715'],
    'cyclospora': ['633052'],
    'shree charani': ['799550'],
    'hynix': ['279946'],
    'jaylen brown': ['344207'],
    'trey alexander': ['177324'],
    'bruno guimaraes': ['108618'],
    'skubal': ['805635'],
    'typhoon bavi': ['446236', '66613'],
    'khamenei funeral': ['659176'],
    'fomc': ['942650'],
    'grand prix': ['747581', '897546', '556116', '918398', '315568'],
    'sinner': ['985440', '742225', '372528', '891014'],
    'tour de france': ['24813'],
    'wimbledon': ['985440', '846335', '742225'],
    'pfa': ['53266'],
    'doping': ['723378'],
    'mls': ['541001'],
    'aid flotilla': ['251083', '788295'],
    'us open tennis': ['608158', '891014'],
    'tsunami': ['764544'],
    'womens t20': ['258607', '799550'],
    'two way deal': ['177324'],
    'bavi': ['446236', '66613'],
    'wyatt hodge': ['799550'],
    'golden boot': ['201629'],
    'golden ball': ['581542'],
    'data center moratorium': ['803035'],
    'seahawks sale': ['902592'],
    'typhoon noul': ['442417'],
}
for p,ids in additional.items():
 for qid in ids:
  if qid in active_index:phrases[p].add(active_index[qid])
docs=defaultdict(dict)
first=defaultdict(list)
for p in phrases:first[p.split()[0]].append(p)
found=defaultdict(list)
for j,a in unique():
 t=' '+normalize(a['title'])+' '
 s=t+normalize((a['content'] or '')[:7500])+' '
 for w in set(s.split())&first.keys():
  for p in first[w]:
   if ' '+p+' ' in s:found[p].append((j,' '+p+' ' in t))
for p,matches in found.items():
 for j,head in matches:
  if len(matches)>9 and not head:continue
  if len(matches)>22 and p not in ['wimbledon','typhoon']:continue
  docs[j][p]=phrases[p]
for j,d in sorted(docs.items()):
 if len(sys.argv)>1 and j in set(map(int,sys.argv[1:])):continue
 print(j,','.join(str(i) for i in sorted(set.union(*d.values()))),'/'.join(d),art[j]['title'][:115])
