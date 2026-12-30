"""August 11 forecast. Enumerate winners of each sub-bracket, with no Monte Carlo error.
Cincinnati seeded paths from TenisBrasil, Sporting News, ESPN and Punto de Break.
Unreported non-seeded slots are represented by rating priors for model calculations.
Toronto confirmed three semifinalists and unresolved Osaka/Rybakina.
"""
from collections import defaultdict
import itertools
def bracket(entries, scale=405, pair=None):
    if pair is None: pair={}
    rates=dict(x for x in entries if x)
    def prob(a,b):
        if not b: return 1
        if not a: return 0
        if (a,b) in pair:return pair[a,b]
        if (b,a) in pair:return 1-pair[b,a]
        return 1/(1+10**((rates[b]-rates[a])/scale))
    groups=[{p[0] if p else None:1.} for p in entries]
    r=0
    losing=defaultdict(lambda:defaultdict(float))
    while len(groups)>1:
        r+=1
        nxt=[]
        for left,right in zip(groups[::2],groups[1::2]):
            winners=defaultdict(float)
            for a,x in left.items():
                for b,y in right.items():
                    p=prob(a,b)
                    winners[a]+=x*y*p
                    winners[b]+=x*y*(1-p)
                    if a in ('Medvedev','Djokovic'):losing[a,r][b]+=x*y*(1-p)
                    if b in ('Medvedev','Djokovic'):losing[b,r][a]+=x*y*p
            nxt.append({a:w for a,w in winners.items() if w})
        groups=nxt
    assert abs(sum(groups[0].values())-1)<1e-8
    return dict(sorted(groups[0].items(),key=lambda z:-z[1])),losing
def fmt(d,n=10):
    return {k:round(p,4) for k,p in sorted(d.items(),key=lambda z:-z[1])[:n]}
def toronto(osaka=None):
    # No-vig 1.44 and 2.93 decimal give Swiatek .67, tempered by 0-2 in 2026.
    # Initial Osaka 1.89 vs Rybakina 1.909. Give Gauff a slight rest edge in SF.
    draw=[('Swiatek',2136),None,('Svitolina',2061),None,('Gauff',2112),None,
          ('Osaka',2097) if osaka!=False else None,('Rybakina',2113) if osaka!=True else None]
    for iga in [.57,.632,.67]:
        pairs={('Swiatek','Svitolina'):iga,('Rybakina','Osaka'):.514,('Gauff','Rybakina'):.515,
            ('Gauff','Osaka'):.543,('Swiatek','Gauff'):.508,('Swiatek','Rybakina'):.495,('Swiatek','Osaka'):.566}
        print('Toronto Swiatek SF',iga,'Osaka wins QF',osaka,fmt(bracket(draw,418,pairs)[0]))
# Each triplet is a seed and two entrants to meet for a spot opposite that seed.
# Where the specific opponent is unverified use an estimated rating for the slot.
men=[
('Zverev',2116,'Norrie',1927,'Prizmic',1843),('Etcheverry',1852,'Fucsovics',1850,'Atmane',1877),
('Vacherot',1926,'Moutet',1875,'Hurkacz',1890),('Paul',1979),
('Jodar',2024,'Shapovalov',1903,'Mannarino',1854),('Tabilo',1903),
('Blockx',1912),('Cobolli',1950,'Kecmanovic',1849,'Ugo Carabelli',1768),
('Djokovic',2068,'Tirante',1842,'Choinski',1799),('Arnaldi',1866,'Draper',1942,'Landaluce',1819),
('Mensik',2003,'Monfils',1830,'Hijikata',1812),('Darderi',1875),
('Lehecka',1985,'Berrettini',1895,'slotL',1805),('Fils',1999,'Hanfmann',1790,'slotF',1790),
('Fery',1897),('De Minaur',2036,'Kopriva',1776,'slotDM',1792),
('Fritz',2043,'Michelsen',1916,'De Jong',1780),('Bergs',1903),
('Ruud',1940,'Majchrzak',1837,'slotR',1790),('Fonseca',1970,'Griekspoor',1920,'van de Zandschulp',1867),
('Rublev',1956,'Machac',1904,'Carreno Busta',1800),('Cerundolo',1910),
('Nakashima',1985,'Khachanov',1927,'Kovacevic',1855),('Medvedev',2038,'Medjedovic',1878,'slotM',1797),
('Shelton',2062,'Brooksby',1856,'slotS',1790),('Buse',1820),
('Musetti',1978),('Humbert',1939),('Tiafoe',1959),('Tien',1991,'Dimitrov',1868,'Baez',1780),
('Rinderknech',1920),('Auger-Aliassime',2004,'Tsitsipas',1855,'Royer',1807)]
women=[
('Sabalenka',2195,'Gibson',1860,'qa',1790),('Vekic',1905,'Wang',1810,'qb',1783),
('Alexandrova',1971),('Krejcikova',1900),('Osaka',2081),('Keys',1955),
('Fernandez',1938,'Siniakova',1878,'Timofeeva',1780),('Svitolina',2048,'Valentova',1920,'qc',1785),
('Gauff',2112,'Samsonova',1947,'Putintseva',1823),('Li',1874,'Zhang',1855,'qd',1780),
('Jovic',1930),('Bouzkova',1919),('Kostyuk',2006),('Potapova',1887),
('Tjen',1858,'Parks',1878,'Golubic',1818),('Andreeva',2050,'Kalieva',1730,'Oliynykova',1776),
('Noskova',2027,'Boulter',1876,'Volynets',1811),('Stearns',1858,'qe',1790,'qf',1790),
('Eala',1990,'Ruse',1839,'Linette',1857),('Anisimova',2026),('Kalinskaya',1926),('Cirstea',1912),
('Navarro',1918,'Vidmanova',1793,'Kalina',1808),('Pegula',2084,'Waltert',1787,'Marcinko',1826),
('Swiatek',2127,'V Williams',1585,'qg',1795),('Sakkari',1895,'Birrell',1808,'Rakhimova',1833),
('Bencic',1954,'Boisson',1815,'Krueger',1843),('Mertens',1931),('Chwalinska',1843),('Shnaider',2001,'Maria',1747,'Yastremska',1868),
('Ostapenko',1932,'Ruzic',1820,'Frech',1870),('Rybakina',2114,'Townsend',1898,'Osorio',1835)]
def create(triplets):
    draw=[]
    for i,slot in enumerate(triplets):
        if len(slot)==2:slot=(*slot,'unseeded'+str(i),1849,'second'+str(i),1800)
        draw+=[slot[:2],None,slot[2:4],slot[4:]]
    return draw
if __name__=='__main__':
    for x in [None,True,False]:toronto(x)
    for games in [men,women]:
        assert len(games)==32
        print('Cincinnati',games[0][0])
        for scale in [382,410,438]:
            p,loss=bracket(create(games),scale)
            print(scale,fmt(p))
        if games==men:
            for label,idx in [('Khachanov facing Nakashima',None),('Khachanov facing Cerundolo',21)]:
                print(label)
                variants=men.copy()
                if idx:
                    variants[idx],variants[22]=variants[idx]+variants[22][2:],variants[22][:2]
                _,loss=bracket(create(variants),410)
                for k,v in loss.items():
                    player,r=k
                    if r not in [2,3,4] or not sum(v.values()):continue
                    print(player,r,round(sum(v.values()),4),fmt({x:y/sum(v.values()) for x,y in v.items()}))
