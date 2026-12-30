"""Women's Canadian Open through Aug 9, Reuters, NBO, AFP and Sportsnet, outstanding matches still sampled.
Round of 32 in bracket order. Completed R3 matches use a bye for the winner.
"""
from dc import bracket
draw=[
None,None,None,('Alexandrova',1975),
('Svitolina',2044),None,None,None,
('Shnaider',2006),None,None,None,
('Swiatek',2128),None,None,None,
None,('Eala',1988),None,('Bencic',1977),
None,None,None,('Gauff',2109),
None,('Fernandez',1938),None,('Osaka',2062),
None,None,None,('Rybakina',2118)]
if __name__=='__main__':
    for scale in [390,420,450]:
        p=bracket(draw,scale)
        print(scale,{k:round(p[k],4) for k in list(p)[:9]})
