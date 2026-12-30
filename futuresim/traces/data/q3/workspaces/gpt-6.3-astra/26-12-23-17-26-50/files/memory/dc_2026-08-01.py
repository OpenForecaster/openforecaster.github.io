"""ATP/WTA DC from Canal Tenis 73d #2, 74 #2 and completed matches in 74 #1 and 73d #1.
Add new results to won. Strengths on approximate hard-court Elo scale."""
import numpy as np
from pathlib import Path
import runpy
pre=runpy.run_path(str(Path(__file__).with_name('dc_2026-07-25.py')))
m=pre['men'].copy()
m.update({'Taylor Fritz':2073,'Lorenzo Musetti':1972,'Tabilo':1869,'Giron':1889,'Hewitt':1699,'T Svajda':1824,'Z Svajda':1872,'McDonald':1843,'Vukic':1860,'Martin':1790,'Damm':1851})
w=pre['women'].copy()
w.update({'Leylah Fernandez':1974,'Emma Navarro':1960,'Sramkova':1821,'Kasatkina':1889,'Pareja':1740,'P Kudermetova':1839})
men=['Alex de Minaur','Tsitsipas','Giron','Hewitt','Nakashima','Etcheverry','T Svajda','Jakub Mensik',
 'Taylor Fritz','Bergs','Majchrzak','Tommy Paul','Michelsen','McDonald','Mannarino','Learner Tien',
 'Arthur Fils','Jodar','Nishikori','Shang','Vukic','Z Svajda','Arnaldi','Lorenzo Musetti',
 'Frances Tiafoe','Atmane','Tabilo','Griekspoor','Humbert','Martin','Damm','Ben Shelton']
women=['Jessica Pegula','bye','Magdalena Frech','Ann Li','Janice Tjen','Sramkova','Kasatkina','Anna Kalinskaya',
 'Diana Shnaider','bye','Anastasia Potapova','Venus Williams','Pareja','Wang Xinyu','Liudmila Samsonova','Madison Keys',
 'Emma Navarro','Sofia Kenin','Elisabetta Cocciaretto','Clara Tauson','Ashlyn Krueger','Katie Boulter','bye','Naomi Osaka',
 'Leylah Fernandez','Magda Linette','Alexandra Eala','Zheng Qinwen','Cristina Bucsa','P Kudermetova','bye','Elina Svitolina']
won={0:{'Taylor Fritz','Lorenzo Musetti','Tabilo','Emma Navarro','Elisabetta Cocciaretto','Leylah Fernandez'}}
# July 28 updates. Search 73p, 73s, 73x, 74, 74w, 74m, local 1110.
won[0].update({'Atmane','Hewitt','Jodar','Mannarino','Nishikori','Vukic','Humbert','Michelsen','Nakashima','Majchrzak',
 'Liudmila Samsonova','Janice Tjen','Ashlyn Krueger','Anna Kalinskaya','Wang Xinyu','Alexandra Eala','P Kudermetova'})
m.update({'Hewitt':1762,'Majchrzak':1901,'Jodar':1921,'Nishikori':1750,'Mannarino':1875,
 'Nakashima':1935,'Humbert':1943,'Atmane':1905,'Michelsen':1917})
w.update({'Alexandra Eala':1934,'Liudmila Samsonova':1985,'Anna Kalinskaya':1959,
 'Ashlyn Krueger':1867,'P Kudermetova':1852,'Janice Tjen':1893})
# July 29. Washington Times (73), OA Sport (73), FLM (74), Tenis News (73s).
won[0].update({'Alex de Minaur','Jakub Mensik','Ben Shelton','Magdalena Frech','Anastasia Potapova'})
won[1]={'Taylor Fritz','Lorenzo Musetti','Alexandra Eala','Liudmila Samsonova'}
m.update({'Taylor Fritz':2077,'Alex de Minaur':2048,'Ben Shelton':2084,'Lorenzo Musetti':1969})
w.update({'Alexandra Eala':1952,'Liudmila Samsonova':1996})
# July 30. ATP/DC, FLM, LiveTennis, WTA (73,74,73r,74k).
won[1].update({'Jodar','Michelsen','Alex de Minaur','Nakashima','Naomi Osaka','Elisabetta Cocciaretto','Jessica Pegula','Anna Kalinskaya'})
m.update({'Jodar':1944,'Michelsen':1925,'Alex de Minaur':2061,'Nakashima':1944})
w.update({'Anna Kalinskaya':1954,'Naomi Osaka':2078,'Jessica Pegula':2101,'Elisabetta Cocciaretto':1872})
# July 31. Washington Times (73 #2), Tennis Open (73 #3), WTA, AS.
won[1].update({'Tabilo','Ben Shelton','Elina Svitolina','Diana Shnaider'})
won[2]={'Nakashima','Taylor Fritz','Jessica Pegula','Diana Shnaider','Naomi Osaka'}
# Allow for a recurrence of leg tightness after treatment and a long match for Fritz.
m.update({'Taylor Fritz':2023,'Nakashima':1971,'Tabilo':1896,'Jodar':1960,'Ben Shelton':2080})
w.update({'Jessica Pegula':2106,'Naomi Osaka':2070,'Diana Shnaider':1990,'Elina Svitolina':2028})
# Aug 1. FLM (73), WTA (74), ATP market prices (73n #1-2, 73o #2,5).
won[2].update({'Jodar','Tabilo','Alexandra Eala'})
won[3]={'Jessica Pegula','Alexandra Eala'}
# Regress ratings toward implied semi odds. Fritz still has some fitness risk.
m.update({'Taylor Fritz':2050,'Nakashima':1971,'Jodar':2024,'Tabilo':1909})
w.update({'Jessica Pegula':2110,'Alexandra Eala':1996,'Naomi Osaka':2056})
def compute(draw,ratings,scale):
 table=[{x:1} for x in draw]
 for rd in range(5):
  next_round=[]
  for a,b in zip(table[::2],table[1::2]):
   match={}
   for i,x in a.items():
    for j,y in b.items():
     diff=ratings[i]-ratings[j]-(40 if (i,j)==('Alex de Minaur','Tsitsipas') else 0)
     p=1/(1+10**(-diff/scale))
     if i in won.get(rd,set()):p=1
     if j in won.get(rd,set()):p=0
     for k,v in [(i,p),(j,1-p)]:
      if x*y*v>0:match[k]=match.get(k,0)+x*y*v
   next_round.append(match)
  table=next_round
 assert np.isclose(sum(table[0].values()),1.)
 return table[0]
if __name__=='__main__':
 for draw,r in [(men,m),(women,w)]:
  results=[compute(draw,r,s) for s in (385,420,455)]
  mean={k:round(sum(x[k] for x in results)/3,4) for k in results[0]}
  print(sorted(mean.items(),key=lambda x:-x[1])[:10])
