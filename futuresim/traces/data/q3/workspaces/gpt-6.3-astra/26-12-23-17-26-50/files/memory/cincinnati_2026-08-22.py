"""ATP and WTA Cincinnati 2026 draws as of August 22.
Aug 22 sources 148 #1–4, 146 #1, 148b #1–5, 146b #1,5, local 283.
Aug 21 sources 148 #1–5, 146 #1–4, 195 #2, local 331,352.
Aug 20 sources 148 #1,#2,#5, 148b #1–3, 146 #1,#5, 146b #2–5, 146c #1–5, local 163,357,522.
Aug 19 sources 148 #1–5, 148b #1,#5, 146 #1–2,#5, 146b #1,#3–5, local 206,516,838.
Aug 18 sources 148 #1–5, 146 #1–5, 146s #1, local 195,345. Both conditional questions settled.
Aug 17 sources 148s #1, 148r #1, 148 #4,5, 146 #1,3,4, 146s #4, 146r #1,2,4, 123 #1–4, local 174.
Aug 16 sources 148 #1,2,4, 123 #1–3, 123n #3, 146 #1–2 and 146s #1–5, local 285.
Aug 15 sources 148 #1,5, 148s #1, 123n, 123m, 146 #2–4 and local 354,647.
Aug 14 sources 109 #1–3, 148 #2, 146 #1, 123r #1, local 456, 913.
Initial draw sources refer to Aug 12. Aug 13 sources 109, 109b, 148, 146 and local articles 770,756,940,176,841.
ATP via 109 #1,2 and 148 #4. WTA via 146d #1,2 and 146 #1.
Hard-court ratings are estimates. Q slots are pending qualifiers.
Round numbers from first round (1) through final (7).
"""
import numpy as np
from pathlib import Path
import runpy
mem=Path(__file__).parent
atp=runpy.run_path(str(mem/'cincinnati_2026-08-09.py'))['players'].copy()
wta=runpy.run_path(str(mem/'toronto_2026-08-11.py'))['ratings'].copy()
# One row per three-player section. Seeds receive first-round byes.
men="""Alexander Zverev|Cameron Norrie|Dino Prizmic:1845
Tomas Etcheverry|Marton Fucsovics:1818|Terence Atmane:1880
Tommy Paul|Corentin Moutet:1866|Hubert Hurkacz:1921
Valentin Vacherot|Q1:1825|Adolfo Daniel Vallejo:1778
Rafael Jodar|Denis Shapovalov:1904|Adrian Mannarino:1823
Alejandro Tabilo|Roman Andres Burruchaga:1777|Jan-Lennard Struff:1830
Alexander Blockx:1909|Mariano Navone:1783|Raphael Collignon:1852
Flavio Cobolli|Camilo Ugo Carabelli:1764|Miomir Kecmanovic:1863
Novak Djokovic|Thiago Agustin Tirante:1886|Jan Choinski:1784
Matteo Arnaldi:1882|Martin Landaluce:1856|Jack Draper:1963
Luciano Darderi|Rinky Hijikata:1834|Gael Monfils:1793
Jakub Mensik|Zachary Svajda:1884|Mattia Bellucci:1842
Jiri Lehecka|Q2:1825|Matteo Berrettini:1928
Arthur Fils|Yannick Hanfmann:1785|Q3:1825
Arthur Fery:1889|Q4:1825|James Duckworth:1796
Alex de Minaur|Vit Kopriva:1779|Q5:1825
Taylor Fritz|Alex Michelsen:1923|Jesper de Jong:1803
Zizou Bergs|Daniel Merida:1870|Marin Cilic:1857
Joao Fonseca|Botic van de Zandschulp:1848|Tallon Griekspoor
Casper Ruud|Q6:1825|Kamil Majchrzak:1861
Andrey Rublev|Tomas Machac:1944|Pablo Carreno Busta:1835
Francisco Cerundolo|Nuno Borges:1878|Thanasi Kokkinakis:1856
Brandon Nakashima|Aleksandar Kovacevic:1825|Karen Khachanov
Daniil Medvedev|Hamad Medjedovic:1896|Q7:1825
Ben Shelton|Q8:1825|Jenson Brooksby:1880
Ignacio Buse|Adam Walton:1828|Q9:1825
Ugo Humbert|Fabian Marozsan:1862|Q10:1825
Lorenzo Musetti|Q11:1825|Daniel Altmaier:1797
Learner Tien|Sebastian Baez:1810|Grigor Dimitrov:1895
Frances Tiafoe|Juncheng Shang:1830|Lorenzo Sonego:1830
Arthur Rinderknech|Q12:1825|Juan Manuel Cerundolo:1776
Felix Auger-Aliassime|Valentin Royer:1810|Stefanos Tsitsipas:1904"""
women="""Aryna Sabalenka|Q1:1815|Talia Gibson
Donna Vekic|Wang Xinyu|Q2:1815
Barbora Krejcikova|Sara Bejlek|Karolina Pliskova
Ekaterina Alexandrova|Q3:1815|Q4:1815
Naomi Osaka|Jessica Bouzas Maneiro|Anna Bondar
Madison Keys|Daria Snigur:1830|Yuliia Starodubtseva
Leylah Fernandez|Maria Timofeeva:1801|Katerina Siniakova
Elina Svitolina|Q5:1815|Tereza Valentova
Coco Gauff|Yulia Putintseva|Liudmila Samsonova
Ann Li|Shuai Zhang|Q6:1815
Marie Bouzkova|Elisabetta Cocciaretto|Q7:1815
Iva Jovic|Maya Joint|Tamara Korpatsch
Marta Kostyuk|Sofia Kenin:1821|Q8:1815
Anastasia Potapova|Sloane Stephens|Q9:1815
Janice Tjen|Alycia Parks|Viktorija Golubic
Mirra Andreeva|Elvina Kalieva:1705|Oleksandra Oliynykova
Linda Noskova|Katie Boulter|Katie Volynets:1810
Clara Tauson|Peyton Stearns|Q10:1815
Alexandra Eala|Elena-Gabriela Ruse|Magda Linette
Amanda Anisimova|Daria Kasatkina|Zeynep Sonmez
Sorana Cirstea|Nikola Bartunkova|Q11:1815
Anna Kalinskaya|Caty McNally|McCartney Kessler
Emma Navarro|Darja Vidmanova:1807|Anhelina Kalinina
Jessica Pegula|Simona Waltert:1805|Petra Marcinko:1816
Iga Swiatek|Q12:1815|Venus Williams
Maria Sakkari|Kamilla Rakhimova|Kimberly Birrell
Elise Mertens|Diane Parry|Caroline Dolehide:1819
Belinda Bencic|Ashlyn Krueger:1860|Lois Boisson
Diana Shnaider|Tatjana Maria|Dayana Yastremska:1870
Maja Chwalinska|Cristina Bucsa|Panna Udvardy
Jelena Ostapenko|Antonia Ruzic|Magdalena Frech
Elena Rybakina|Taylor Townsend|Camila Osorio"""
atp.update({'Novak Djokovic':2143,'Alexander Zverev':2161,'Ben Shelton':2127,
 'Learner Tien':2015,'Brandon Nakashima':1992,'Rafael Jodar':2024,
 'Frances Tiafoe':1935,'Felix Auger-Aliassime':2040,'Karen Khachanov':1930,
 'Taylor Fritz':2097,'Daniil Medvedev':2098})
