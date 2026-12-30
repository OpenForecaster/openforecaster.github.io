"""Women's Canadian Open through Aug 6, TSN, NBO and Reuters, outstanding matches still sampled.
Round of 32 in bracket order. Completed R3 matches use a bye for the winner.
"""
from dc import bracket
draw=[
('Sabalenka',2202),('Zhang',1855),None,('Alexandrova',1937),
('Svitolina',2018),('Potapova',1887),('Bartunkova',1872),('Anisimova',2028),
('Pegula',2092),None,None,('Shnaider',1980),
('Kostyuk',2015),None,None,('Swiatek',2122),
('McNally',1860),('Eala',2002),('Townsend',1898),('Bencic',1982),
('Jovic',1935),('Korneeva',1845),('Sakkari',1898),('Gauff',2085),
('Andreeva',2063),('Fernandez',1895),('Mertens',1933),('Osaka',2045),
('Joint',1902),('Samsonova',1957),('Li',1874),('Rybakina',2129)]
if __name__=='__main__':
    for scale in [390,420,450]:
        p=bracket(draw,scale)
        print(scale,{k:round(p[k],4) for k in list(p)[:9]})
