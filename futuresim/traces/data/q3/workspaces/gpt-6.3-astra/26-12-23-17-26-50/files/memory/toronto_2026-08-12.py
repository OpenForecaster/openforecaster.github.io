"""Women's Toronto draw July 31 per LiveTennis.it (105d #5), WTA, and event site.
Each seed has a bye and faces the winner of the two named opponents. Ratings are estimates
on a hard-court Elo scale, informed by the DC ratings and recent form. Aug 12. 105 #1,3-5. Rybakina beat Osaka. Semis delayed by rain.
"""
import numpy as np
rows=[
 ('Aryna Sabalenka',2195,'Q1',1810,'Cristina Bucsa',1865),
 ('Jelena Ostapenko',1939,'Yulia Putintseva',1854,'Shuai Zhang',1812),
 ('Maja Chwalinska',1858,'Talia Gibson',1891,'Elisabetta Cocciaretto',1872),
 ('Ekaterina Alexandrova',1981,'Q2',1810,'Camila Osorio',1801),
 ('Elina Svitolina',2028,'Jessica Bouzas Maneiro',1826,'Ariana Arseneault',1590),
 ('Anastasia Potapova',1928,'Elena-Gabriela Ruse',1855,'Peyton Stearns',1878),
 ('Clara Tauson',1934,'Nikola Bartunkova',1876,'Bianca Andreescu',1838),
 ('Amanda Anisimova',2024,'Q3',1810,'Q4',1810),
 ('Jessica Pegula',2106,'Magdalena Frech',1864,'Q5',1810),
 ('Katerina Siniakova',1905,'Kamilla Rakhimova',1806,'Venus Williams',1570),
 ('Anna Kalinskaya',1954,'McCartney Kessler',1874,'Cadence Brace',1626),
 ('Diana Shnaider',1990,'Q6',1810,'Q7',1810),
 ('Marta Kostyuk',2022,'Q8',1810,'Katherine Sebov',1650),
 ('Madison Keys',2028,'Q9',1810,'Antonia Ruzic',1840),
 ('Donna Vekic',1904,'Kimberly Birrell',1825,'Viktorija Golubic',1808),
 ('Iga Swiatek',2119,'Xiyu Wang',1822,'Sara Bejlek',1871),
 ('Linda Noskova',2052,'Q10',1810,'Caty McNally',1869),
 ('Alexandra Eala',1952,'Q11',1810,'Alycia Parks',1835),
 ('Marie Bouzkova',1936,'Tereza Valentova',1926,'Taylor Townsend',1843),
 ('Belinda Bencic',2007,'Solana Sierra',1789,'Q12',1810),
 ('Iva Jovic',1988,'Carol Zhao',1635,'Magda Linette',1843),
 ('Emma Navarro',1960,'Q13',1810,'Q14',1810),
 ('Maria Sakkari',1926,'Rebecca Marino',1727,'Zeynep Sonmez',1862),
 ('Coco Gauff',2105,'Diane Parry',1797,'Q15',1810),
 ('Mirra Andreeva',2053,'Oleksandra Oliynykova',1793,'Karolina Pliskova',1804),
 ('Leylah Fernandez',1986,'Renata Zarazua',1785,'Tamara Korpatsch',1749),
 ('Elise Mertens',1951,'Anhelina Kalinina',1840,'Anna Bondar',1790),
 ('Naomi Osaka',2070,'Panna Udvardy',1790,'Eva Lys',1861),
 ('Sorana Cirstea',1961,'Yuliia Starodubtseva',1810,'Q16',1810),
 ('Barbora Krejcikova',1939,'Janice Tjen',1893,'Liudmila Samsonova',1996),
 ('Ann Li',1887,'Katie Boulter',1875,'Kayla Cross',1692),
 ('Elena Rybakina',2149,'Wang Xinyu',1900,'Daria Kasatkina',1889)]
