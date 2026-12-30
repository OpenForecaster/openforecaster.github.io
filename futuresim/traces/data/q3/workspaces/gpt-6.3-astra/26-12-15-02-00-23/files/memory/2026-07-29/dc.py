"""July 29 Washington draws. Points are subjective best-of-three hardcourt strength priors.
The WTA draw follows the WTA website and TennisTemple. The ATP uses the reported R1,
quarters and results through the Fritz win over Majchrzak. Replace estimates as more results appear.
Run after substituting winners for pairs or setting a player's opponent to a bye.
"""
women=[
('Pegula',2110),None,('Frech',1800),None,
('Tjen',1790),None,None,('Kalinskaya',1930),
None,('Samsonova',1920),('Wang',1855),None,
('Potapova',1875),None,None,('Shnaider',1945),
('Osaka',2050),None,None,('Krueger',1810),
None,('Cocciaretto',1840),None,('Navarro',1925),
None,None,None,('Eala',1910),
None,('Kudermetova',1815),None,('Svitolina',2035)]
men=[
('de Minaur',2115),None,('Hewitt',1715),None,
('Nakashima',1890),None,None,('Mensik',1950),
('Fritz',2096),None,None,None,
None,('Michelsen',1880),('Mannarino',1815),None,
None,('Jodar',1930),('Nishikori',1780),None,
None,None,None,('Musetti',1947),
None,('Atmane',1855),None,('Tabilo',1820),
('Humbert',1900),None,None,('Shelton',2107)]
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
