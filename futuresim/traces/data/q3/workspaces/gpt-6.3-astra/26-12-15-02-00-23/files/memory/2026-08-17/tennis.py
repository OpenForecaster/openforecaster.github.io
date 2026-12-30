"""Cincinnati ATP main draw via Perfect Tennis Aug 12, AP, WP, FLM, La Nacion and Siol, AFP, La Nacion and others to Aug 17.
Estimated ratings, WTA full second round via WP, ATP first round scores and confirmed R2 results.
Scenarios use the planned date for the conditional Medvedev outcome, with a sensitivity weight.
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
def scenario(scale,weight,nak=1978):
    # Reweight draw given evidence about planned resolution dates (date informativeness sensitivity).
    variants=men.copy()
    variants[22]=('Nakashima',nak)+variants[22][2:]
    draw=daydraw(variants)
    p,loss=bracket(draw,scale,{('Medvedev','Nakashima'):.518})
    v=loss['Medvedev',3]
    cond={x:y/sum(v.values()) for x,y in v.items()}
    new=defaultdict(float)
    for opp,b in cond.items():
        draw2=draw.copy()
        for idx,x in enumerate(draw):
            if x and ((22*4<=idx<24*4 and x[0]!=opp)):
                draw2[idx]=None
        z,_=bracket(draw2,scale,{})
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
                z,c=scenario(410,.93,nakrating)
                print('Nakashima',nakrating,'conditional',fmt(c),'titles',fmt(z))

p,loss=bracket(daydraw(men),410,{('Medvedev','Nakashima'):.518})
opps=defaultdict(float)
for (player,rd),m in loss.items():
    if player=='Medvedev':
        for k,r in m.items():opps[k]+=r/(1-p['Medvedev'])
print('Medvedev conditional losses ignoring date',fmt(opps))
for weight in [.84,.93,.96]:
    print('with date weight',weight,fmt({k:(1-weight)*r+weight*(k=='Nakashima') for k,r in opps.items()},5))
