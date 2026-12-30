"""July 26 Washington draws. Points are subjective best-of-three hardcourt strength priors.
The WTA draw follows the WTA website and TennisTemple. The ATP uses the reported R1,
quarters and estimated strengths of qualifiers. Replace estimates as more results appear.
Run after substituting winners for pairs or setting a player's opponent to a bye.
"""
women=[
('Pegula',2110),None,('Frech',1800),('Li',1825),
('Tjen',1790),('Q1',1730),('Q2',1730),('Kalinskaya',1920),
('Keys',1985),('Samsonova',1900),('Wang',1855),('Q3',1730),
('Potapova',1875),('Williams',1460),None,('Shnaider',1945),
('Osaka',2050),None,('Boulter',1825),('Krueger',1810),
('Tauson',1900),('Cocciaretto',1835),('Kenin',1810),('Navarro',1910),
('Fernandez',1925),('Linette',1810),('Zheng',1935),('Eala',1860),
('Bucsa',1810),('Q4',1730),None,('Svitolina',2035)]
men=[
('de Minaur',2115),('Tsitsipas',1910),('Q1',1765),('Q2',1765),
('Nakashima',1890),('Etcheverry',1800),('Q3',1765),('Mensik',1950),
('Fritz',2075),('Bergs',1825),('Paul',1995),('Majchrzak',1830),
('Draper',1980),('Michelsen',1880),('Mannarino',1790),('Tien',1950),
('Fils',1990),('Jodar',1910),('Nishikori',1780),('Shang',1810),
('Q4',1765),('Q5',1765),('Arnaldi',1795),('Musetti',1930),
('Tiafoe',1970),('Atmane',1835),('Griekspoor',1875),('Tabilo',1810),
('Humbert',1900),('Q6',1765),('Quinn',1825),('Shelton',2120)]
def bracket(draw,scale=400,adj=1):
    ratings=dict(p for p in draw if p)
    def prob(a,b):
        if not b: return 1
        if not a: return 0
        # Regress observed H2H toward the strength-based win rate
        bonus={('de Minaur','Tsitsipas'):-135,('Keys','Samsonova'):36,
               ('Tiafoe','Atmane'):23,('Osaka','Svitolina'):9}
        edge=bonus.get((a,b),0)-bonus.get((b,a),0)
        return 1/(1+10**((ratings[b]-ratings[a]-adj*edge)/scale))
    groups=[{p[0] if p else None:1.} for p in draw]
    while len(groups)>1:
        nxt=[]
        for left,right in zip(groups[::2],groups[1::2]):
            winners={}
            for a,x in left.items():
                for b,y in right.items():
                    p=prob(a,b)
                    winners[a]=winners.get(a,0)+x*y*p
                    winners[b]=winners.get(b,0)+x*y*(1-p)
            nxt.append({a:w for a,w in winners.items() if w})
        groups=nxt
    assert abs(sum(groups[0].values())-1)<1e-8
    return dict(sorted(groups[0].items(),key=lambda z:-z[1]))
if __name__=='__main__':
    for draw in (men,women):
        for scale,adj in [(400,1),(365,1),(435,1),(400,0)]:
            out=bracket(draw,scale,adj)
            print(scale,adj, {a:round(p,4) for a,p in list(out.items())[:10]})