wta.update({'Aryna Sabalenka':2201,'Iga Swiatek':2154,'Coco Gauff':2138,
 'Elena Rybakina':2140,'Elina Svitolina':2058,'Jessica Pegula':2087,
 'Belinda Bencic':1995,'Naomi Osaka':2101,'Linda Noskova':2062})
def parse(lines,ratings):
 def names(line):
  for part in line.split('|'):
   name,_,r=part.partition(':')
   if r: ratings[name]=int(r)
   assert name in ratings,name
   yield name
 rows=[tuple(names(line)) for line in lines.splitlines()]
 assert len(rows)==32 and all(len(row)==3 for row in rows)
 assert len(set(sum(rows,())))==96
 return rows
atm=parse(men,atp)
wtm=parse(women,wta)
D='Novak Djokovic'
M='Daniil Medvedev'
won_m={1:{'Thiago Agustin Tirante','Martin Landaluce','Cameron Norrie'}}
atp.update({'Ben Shelton':2134,'Brandon Nakashima':2004,'Learner Tien':2006,'Rafael Jodar':2012,'Martin Landaluce':1871})
won_m[1].update({'Terence Atmane','Hubert Hurkacz','Denis Shapovalov','Jan-Lennard Struff',
 'Mariano Navone','Miomir Kecmanovic','Rinky Hijikata','Mattia Bellucci'})
