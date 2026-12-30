"""Cincinnati draw updated August 22. All QFs plus Fils and Pegula semifinals are fixed.
Use estimated hard-court ratings and vary form and rating scale.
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

winners=['Norrie','Atmane','Hurkacz','Vallejo','Shapovalov','Struff','Navone','Kecmanovic','Tirante','Landaluce','Hijikata','Bellucci','Berrettini','Hanfmann','Duckworth','Halys','Michelsen','Merida','van de Zandschulp','OConnell','Carreno Busta','Borges','Kovacevic','Trungelliti','Faria','Walton','Zheng','Altmaier','Baez','Sonego','JM Cerundolo','Tsitsipas']
assert all(w in (row[2],row[4]) for row,w in zip(men,winners)) and len(winners)==32
men=[row[:2]+(w,row[3] if w==row[2] else row[5]) for row,w in zip(men,winners)]
women=[
('Sabalenka',2195,'Gibson',1860),('Vekic',1905,'Xinyu Wang',1863),
('Krejcikova',1900,'Bejlek',1824),('Alexandrova',1971,'Blinkova',1835),
('Siniakova',1878,'Bouzas',1850),('Keys',1955,'Snigur',1790),
('Fernandez',1938,'Xiyu Wang',1805),('Svitolina',2048,'Valentova',1920),
('Gauff',2107,'Samsonova',1947),('Li',1874,'Zhang',1855),
('Bouzkova',1919,'Stefanini',1733),('Jovic',1930,'Korpatsch',1740),
('Kostyuk',2006,'Kenin',1849),('Potapova',1887,'Stephens',1725),
('Tjen',1858,'Golubic',1818),('Andreeva',2050,'Oliynykova',1776),
('Noskova',2027,'Boulter',1876),('Stearns',1858,'Tauson',1937),
('Eala',1990,'Ruse',1839),('Anisimova',2026,'Sonmez',1810),
('Cirstea',1912,'Bartunkova',1834),('Kalinskaya',1926,'McNally',1817),
('Navarro',1918,'Kalinina',1808),('Pegula',2084,'Waltert',1787),
('Swiatek',2157,'Arango',1795),('Sakkari',1895,'Rakhimova',1833),
('Mertens',1931,'Parry',1801),('Bencic',1954,'Boisson',1827),
('Shnaider',2001,'Maria',1747),('Chwalinska',1843,'Bucsa',1830),
('Ostapenko',1932,'Frech',1870),('Rybakina',2108,'Townsend',1898)]
finished={'Vacherot','Navone','Kecmanovic','Djokovic','Arnaldi',
          'Boulter','Ruse','Sonmez','Bartunkova','McNally','Waltert','Maria','Bucsa','Ostapenko'}
# Saturday final results and Sunday's known second-round scores.
finished.update({'Norrie','Etcheverry','Hurkacz','Shapovalov','Struff','Darderi','Bellucci',
                'Berrettini','Hanfmann','Duckworth','Halys','Michelsen','van de Zandschulp','Ruud',
                'Carreno Busta','Kovacevic','Trungelliti','Humbert','Altmaier','Baez','Tsitsipas'})
finished.update({'Stearns','Gibson','Vekic','Krejcikova','Snigur','Golubic','Oliynykova',
                 'Arango','Rakhimova','Townsend'})
# AFP/Unitel completes R2, plus early R3 results, Tennis Majors & La Nacion 17 Aug.
finished.update({'Bergs','Cerundolo','Shelton','Buse','Sonego','Rinderknech',
                 'Blinkova','Bouzas','Fernandez','Zhang','Stefanini','Korpatsch','Kenin','Potapova',
                 'Kalinina','Mertens','Bencic','Valentova','Samsonova'})
assert sum(row[0] not in finished for g in [men,women] for row in g)+sum(row[2] not in finished for g in [men,women] for row in g)==64
for g in (men,women):assert all((row[0] in finished)!=(row[2] in finished) for row in g)
finished.update({'Landaluce','Blockx','Fery','Sakkari','Boisson','Chwalinska','Frech'})
def daydraw(games):
    return [x if x and x[0] not in finished else None for row in games for x in (row[:2],None,row[2:],None)]
# As of August 18. ATP 13 confirmed third rounds from Tennis Majors and AFP,
# 12 WTA results from Tennis Majors, AFP and Reuters. Model pending matches.
finished.update({'Atmane','Vallejo','Tabilo','Hijikata','Lehecka','Merida','Fonseca',
                 'Rublev','Medvedev','Zheng','Siniakova','Svitolina','Li','Tjen','Tauson',
                 'Eala','Kalinskaya','Navarro'})

# Completed rounds through Wednesday daytime via Tennis Majors, WTA, TennisNet and Tennis Tonic.
finished.update({'Walton','Tien','JM Cerundolo','Xinyu Wang','Alexandrova','Jovic','Stephens'})
assert all(sum(z is not None for z in daydraw(g)[i:i+8])==1 for g in (men,women) for i in range(0,128,8))
finished.update({'Zverev','Jodar','Mensik','De Minaur','Andreeva','Parry','Cirstea'})
# AFP, WTA and Cincinnati tournament results, with Tennis Majors confirming Cobolli.
finished.update({'OConnell','Borges','Faria','Auger-Aliassime',
                 'Sabalenka','Xiyu Wang','Bouzkova','Noskova','Shnaider'})
assert all(sum(z is not None for z in daydraw(g)[i:i+16])==1 for g in (men,women) for i in range(0,128,16))
finished.update({'Paul','Anisimova'})
# Fils beat Tirante. Nakashima beat Fritz. Reuters correctly gives Tiafoe or Musetti
# as the potential semifinal opponent. Bejlek beat Keys. Rybakina retired.
finished.update({'Tirante','Fritz','Keys','Rybakina'})
# Al Jazeera Sport 283 completed Friday QFs, L'Équipe and AFP the Saturday day session.
finished.update({'Musetti','Kostyuk','Cobolli','Swiatek'})
def checkdraw(games):
    x=daydraw(games)
    return [[z[0] for z in x[i:i+64] if z] for i in range(0,len(x),64)]
def rate(games,adjust):
    return [(v[0],v[1]+adjust.get(v[0],0)) if v else None for v in daydraw(games)]
if __name__=='__main__':
    for g,total in [(men,3),(women,3)]:
        print(checkdraw(g))
        assert len([z for z in daydraw(g) if z])==total
        assert all(1<=len(s)<=2 for s in checkdraw(g))
        adj=({'Nakashima':58,'Fritz':17,'Musetti':13,'Faria':49,'Borges':17,
              'Fils':103,'Tirante':74,'Cobolli':29,'OConnell':12,'Paul':18,
              'Auger-Aliassime':18,'Tiafoe':55} if g==men else
             {'Swiatek':32,'Gauff':32,'Keys':36,'Pegula':-3,'Noskova':12,'Sabalenka':5,
              'Rybakina':7,'Anisimova':10,'Kostyuk':43,'Bouzkova':18,'Bejlek':160,'Xiyu Wang':12})
        mix=defaultdict(float)
        # Inputs are the estimated probabilities for the open SF and for the known finalist conditional on the opponent.
        scenarios=([(0.51,.521,.549),(.532,.574,.606),(.543,.62,.65)] if g==men else
                   [(.697,.399,.611),(.755,.444,.677),(.79,.501,.751)])
        for first,left,right in scenarios:
            odds={('Nakashima','Tiafoe'):first,('Fils','Nakashima'):left,('Fils','Tiafoe'):right} if g==men else {('Gauff','Bejlek'):first,('Pegula','Gauff'):left,('Pegula','Bejlek'):right}
            p,_=bracket(rate(g,adj),420,odds)
            print('scenario',first,left,right,fmt(p))
            for k,v in p.items():mix[k]+=v*.29
        # 13% on a general hard court rating model to limit single-match overconfidence.
        p,_=bracket(rate(g,adj),410)
        for k,v in p.items():mix[k]+=v*.13
        print('rating',fmt(p))
        print('mix',fmt(mix),sum(mix.values()))
