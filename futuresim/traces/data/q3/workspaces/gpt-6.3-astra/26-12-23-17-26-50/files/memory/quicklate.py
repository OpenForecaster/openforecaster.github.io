import json,re,sys
from pathlib import Path
day=sys.argv[1]
topics={
'235':'[Tt]uchel|[Ww]embley|[Ll]uis de la [Ff]uente|[Nn]ations [Ll]eague.{0,90}[Ss]pain|[Ss]pain.{0,50}[Ee]ngland',
'236':'[Aa]ntonelli|[Gg]eorge [Rr]ussell|[Aa]zerbaijan [Gg]rand [Pp]rix|[Bb]aku.{0,50}(?:F1|pole|race|[Qq]ualifying)',
'237':r'(?:2027|(?:last|final|ODI) World Cup).{0,95}(?:Kohli|Rohit|Jadeja|Bumrah|Shami|Rahul|India[’\x27]s.{0,15}cricket)|(?:Kohli|Rohit|Jadeja|Bumrah|Shami|Rahul).{0,85}(?:2027|(?:last|final|ODI) World Cup)',
'238':r'DOSB|[Rr]hine.{0,4}[Rr]uhr|[Pp]referred (?:bid|candidate).{0,30}[Oo]lympic|[Gg]erman.{0,55}[Oo]lympic bid|[Mm]unich.{0,33}[Oo]lympi',
'239':r'[Pp]uyo|[Pp]aritosh|Kurihara|(?:Dong[ -]?[sS]hin|[Kk]ang).{0,22}(?:[Pp]uzzle|esports|[Kk]ang)',
'240':r'[Dd]ebrecen|[Ii]srael.{0,60}(?:Ireland|Republic|football|Dublin)|(?:[Ii]reland|[Ii]rish team|[Kk]night).{0,60}Israel|Abu [Ff]ar|Hallgr.msson',
'241':r'Sindhu(?!shree)|Chiu Pin|[Cc]hen [Yy]u[ -]?[Ff]ei|[Ww]omen.s singles.{0,30}(?:badminton|Round of (?:16|32))|shuttlers?.{0,110}(?:[Qq]uarter|[Ss]ept)|badminton.{0,170}(?:Sept|[Ff]inal|[Rr]ound of)',
'242':r'[Aa]nahat|Sivasang|[Ss]atomi|[Ss]quash (?:player|quarter|gold|semi.?final|singles)|[Kk]hanna.{0,35}[Ss]quash|[Aa]ira [Aa]zman|[Ss]in [Yy]uk|[Ww]atanabe.{0,50}semi',
'243':r'Abhay Singh|Eain Yow|[Nn]oor [Zz]aman|[Aa]shab [Ii]rfan|[Ii]rfan [Mm]uhammad|[Cc]hotrani|Tsukue|[Qq]amar [Zz]aman|[Ss]quash.{0,45}[Pp]akistan',
'244':r'[Rr]amallah|[Dd]iplomatic status|[Rr]epresentative [Oo]ffice|(?:retaliat\w*|sanctions?|[Tt]rade ban|[Ii]mport ban).{0,75}(?:[Ss]ettlements|West Bank|Israel)|(?:Dutch|[Ii]srael|Netherlands).{0,80}(?:[Rr]evoke|visa[s ]|sanction.{0,10}trade|[Dd]iplomatic mission|[Tt]rade ban|accreditation|[Ss]ettlement goods)',
'245':r'(?:[Oo]penAI|[Cc]hat[Gg][Pp][Tt]).{0,160}(?:lawsuit|[Ff]lorida|[Ss]afety|[Jj]udge|court|shoot|[Aa]ttorney [Gg]eneral|[Hh]alt)|(?:[Aa]ttorney [Gg]eneral|lawsuit|Florida|[Ss]afeguard|[Hh]alt|[Jj]udge|lawsuit|[Ii]njunction).{0,145}(?:ChatGPT|OpenAI)',
'246':r'[Rr]umesh|[Pp]athirage|Rohit Yadav|Arshad Nadeem|Yashvir Singh|[Jj]avelin.{0,45}(?:gold|champion|Sri Lank|Pakist|qualif|[Ff]inal)|[Mm]en.s javelin',
'247':r'([Ff]rance|[Bb]elgium|[Ii]taly|[Tt]urkey).{0,70}(?:[Nn]ations [Ll]eague|UEFA|[Ff]rench squad|Zidane|[Cc]oach|kickoff)|Mbapp|De Bruyne|Belgium.{0,20}(?:[Ii]taly|[Ff]rance)|France.{0,20}Belgium|[Mm]ancini',
'248':r'Fernando Alonso|[Ll]ance [Ss]troll|Esteban Ocon|[Aa]ston [Mm]artin.{0,55}(?:F1|2027|seat|drive|[Ff]ormula)',
'249':r'Lekjaa|Lekk?ja[aâ]|[Ee]l [Mm]ansouri|[Mm]orocc.{0,120}(?:[Vv]ote|elect|[Pp]arliament|king|[Pp]rime Minister|coalition)|(?:PAM|[Ff]ouzi|[Pp]rime [Mm]inister|[Hh]ead of [Gg]overnment|[Ee]lections?).{0,80}[Mm]orocc',
'250':r'Christa [A-Za-z ]{0,9}Pike|Slemmer|Tennessee.{0,110}(?:clemency|execution|death row|lethal injection)|(?:[Ss]tay of execution|[Dd]eath row).{0,80}(?:[Pp]ike|[Tt]ennessee)',
'251':r"(?:Vietnam|Viet Nam).{0,90}(?:[Ss]outh Korea|S. Korea|Japan|[Qq]uarter|[Ss]emi|[Gg]oal|soccer|U.?23)|(?:[Mm]en.s football|[Qq]uarterfinal|[Ss]emifinal|[Kk]orea|soccer|Thailand|[Cc]hina|[Nn]agoya|U.?23|[Ff]ootball).{0,80}(?:[Vv]ietnam|[Mm]en.s football|men.s soccer)|(?:Asian Games|Nagoya|[Ff]ootball).{0,45}Thailand|[Ss]hin [Mm]in-ha|[Ff]ootball.{0,60}[Qq]uarterfinals|Mizuho Park Rugby|Taegeuk Warriors|[Uu][- ]?23.{0,50}[Cc]hina",
}
def run(data):
 rx={k:re.compile(v,flags=re.I) for k,v in topics.items()}
 for n,patterns in rx.items():
  seen=set()
  for i,t in data:
   m=patterns.search(t)
   if m is None:continue
   s=t[max(0,m.start()-63):m.end()+115]
   if s[:90] in seen:continue
   print(n,i,s)
   seen.add(s[:90])
data=[]
for i,l in enumerate(open('articles/'+day.replace('-','/')+'/articles.jsonl')):
 r=json.loads(l)
 if r['date_publish']>day:continue
 data.append((i,' '.join(((r['title'] or '')+' '+(r['content'] or '')).split())))
run(data)