atp.update({'Ben Shelton':2148,'Brandon Nakashima':2002})
atm[24]=('Ben Shelton','Jaime Faria','Jenson Brooksby')
atp['Jaime Faria']=1823
won_w={1:{'Katie Boulter','Elena-Gabriela Ruse','Zeynep Sonmez','Anhelina Kalinina','Simona Waltert',
 'Kamilla Rakhimova','Diane Parry','Lois Boisson','Tatjana Maria','Cristina Bucsa','Magdalena Frech','Taylor Townsend'}}
for i,(nm,rate) in enumerate([('Lilli Tagger',1858),('Hanne Vandewinkel',1805),('Mananchaya Sawangkaew',1789),
 ('Anna Blinkova',1830),('Mary Stoiana',1803),('Kayla Day',1780),('Lucrezia Stefanini',1770),('Eva Lys',1872),
 ('Sinja Kraus',1785),('Harriet Dart',1790),('Alina Charaeva',1775),('Emiliana Arango',1810)],1):
 wtm=[tuple(nm if p=='Q'+str(i) else p for p in row) for row in wtm]
 wta[nm]=rate
wtm[6]=('Leylah Fernandez','Maria Timofeeva','Wang Xiyu')
wta['Wang Xiyu']=1825
# All round-one winners and confirmed second-round wins as of Saturday.
for index,winner,rate in [(15,'Quentin Halys',1869),(19,"Christopher O'Connell",1848),
 (23,'Marco Trungelliti',1818),(26,'Michael Zheng',1876)]:
 atm[index]=tuple(winner if n.startswith('Q') else n for n in atm[index])
 atp[winner]=rate
won_m[1].update({'Adolfo Daniel Vallejo','Matteo Berrettini','Yannick Hanfmann','James Duckworth',
 'Quentin Halys','Alex Michelsen','Daniel Merida','Botic van de Zandschulp',"Christopher O'Connell",
 'Pablo Carreno Busta','Nuno Borges','Aleksandar Kovacevic','Marco Trungelliti','Jaime Faria','Adam Walton',
 'Michael Zheng','Daniel Altmaier','Sebastian Baez','Lorenzo Sonego','Juan Manuel Cerundolo','Stefanos Tsitsipas'})
won_m[2]={'Adolfo Daniel Vallejo','Alexander Blockx','Flavio Cobolli','Thiago Agustin Tirante','Martin Landaluce'}
atp.update({'Aleksandar Kovacevic':1851,'Thiago Agustin Tirante':1913,'Martin Landaluce':1888,'Adolfo Daniel Vallejo':1828})
wtm[4]=('Katerina Siniakova',*wtm[4][1:])
wta.update({'Katerina Siniakova':1928,'Iga Swiatek':2186,'Elena Rybakina':2143,'Coco Gauff':2120,'Jessica Pegula':2094})
won_w[1].update({'Talia Gibson','Wang Xinyu','Sara Bejlek','Anna Blinkova','Jessica Bouzas Maneiro',
 'Daria Snigur','Wang Xiyu','Tereza Valentova','Liudmila Samsonova','Shuai Zhang','Lucrezia Stefanini',
 'Tamara Korpatsch','Sofia Kenin','Sloane Stephens','Viktorija Golubic','Oleksandra Oliynykova',
 'Peyton Stearns','Nikola Bartunkova','Caty McNally','Emiliana Arango'})
won_w[2]={'Alexandra Eala','Amanda Anisimova','Maja Chwalinska','Diana Shnaider','Magdalena Frech',
 'Jessica Pegula','Linda Noskova','Anna Kalinskaya','Sorana Cirstea'}
# Complete ATP Saturday results. Sunday still partial at snapshot time.
won_m[2].update({'Alexander Zverev','Terence Atmane','Tommy Paul','Rafael Jodar','Alejandro Tabilo',
 'Rinky Hijikata','Jakub Mensik','Jiri Lehecka','Arthur Fils','Arthur Fery','Alex de Minaur',
 "Christopher O'Connell",'Daniil Medvedev','Michael Zheng','Joao Fonseca','Andrey Rublev','Brandon Nakashima'})
won_w[2].update({'Maria Sakkari','Aryna Sabalenka','Iga Swiatek','Elena Rybakina','Mirra Andreeva',
 'Ann Li','Madison Keys','Marie Bouzkova','Sara Bejlek','Janice Tjen','Wang Xinyu'})
