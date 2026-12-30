"""Women's AFCON. Bracket from BBC July 21. Opposition-adjusted attack
and defense implied by judgmental team strengths. Re-run after new results.
"""
import numpy as np
from itertools import combinations
n=150000
# Strength assumptions approximating women's international Elo, Morocco including home crowd.
groups=[{'Morocco':1735, 'Algeria':1505,'Senegal':1495,'Kenya':1370},
        {'South Africa':1670,'Ivory Coast':1535,'Burkina Faso':1335,'Tanzania':1430},
        {'Nigeria':1810,'Zambia':1655,'Egypt':1385,'Malawi':1525},
        {'Ghana':1640,'Cameroon':1540,'Mali':1455,'Cape Verde':1320}]
countries=[team for g in groups for team in g]
base=np.array([v for g in groups for v in g.values()])
# Key by index in full countries list. Exact completed results. Modest form update.
played={(0,3):(4,0),(1,2):(2,0),(4,7):(1,2),(5,6):(4,1),(8,11):(2,3),(9,10):(6,0),(12,15):(2,0),(13,14):(2,1),(0,1):(1,0),(2,3):(1,0),(4,5):(2,2),(6,7):(2,1),(8,9):(1,0),(10,11):(1,3),(12,13):(0,1),(14,15):(3,2),(0,2):(0,0),(1,3):(2,0)}
base[:4]+=[12,15,-14,-8]
base[4:8]+=[-20,14,-9,21]
base[8:12]+=[-24,28,-20,22]
base[12:16]+=[6,1,-4,-4]
base[:4]+=[0,5,4,-4]
base[4:8]+=[-7,8,9,-9]
base[8:12]+=[10,-8,-10,14]
base[12:16]+=[-7,11,0,1]
base[:4]+=[-3,6,6,-6]
played.update({(4,6):(1,0),(5,7):(2,1)})
base[4:8]+=[-4,9,2,-6]
played.update({(8,10):(6,2),(9,11):(2,1)})
base[8:12]+=[4,3,-7,4]
played.update({(12,14):(1,1),(13,15):(1,1)})
base[12:16]+=[-7,-4,7,5]
# Morocco 2–1 South Africa, Algeria 2–1 Ivory Coast. Modest form update.
base[:2]+=[9,15]
# Malawi 2-1 Ghana, Cameroon 1-0 Nigeria. Upgrade prior underdogs after multiple wins.
base[11]+=24
base[13]+=42
# Aug 11, part of the surprise quarterfinal win was Bihina's nine saves.
# Indicated injuries for Cameroon and absence of Algerian full-back Ikene.
base[13]-=16
base[1]-=22
row=np.arange(n)
def run(malawi_delta=0, morocco_delta=0):
    rng=np.random.default_rng(20260811)
    # some form uncertainty persists throughout the tournament
    strength=base+rng.normal(0,69,(n,16))
    strength[:,11]+=malawi_delta
    strength[:,0]+=morocco_delta
    def goals(i,j,rate=1.13):
        adv=(strength[row,i]-strength[row,j])/482
        return rng.poisson(rate*np.exp(adv)),rng.poisson(rate*np.exp(-adv))
    seeds=[]
    for group in range(4):
        pts=np.zeros((n,4)); diff=pts.copy();scored=pts.copy()
        matches={}
        for i,j in combinations(range(4),2):
            pair=(group*4+i,group*4+j)
            if pair in played:
                x,y=map(np.int64,played[pair])
            else:
                x,y=goals(*pair)
            matches[i,j]=(x,y)
            pts[:,i]+=3*(x>y)+(x==y)
            pts[:,j]+=3*(y>x)+(x==y)
            diff[:,i]+=x-y;diff[:,j]+=y-x
            scored[:,i]+=x;scored[:,j]+=y
        # Assume customary CAF tiebreaks, including mini-leagues.
        # Rank a pair still tied after a multiway mini-league by their own H2H.
        hpts=pts*0;hdiff=pts*0;hgoals=pts*0
        for (i,j),(x,y) in matches.items():
            same=pts[:,i]==pts[:,j]
            hpts[:,i]+=same*(3*(x>y)+(x==y))
            hpts[:,j]+=same*(3*(y>x)+(x==y))
            hdiff[:,i]+=same*(x-y);hdiff[:,j]+=same*(y-x)
            hgoals[:,i]+=same*x;hgoals[:,j]+=same*y
        mini=((pts*12+hpts)*100+hdiff)*50+hgoals
        last=pts*0
        for (i,j),(x,y) in matches.items():
            pairtie=(mini[:,i]==mini[:,j])&((mini==mini[:,i,None]).sum(axis=1)==2)
            last[:,i]+=pairtie*(x>y);last[:,j]+=pairtie*(y>x)
        rank=np.argsort(-(((mini*2+last)*100+diff)*50+scored+rng.random((n,4))),axis=1)[:,:2]
        if group==3:
            print('Group D top two by finish',[(countries[12+t],round(float((rank[:,0]==t).mean()),3),round(float((rank[:,1]==t).mean()),3)) for t in range(4)])
        seeds.append(group*4+rank)
    def advance(i,j,rate=1.13):
        x,y=goals(i,j,rate)
        # ET + penalties modestly favor stronger team
        tb=rng.random(n)<1/(1+np.exp((strength[row,j]-strength[row,i])/400))
        return np.where((x>y)|((x==y)&tb),i,j)
    a,b,c,d=seeds
    q1=np.full(n,0);q2=np.full(n,1)
    q3=np.full(n,11);q4=np.full(n,13)
    # Morocco-Cameroon likely tighter, Algeria-Malawi more open per Aug 10 previews
    f1=advance(q1,q4,1.02);f2=advance(q2,q3,1.30)
    winner=advance(f1,f2)
    s=np.bincount(winner,minlength=16)/n
    pair=np.bincount(16*np.minimum(f1,f2)+np.maximum(f1,f2),minlength=256)/n
    print('Malawi and Morocco rating changes',malawi_delta,morocco_delta)
    print('Winner',[(countries[i],round(float(s[i]),4)) for i in np.argsort(-s)[:4]])
    def name(i):return ', '.join(sorted((countries[i//16],countries[i%16])))
    print('Final',[(name(i),round(float(pair[i]),4)) for i in np.argsort(-pair)[:4]])
for v in [(0,0),(-35,32),(35,-32)]:run(*v)
