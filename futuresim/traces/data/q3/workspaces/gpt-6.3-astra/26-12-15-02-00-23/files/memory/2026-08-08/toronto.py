"""Women's Canadian Open through Aug 8, TSN, NBO, AFP and Sportsnet, outstanding matches still sampled.
Round of 32 in bracket order. Completed R3 matches use a bye for the winner.
"""
from dc import bracket
draw=[
('Sabalenka',2202),None,None,('Alexandrova',1937),
('Svitolina',2029),None,None,('Anisimova',2032),
('Shnaider',2006),None,None,None,
('Swiatek',2128),None,None,None,
None,('Eala',1988),None,('Bencic',1977),
None,('Korneeva',1875),None,('Gauff',2093),
None,('Fernandez',1938),None,('Osaka',2062),
None,('Samsonova',1962),None,('Rybakina',2129)]
if __name__=='__main__':
    for scale in [390,420,450]:
        p=bracket(draw,scale)
        print(scale,{k:round(p[k],4) for k in list(p)[:9]})