atp.update({'Alexander Zverev':2151,'Alex de Minaur':atp['Alex de Minaur']-5,'Terence Atmane':1896,
 'Rafael Jodar':2005,'Brandon Nakashima':2015,'Michael Zheng':1904,'Daniil Medvedev':2090})
wta.update({'Iga Swiatek':2192,'Elena Rybakina':2149,'Mirra Andreeva':wta['Mirra Andreeva']+12,
 'Aryna Sabalenka':2195})
# All second round matches and confirmed R3 results at Monday snapshot.
won_m[2].update({'Taylor Fritz','Daniel Merida','Nuno Borges','Jaime Faria','Adam Walton',
 'Lorenzo Musetti','Learner Tien','Frances Tiafoe','Juan Manuel Cerundolo','Felix Auger-Aliassime'})
won_m[3]={'Flavio Cobolli','Thiago Agustin Tirante'}
won_w[2].update({'Ekaterina Alexandrova','Katerina Siniakova','Wang Xiyu','Elina Svitolina',
 'Coco Gauff','Iva Jovic','Marta Kostyuk','Sloane Stephens','Clara Tauson','Emma Navarro','Diane Parry','Lois Boisson'})
won_w[3]={'Iga Swiatek','Diane Parry','Elena Rybakina'}
atp.update({'Felix Auger-Aliassime':2072,'Learner Tien':2022,'Daniel Merida':1901,'Jaime Faria':1871,
 'Taylor Fritz':2104,'Brandon Nakashima':2039,'Nuno Borges':1908,'Frances Tiafoe':1955,
 'Thiago Agustin Tirante':1927,'Lorenzo Musetti':1969})
wta.update({'Coco Gauff':2124,'Diane Parry':1892,'Wang Xiyu':1851,'Sloane Stephens':1821,
 'Elina Svitolina':2049,'Iga Swiatek':2196,'Elena Rybakina':2148,'Marta Kostyuk':2037})
# Through Tuesday afternoon. Xiyu Wang won by walkover, Xinyu Wang vs Sabalenka pending.
won_m[3].update({'Alexander Zverev','Tommy Paul','Rafael Jodar','Jakub Mensik','Arthur Fils','Alex de Minaur',
 'Taylor Fritz',"Christopher O'Connell",'Nuno Borges','Brandon Nakashima','Lorenzo Musetti'})
won_w[3].update({'Madison Keys','Wang Xiyu','Coco Gauff','Marta Kostyuk','Mirra Andreeva',
 'Linda Noskova','Amanda Anisimova','Sorana Cirstea','Jessica Pegula','Diana Shnaider'})
atp.update({'Alexander Zverev':2144,'Tommy Paul':1990,'Rafael Jodar':2036,'Arthur Fils':2017,
 'Alex de Minaur':2051,'Taylor Fritz':2111,'Nuno Borges':1932,'Brandon Nakashima':2057,
 'Lorenzo Musetti':1986,'Jakub Mensik':1973})
wta.update({'Coco Gauff':2134,'Jessica Pegula':2107,'Madison Keys':2059,'Linda Noskova':2071,
 'Marta Kostyuk':2034,'Mirra Andreeva':2089,'Sorana Cirstea':1973})
# All R3 and the R4 scores in the Wednesday snapshot.
won_m[3].update({'Frances Tiafoe','Felix Auger-Aliassime','Jaime Faria'})
won_w[3].update({'Aryna Sabalenka','Sara Bejlek','Marie Bouzkova'})
won_m[4]={'Tommy Paul','Flavio Cobolli','Thiago Agustin Tirante','Arthur Fils'}
won_w[4]={'Iga Swiatek','Elena Rybakina','Jessica Pegula','Marta Kostyuk','Amanda Anisimova'}
atp.update({'Frances Tiafoe':1972,'Felix Auger-Aliassime':2081,'Tommy Paul':2026,'Flavio Cobolli':1986,
 'Thiago Agustin Tirante':1955,'Arthur Fils':2068,'Jaime Faria':1881})
wta.update({'Aryna Sabalenka':2201,'Iga Swiatek':2199,'Elena Rybakina':2156,'Jessica Pegula':2101,
 'Marta Kostyuk':2070,'Amanda Anisimova':2103,'Sara Bejlek':1940,'Marie Bouzkova':1961})
