"""July 31 DC QFs. Jodar down 1-6, ahead 4-1 second, treated as close to even.
Fritz knee concern, Nakashima breakout. Remaining quarterfinals unconfirmed.
"""
women=[('Pegula',2110),None,('Shnaider',1969),None,
       ('Osaka',2050),None,('Eala',1910),('Svitolina',2035)]
men=[('Nakashima',1956),None,('Fritz',2044),None,
     ('Jodar',1949),('Musetti',1938),('Tabilo',1858),('Shelton',2107)]
def bracket(draw,scale=400,adj=1):
    ratings=dict(p for p in draw if p)
    def prob(a,b):
        if not b: return 1
        if not a: return 0
        # Regress observed H2H toward the strength-based win rate
        bonus={('Fritz','Michelsen'):-54,('Eala','Svitolina'):25,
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
