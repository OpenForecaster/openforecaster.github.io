"""Women's Canadian Open, July 31 draw. Approximate hardcourt strengths, subjective.
The opening-round opponent of a seed is represented by the expected strength
of the likely winner of the unseeded pairing. Compare to balanced random seed placements.
"""
from dc import bracket
from random import Random
# Slot by seeded section then R3/R4 pairings. WTA and Puntodebreak July 31.
bysection=[
('Sabalenka',2195,1775),('Ostapenko',1930,1840),('Chwalinska',1835,1840),('Alexandrova',1937,1840),
('Anisimova',2028,1785),('Tauson',1912,1870),('Potapova',1887,1840),('Svitolina',2018,1840),
('Pegula',2082,1845),('Siniakova',1876,1840),('Kalinskaya',1926,1840),('Shnaider',1969,1840),
('Swiatek',2111,1840),('Golubic',1818,1825),('Keys',1955,1840),('Kostyuk',2000,1840),
('Gauff',2082,1800),('Sakkari',1895,1810),('Navarro',1918,1840),('Jovic',1930,1840),
('Noskova',2027,1790),('Eala',1997,1860),('Bouzkova',1885,1840),('Bencic',1975,1840),
('Rybakina',2140,1890),('Li',1874,1850),('Krejcikova',1900,1840),('Cirstea',1912,1840),
('Andreeva',2047,1850),('Fernandez',1880,1820),('Mertens',1931,1840),('Osaka',2040,1860)]

# Sportsnet / AFP results Aug 4. None represents an already cleared match.
advanced={'Swiatek','Golubic','Svitolina','Alexandrova','Kostyuk','Anisimova'}
def tree(seeds):
    return [v for i,(name,elo,opp) in enumerate(seeds) for v in [(name,elo),None if name in advanced else (str(i),opp)]]
if __name__=='__main__':
    for scale in [390,420,450]:
        p=bracket(tree(bysection),scale)
        print(scale,{k:round(p[k],4) for k in list(p)[:9]})
