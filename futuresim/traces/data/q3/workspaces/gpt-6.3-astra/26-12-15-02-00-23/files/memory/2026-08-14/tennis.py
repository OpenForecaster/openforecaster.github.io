"""Cincinnati ATP main draw via Perfect Tennis Aug 12. Tennis 365 WTA seeds, some unconfirmed WTA R1 slots use rating priors.
Updated on Aug 14 via Perfect Tennis, SRRB list, Reuters Montreal, AP Toronto and Winline. Round one results held in finished.
Some qualifying slots are approximate. Scenarios use the listed dates as evidence for eliminator rounds.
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

# Each triplet is a seed and two entrants to meet for a spot opposite that seed.
men=[
('Zverev',2120,'Norrie',1908,'Prizmic',1843),('Etcheverry',1852,'Fucsovics',1850,'Atmane',1877),
('Paul',1979,'Shimabukuro',1795,'Hurkacz',1887),('Vacherot',1926,'Jacquet',1782,'Vallejo',1778),
('Jodar',2017,'Shapovalov',1919,'Mannarino',1854),('Tabilo',1903,'Burruchaga',1784,'Struff',1853),
('Blockx',1912,'Navone',1797,'Collignon',1860),('Cobolli',1950,'Kecmanovic',1849,'Ugo Carabelli',1768),
('Djokovic',2068,'Tirante',1849,'Choinski',1805),('Arnaldi',1866,'Draper',1942,'Landaluce',1845),
('Darderi',1875,'Monfils',1830,'Hijikata',1812),('Mensik',1991,'Svajda',1855,'Bellucci',1834),
('Lehecka',1985,'Berrettini',1895,'Droguet',1813),('Fils',1999,'Hanfmann',1790,'Van Assche',1802),
('Fery',1897,'Wolf',1800,'Duckworth',1825),('De Minaur',2036,'Kopriva',1776,'Halys',1856),
('Fritz',2057,'Michelsen',1916,'De Jong',1780),('Bergs',1903,'Merida',1862,'Cilic',1883),
('Fonseca',1970,'Griekspoor',1920,'van de Zandschulp',1867),('Ruud',1940,'Majchrzak',1837,'OConnell',1824),
('Rublev',1956,'Machac',1904,'Carreno Busta',1800),('Cerundolo',1910,'Borges',1849,'Kokkinakis',1860),
('Nakashima',1973,'Khachanov',1930,'Kovacevic',1828),('Medvedev',2038,'Medjedovic',1878,'Trungelliti',1759),
('Shelton',2098,'Brooksby',1856,'Faria',1790),('Buse',1820,'Walton',1839,'Mejia',1780),
('Humbert',1939,'Marozsan',1872,'Zheng',1825),('Musetti',1978,'Altmaier',1815,'Wong',1830),
('Tien',1994,'Dimitrov',1868,'Baez',1780),('Tiafoe',1959,'Shang',1880,'Sonego',1842),
('Rinderknech',1920,'Lajal',1785,'JM Cerundolo',1748),('Auger-Aliassime',2004,'Tsitsipas',1855,'Royer',1807)]
women=[
('Sabalenka',2195,'Gibson',1860,'qa',1790),('Vekic',1905,'Wang',1810,'qb',1783),
('Krejcikova',1900,'Bejlek',1824,'Pliskova',1806),('Alexandrova',1971,'qh',1791,'qi',1794),('LuckyLoser',1780,'Bouzas',1850,'Bondar',1823),('Keys',1955,'Snigur',1790,'Starodubtseva',1822),
('Fernandez',1938,'Siniakova',1878,'Timofeeva',1780),('Svitolina',2048,'Valentova',1920,'qc',1785),
('Gauff',2107,'Samsonova',1947,'Putintseva',1823),('Li',1874,'Zhang',1855,'qd',1780),
('Jovic',1930),('Bouzkova',1919),('Kostyuk',2006),('Potapova',1887),
('Tjen',1858,'Parks',1878,'Golubic',1818),('Andreeva',2050,'Kalieva',1730,'Oliynykova',1776),
('Noskova',2027,'Boulter',1876,'Volynets',1811),('Stearns',1858,'qe',1790,'qf',1790),
('Eala',1990,'Ruse',1839,'Linette',1857),('Anisimova',2026),('Kalinskaya',1926),('Cirstea',1912),
('Navarro',1918,'Vidmanova',1793,'Kalina',1808),('Pegula',2084,'Waltert',1787,'Marcinko',1826),
('Swiatek',2157,'V Williams',1585,'qg',1795),('Sakkari',1895,'Birrell',1808,'Rakhimova',1833),
('Bencic',1954,'alternate',1797,'Krueger',1843),('Mertens',1931),('Chwalinska',1843),('Shnaider',2001,'Maria',1747,'Yastremska',1868),
('Ostapenko',1932,'Ruzic',1820,'Frech',1870),('Rybakina',2108,'Townsend',1898,'Osorio',1835)]
def create(triplets):
    draw=[]
    for i,slot in enumerate(triplets):
        if len(slot)==2:slot=(*slot,'unseeded'+str(i),1849,'second'+str(i),1800)
        draw+=[slot[:2],None,slot[2:4],slot[4:]]
    return draw

finished={'Fucsovics','Mannarino','Burruchaga','Collignon','Ugo Carabelli','Monfils','Svajda','Draper','Prizmic','Choinski','Ruzic','Osorio'}
def daydraw(games):
    return [x if x and x[0] not in finished else None for x in create(games)]
def scenario(scale,weight,nak=1978):
    # Reweight draw given evidence about planned resolution dates (date informativeness sensitivity).
    variants=men.copy()
    variants[22]=('Nakashima',nak)+variants[22][2:]
    draw=daydraw(variants)
    p,loss=bracket(draw,scale,{('Khachanov','Kovacevic'):.677,('Zverev','Norrie'):.818})
    v=loss['Medvedev',3]
    cond={x:y/sum(v.values()) for x,y in v.items()}
    new=defaultdict(float)
    for opp,b in cond.items():
        draw2=draw.copy()
        for idx,x in enumerate(draw):
            if x and (x[0]=='Djokovic' or (22*4<=idx<24*4 and x[0]!=opp)):
                draw2[idx]=None
        z,_=bracket(draw2,scale,{('Zverev','Norrie'):.818})
        for k,r in z.items():new[k]+=b*r
    return {k:weight*new[k]+(1-weight)*p[k] for k in p},cond
if __name__=='__main__':
    for games in [men,women]:
        assert len(games)==32
        print('Cincinnati',games[0][0])
        for scale in [382,410,438]:
            p,loss=bracket(daydraw(games),scale)
            print(scale,fmt(p))
        if games==men:
            for nakrating in [1938,1973,1995]:
                z,c=scenario(410,.88,nakrating)
                print('Nakashima',nakrating,'conditional',fmt(c),'titles',fmt(z))
