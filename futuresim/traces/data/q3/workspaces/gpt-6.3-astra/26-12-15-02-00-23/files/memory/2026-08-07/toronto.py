"""Women's Canadian Open through Aug 7, TSN, NBO, AFP and Reuters, outstanding matches still sampled.
Round of 32 in bracket order. Completed R3 matches use a bye for the winner.
"""
from dc import bracket
draw=[
('Sabalenka',2202),None,None,('Alexandrova',1937),
('Svitolina',2029),None,None,('Anisimova',2032),
('Pegula',2092),None,None,('Shnaider',1980),
('Kostyuk',2015),None,None,('Swiatek',2122),
('McNally',1860),('Eala',2002),('Townsend',1898),('Bencic',1982),
None,('Korneeva',1875),('Sakkari',1898),('Gauff',2085),
None,('Fernandez',1938),('Mertens',1933),('Osaka',2045),
None,('Samsonova',1962),None,('Rybakina',2129)]
if __name__=='__main__':
    for scale in [390,420,450]:
        p=bracket(draw,scale)
        print(scale,{k:round(p[k],4) for k in list(p)[:9]})
