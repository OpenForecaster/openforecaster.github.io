"""Remaining US Open draw through Sep 9, exact enumeration.
See 190, 190p, 195 and local articles for results. Quoted outright
prices predate the Blockx retirement. Use them only for comparison.
"""
from collections import defaultdict
def halves(left,right,prob):
    out=defaultdict(float)
    for i,pi in left.items():
        for j,pj in right.items():
            p=prob[i,j]
            out[i]+=pi*pj*p
            out[j]+=pi*pj*(1-p)
    assert abs(sum(out.values())-1)<1e-10
    return dict(out)
def fmt(a):
    print({k:round(p,4) for k,p in sorted(a.items(),key=lambda kv:-kv[1])})
def prices(a):
    p={k:1/dec for k,dec in a.items()}
    return {k:x/sum(p.values()) for k,x in p.items()}
def men(shelton=.704,zq=.876,zsf=.797,zfs=.591):
    # QF only on Zverev side. Two recent long matches for van de Zandschulp.
    # Shelton 0-5 against Zverev. H2H mixed with recent form and price.
    a=halves({'Zverev':zq,'van de Zandschulp':1-zq},{'Khachanov':1},
             {('Zverev','Khachanov'):zsf,('van de Zandschulp','Khachanov'):.366})
    b={'Shelton':shelton,'Tiafoe':1-shelton}
    f={('Zverev','Shelton'):zfs,('Zverev','Tiafoe'):.725,
       ('Khachanov','Shelton'):.317,('Khachanov','Tiafoe'):.431,
       ('van de Zandschulp','Shelton'):.228,('van de Zandschulp','Tiafoe'):.309}
    fmt(a)
    fmt(halves(a,b,f))
def women(sab=.634,coco=.508):
    # Pegula in good summer form, Sabalenka has 9-4 H2H.
    # Gauff won Cincinnati, Rybakina won their Toronto SF.
    a={'Sabalenka':sab,'Pegula':1-sab}
    b={'Gauff':coco,'Rybakina':1-coco}
    f={('Sabalenka','Gauff'):.547,('Sabalenka','Rybakina'):.563,
       ('Pegula','Gauff'):.428,('Pegula','Rybakina'):.444}
    fmt(halves(a,b,f))
if __name__=='__main__':
    fmt(prices({'Shelton':1.33,'Tiafoe':3.40}))
    fmt(prices({'Zverev':2.1,'Shelton':2.4,'Tiafoe':7.5,'Khachanov':18,'Blockx':31,'van de Zandschulp':41}))
    men()
    men(.67,.84,.73,.56)
    men(.73,.92,.82,.62)
    women()
    women(.595,.55)
    women(.685,.45)