# Pairings checked with WP SportoweFakty, 105r #3.
q={'Q1':('Moyuka Uchijima',1850),'Q2':('Lucrezia Stefanini',1779),
'Q3':('Emerson Jones',1838),'Q4':('Lanlana Tararudee',1818),
'Q5':('Leolia Jeanjean',1790),'Q6':('Rebecca Sramkova',1821),'Q7':('Anna Blinkova',1811),
'Q8':('Aoi Ito',1835),'Q9':('Lois Boisson',1810),
'Q10':('Tatjana Maria',1782),'Q11':('Victoria Jimenez Kasintseva',1815),
'Q12':('Sloane Stephens',1772),'Q13':('Alina Korneeva',1857),
'Q14':('Polina Kudermetova',1821),'Q15':('Kayla Day',1787),'Q16':('Maya Joint',1885)}
rows=[tuple(u for k,v in zip(row[::2],row[1::2]) for u in q.get(k,(k,v))) for row in rows]
ratings={k:v for row in rows for k,v in zip(row[::2],row[1::2])}
assert len(ratings)==96
# Eala won DC 4-6 6-4 6-0. Allow some fatigue for Pegula with short turnaround.
ratings.update({'Jessica Pegula':2081,'Alexandra Eala':2010,'Naomi Osaka':2058,'Elina Svitolina':2021})
won={1:{'Kamilla Rakhimova','Moyuka Uchijima','Camila Osorio','Jessica Bouzas Maneiro',
'Katherine Sebov','Viktorija Golubic','Sara Bejlek','Kayla Cross','Nikola Bartunkova',
'Karolina Pliskova','McCartney Kessler','Magdalena Frech','Alina Korneeva','Talia Gibson',
'Shuai Zhang','Kayla Day','Elena-Gabriela Ruse','Anna Bondar','Rebecca Sramkova','Lanlana Tararudee'}}
won[1].update({'Antonia Ruzic','Magda Linette','Liudmila Samsonova','Maya Joint',
'Alycia Parks','Zeynep Sonmez','Panna Udvardy','Taylor Townsend','Caty McNally',
'Renata Zarazua','Daria Kasatkina','Sloane Stephens'})
won[2]={'Iga Swiatek','Elina Svitolina','Talia Gibson','Marta Kostyuk','Diana Shnaider',
'Ekaterina Alexandrova','Viktorija Golubic','Amanda Anisimova'}
ratings.update({'Iga Swiatek':2126,'Viktorija Golubic':1829,'Ekaterina Alexandrova':1977,
'Elina Svitolina':2016,'Talia Gibson':1910,'Diana Shnaider':1988,'Daria Kasatkina':1894})
won[2].update({'Aryna Sabalenka','Shuai Zhang','Anastasia Potapova','Madison Keys',
'Nikola Bartunkova','Anna Kalinskaya','Kamilla Rakhimova','Ann Li','Elena Rybakina','Jessica Pegula',
'Mirra Andreeva','Coco Gauff','Belinda Bencic','Taylor Townsend'})
# 8 previous + 14 today. Rybakina 16 double faults, Sabalenka 24-1 on hard courts.
ratings.update({'Aryna Sabalenka':2206,'Shuai Zhang':1840,'Elena Rybakina':2137,
'Jessica Pegula':2087,'Mirra Andreeva':2067,'Belinda Bencic':2013,'Madison Keys':2035,
'Kamilla Rakhimova':1826})
won[2].update({'Caty McNally','Alexandra Eala','Iva Jovic','Alina Korneeva','Maria Sakkari',
'Leylah Fernandez','Elise Mertens','Naomi Osaka','Maya Joint','Liudmila Samsonova'})
won[3]={'Iga Swiatek','Jessica Pegula','Diana Shnaider','Ekaterina Alexandrova','Marta Kostyuk'}
ratings.update({'Iga Swiatek':2142,'Jessica Pegula':2099,'Diana Shnaider':2004,
'Ekaterina Alexandrova':1976,'Marta Kostyuk':2046,'Caty McNally':1905,'Iva Jovic':1993,
'Alina Korneeva':1891,'Maya Joint':1908,'Liudmila Samsonova':2009,'Leylah Fernandez':1995,
'Naomi Osaka':2068,'Coco Gauff':2101,'Alexandra Eala':2012})
won[3].update({'Aryna Sabalenka','Elina Svitolina','Amanda Anisimova','Alina Korneeva',
'Leylah Fernandez','Liudmila Samsonova','Elena Rybakina'})
ratings.update({'Aryna Sabalenka':2207,'Elina Svitolina':2034,'Amanda Anisimova':2020,
'Alina Korneeva':1932,'Leylah Fernandez':2029,'Liudmila Samsonova':2004,'Elena Rybakina':2140})
won[3].update({'Coco Gauff','Alexandra Eala','Naomi Osaka','Belinda Bencic'})
won[4]={'Iga Swiatek','Diana Shnaider'}
# Eala needed ankle taping, Bencic 3h24 and Osaka dropped three games in R3.
ratings.update({'Coco Gauff':2117,'Alexandra Eala':1985,'Belinda Bencic':1995,
'Naomi Osaka':2090,'Diana Shnaider':2043,'Iga Swiatek':2148})
won[4].update({'Ekaterina Alexandrova','Elina Svitolina','Coco Gauff','Elena Rybakina'})
# Svitolina wins in two, Alexandrova 5-5 vs Sabalenka, Gauff no dropped sets.
# Rybakina 169 minutes, recovered from two breaks down.
ratings.update({'Coco Gauff':2134,'Elena Rybakina':2127,
'Elina Svitolina':2059,'Ekaterina Alexandrova':2018})
won[4].update({'Naomi Osaka','Belinda Bencic'})
ratings.update({'Naomi Osaka':2112,'Belinda Bencic':2028,'Elina Svitolina':2070})
# De-vigged QF probabilities as of Aug 10. Gauff line is an estimate based on Stake.
qf={'Iga Swiatek':3.44/(3.44+1.31),'Elina Svitolina':3.125/(3.125+1.36),
    'Coco Gauff':.599,'Elena Rybakina':1.909/(1.909+1.89)}
