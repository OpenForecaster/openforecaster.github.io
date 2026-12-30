"""Small update to July 19 probabilities from evidence of McLaren upgrades at Hungary.
Assume part of this weekend's advantage is track-specific. For Zandvoort, place
more weight on similar aero demands. The residual covers Piastri and all others.
Use the team's performance in the race to update again before the summer break."""
import json, csv
from pathlib import Path
day=Path(__file__).parent
mk={i:json.loads(x['my_prediction']) for i,x in enumerate(csv.DictReader(open('market.csv'))) if x['is_resolved']=='False'}
# Estimated likelihood the improvement also applies elsewhere, and transferred win share
# for a similar track vs circuits which put relatively more emphasis on top speed.
for i,share,norris_old in [(149,.064,.061),(117,.035,.053),(147,.028,.052),(182,.019,.043)]:
    old=mk[i]
    new={}
    for name,p in old.items():
        transfer={'George Russell':.39,'Kimi Antonelli':.31,'Lewis Hamilton':.025,'Charles Leclerc':.005,'Max Verstappen':.16}[name]
        new[name]=round(p-share*transfer,3)
    new['Lando Norris']=round(norris_old+.64*share,3)
    print(i,dict(sorted(new.items(),key=lambda z:-z[1])),'residual',round(1-sum(new.values()),3))
