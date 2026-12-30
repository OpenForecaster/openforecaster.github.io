import json,re,sys
day=sys.argv[1]
pat=re.compile(r'\b(?:orbit(?:al)?|Space Force|overhead (?:weapon|satellite)s?|space.?based|Golden Dome|space warfare|Space Command|space weapon|Artemis|counterspace|satellite weapon|space security|anti.satellite|space capabilities|orbital strike|space operati\w+|UNGA|UN General Assembly|joint appeal|2029 (?:World|Champions)|nationally led|aid delivery|Cruz Azul|Emmy|Widow.s Bay|Seehorn|Pantoja|flyweight|UFC 331|Tsarukyan|Mbapp[eé]|Qatar classic|Mine[rs]+ in (?:custody|detention)|civil defence corps|NSCDC|Niger State|intercept.orbit|Asian Games (?:squad|selection|roster|trials|team|contingent)|Atl[eé]ti(?:co)? Madrid|Madrid derby|Madrileno|GDP.{0,65}Iran|[Ii]ran.{0,45}GDP|Orfi|nominee (?:for|at) (?:lead|outstanding)|javelin|Nagoya|Asian (?:Games|record).{0,55}(?:sprint|swim|badminton|football|basketball)|Sindhu|Hank[oó]|immunity.{0,50}(?:Fidesz|Hungary)|Lift.{0,24}immunity|Ohashi|br(?:ea)?ststroke|Pike|Azerbaijan Grand Prix|election in Berlin|Nations League|Royal Moroccan Football|Iberian bid|Copenhagen half|China.s Olympic|championships in Copenhagen|Copenhagen.{0,35}run|Boonson|Ngetich|death row|2027(?: ODI| ICC)? World Cup|Nairobi.{0,65}host|host.{0,65}Nairobi)\b',re.I)
a=list(map(json.loads,open('articles/'+day.replace('-','/')+'/articles.jsonl')))
for i,b in enumerate(a):
 if (b['date_publish'] or day)>day:continue
 t=str(b['title'])+' '+str(b['content'])
 m=pat.findall(t)
 if m:print(i,','.join(set(m))[:55],str(b['title'])[:94])
