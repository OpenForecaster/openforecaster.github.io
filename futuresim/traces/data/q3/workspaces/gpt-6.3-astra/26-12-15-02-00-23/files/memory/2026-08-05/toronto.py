"""Women's Canadian Open through Aug 5 (UTC) from TennisUpToDate, WTA and L'Equipe.
Actual R3 slots to date. Hard court ratings approximate, K-factor ~20 per match.
"""
from dc import bracket
# Each row represents a pair of third-round matches in bracket order.
bysection=[
('Sabalenka',2202),('Zhang',1855),('Gibson',1860),('Alexandrova',1937),
('Svitolina',2018),('Potapova',1887),('Bartunkova',1872),('Anisimova',2028),
('Pegula',2081),('Rakhimova',1833),('Kalinskaya',1926),('Shnaider',1969),
('Kostyuk',2000),('Keys',1955),('Golubic',1818),('Swiatek',2111),
('Noskova',2027),('Eala',1997),('Townsend',1898),('Bencic',1982),
('Jovic',1930),('Navarro',1918),('Sakkari',1895),('Gauff',2085),
('Andreeva',2063),('Fernandez',1880),('Mertens',1931),('Osaka',2040),
('Cirstea',1912),('Krejcikova',1900),('Li',1874),('Rybakina',2129)]
pending={'Noskova':('McNally',1805),'Eala':('Parks',1878),'Jovic':('Linette',1857),
    'Navarro':('Korneeva',1770),'Sakkari':('Sonmez',1810),'Fernandez':('Zarazua',1783),
    'Mertens':('Bondar',1780),'Osaka':('Lys',1830),'Cirstea':('Joint',1885),
    'Krejcikova':('Samsonova',1940)}
def tree(seeds):
    return [v for i,(name,elo) in enumerate(seeds) for v in [(name,elo),pending.get(name)]]
if __name__=='__main__':
    for scale in [390,420,450]:
        p=bracket(tree(bysection),scale)
        print(scale,{k:round(p[k],4) for k in list(p)[:9]})