# All R4 and the QF scores as of Thursday.
won_m[4].update({'Taylor Fritz','Brandon Nakashima','Lorenzo Musetti','Frances Tiafoe'})
won_w[4].update({'Coco Gauff','Madison Keys','Sara Bejlek'})
won_m[5]={'Flavio Cobolli'}
won_w[5]={'Jessica Pegula'}
atp.update({'Frances Tiafoe':2015,'Lorenzo Musetti':1999,'Flavio Cobolli':2012,
 'Taylor Fritz':2117,'Brandon Nakashima':2052})
wta.update({'Coco Gauff':2148,'Madison Keys':2069,'Sara Bejlek':1985,'Jessica Pegula':2109})
# Six quarterfinal winners known as of Friday. One match pending in each draw.
won_m[5].update({'Arthur Fils','Brandon Nakashima'})
won_w[5].update({'Iga Swiatek','Sara Bejlek'})
atp.update({'Arthur Fils':2097,'Brandon Nakashima':2079})
wta.update({'Iga Swiatek':2206,'Sara Bejlek':2019})
# All eight QFs, then both afternoon semifinals known on Saturday.
won_m[5].add('Frances Tiafoe')
won_w[5].add('Coco Gauff')
won_m[6]={'Arthur Fils'}
won_w[6]={'Jessica Pegula'}
# Fils very short SF, three consecutive dominant victories. Pegula nearly three hours vs Swiatek.
atp.update({'Frances Tiafoe':2044,'Arthur Fils':2148})
wta.update({'Coco Gauff':2164,'Jessica Pegula':2147})
for rows,won in [(atm,won_m),(wtm,won_w)]:
 assert len(won[5])==4 and won[6]<=won[5]
 assert all(len((set(sum(rows[i:i+16],())))&won[6])<=1 for i in range(0,32,16))
 assert len(won[4])==8 and won[5]<=won[4]
 assert all(len((set(sum(rows[i:i+8],())))&won[5])<=1 for i in range(0,32,8))
 assert len(won[3])==16 and won[4]<=won[3]
 assert all(len((set(sum(rows[i:i+4],())))&won[4])<=1 for i in range(0,32,4))
 assert len(won[2])==32 and won[3]<=won[2]
 assert all(len((set(rows[i])|set(rows[i+1]))&won[3])<=1 for i in range(0,32,2))
 assert len(won[1])==32 and won[1].issubset(set(sum(rows,())))
 assert all(len(set(row)&won[1])==1 for row in rows)
 assert all(len(set(row)&won[2])<=1 for row in rows)
 assert won[2].issubset(won[1]|{s for s,i,j in rows})
# Blend posted semifinals prices and recent form. Nakashima -130 Tiafoe +100, but 1-7 H2H,
# Bejlek +303 DraftKings and 3.1 elsewhere. Enter both draw orders explicitly.
prices={('Brandon Nakashima','Frances Tiafoe'):.514,('Coco Gauff','Sara Bejlek'):.741}
prices.update({(b,a):1-p for (a,b),p in prices.items()})
def solve(rows,ratings,scale,won):
 def play(a,b,r):
  z={}
  for i,p in a.items():
   for j,q in b.items():
    u=1/(1+10**((ratings[j]-ratings[i])/scale))
    if (i,j) in prices:u=prices[i,j]
    if i in won.get(r,set()):u=1
    if j in won.get(r,set()):u=0
    for name,mass in ((i,u),(j,1-u)):
     if mass*p*q:z[name]=z.get(name,0)+p*q*mass
  assert abs(sum(z.values())-1)<1e-8
  return z
 field=[play({s:1},play({i:1},{j:1},1),2) for s,i,j in rows]
 fields={2:field}
 for rd in range(3,8):
  field=[play(a,b,rd) for a,b in zip(field[::2],field[1::2])]
  fields[rd]=field
 assert len(field)==1
 return field[0],fields
def show(d,n=10):
 print([(k,round(v,4)) for k,v in sorted(d.items(),key=lambda x:-x[1])[:n]])
def avg(dicts):
 return {k:sum(d.get(k,0) for d in dicts)/len(dicts) for k in set().union(*dicts)}
if __name__=='__main__':
 for rows,ratings,won in [(atm,atp,won_m),(wtm,wta,won_w)]:
  print(len(won[6]),'SF winners')
  forecasts=[solve(rows,ratings,s,won) for s in (385,410,440)]
  print('Still open', [list(z) for z in forecasts[1][1][6] if len(z)>1])
  show(avg([b[0] for b in forecasts]),13)
