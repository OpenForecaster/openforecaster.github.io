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