won[5]={'Iga Swiatek','Coco Gauff','Elina Svitolina'}
ratings.update({'Iga Swiatek':2170,'Elina Svitolina':2071,'Coco Gauff':2142})
won[5].add('Elena Rybakina')
ratings.update({'Elena Rybakina':2130})
assert won[5]<=won[4] and len(won[5])==4
assert len(won[4])==8
assert len(won[3])==16 and won[4]<=won[3]
assert all(len(won[4]&set(sum((row[::2] for row in rows[i:i+4]),())))<=1 for i in range(0,32,4))
assert len(won[2])==32 and won[3]<=won[2]
assert all(len(won[3]&set(rows[i][::2]+rows[i+1][::2]))<=1 for i in range(0,32,2))
for k in won:assert won[k]<=ratings.keys()
assert len(won[1])==32 and all(len({row[2],row[4]} & won[1])==1 for row in rows)
assert all(len({row[0],row[2],row[4]} & won[2])<=1 for row in rows)
def solve(scale):
 def play(a,b,r):
  z={}
  for i,p in a.items():
   for j,q in b.items():
    u=1/(1+10**((ratings[j]-ratings[i])/scale))
    if r==5:
     assert (i in qf)!=(j in qf)
     market=qf[i] if i in qf else 1-qf[j]
     u=.25*u+.75*market
    if r==6 and 'Iga Swiatek' in (i,j):
     assert 'Elina Svitolina' in (i,j)
     # Swiatek 1.44 and Svitolina 2.93, 105p #1. Svitolina won two recent H2H.
     market=2.93/(1.44+2.93)
     u=.25*u+.75*(market if i=='Iga Swiatek' else 1-market)
    if r==6 and 'Coco Gauff' in (i,j):
     # Bencic withdrew. Gauff rested, opponent playing evening QF the night before.
     market=.546 if i=='Coco Gauff' else .454  # 105p #2,3,5
     u=.25*(u+(.025 if i=='Coco Gauff' else -.025))+.75*market
    if r==7:
     # Extra recovery expected for winner of first semifinal, with Toronto delays.
     u+=.012 if i in {'Iga Swiatek','Elina Svitolina'} else -.012
    if i in won.get(r,set()):u=1
    if j in won.get(r,set()):u=0
    for name,mass in ((i,u),(j,1-u)):
     if mass*p*q:z[name]=z.get(name,0)+p*q*mass
  return z
 field=[play({s:1},play({i:1},{j:1},1),2) for s,_,i,_,j,_ in rows]
 for rd in range(3,8):
  field=[play(a,b,rd) for a,b in zip(field[::2],field[1::2])]
 assert len(field)==1 and np.isclose(sum(field[0].values()),1.)
 return field[0]
if __name__=='__main__':
 results=[solve(scale) for scale in [380,415,450]]
 for r in results+[{k:np.mean([p[k] for p in results]) for k in results[0]}]:
  print([(k,round(float(r[k]),4)) for k in sorted(r,key=r.get,reverse=True)[:11]])
