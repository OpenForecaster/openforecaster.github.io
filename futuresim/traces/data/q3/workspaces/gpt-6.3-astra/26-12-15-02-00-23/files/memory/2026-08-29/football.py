"""29 August. Estimate likelihood ratios on the title contenders using simulated
season starts. The table after Valencia v Barcelona is the requested event.
Include variations in match count and derby kickoff order. Model the effect
of Atletico's 3-1 at Sevilla, Alaves 1-0 over Villarreal and Betis losing 5-2.
"""
import numpy as np
rng=np.random.default_rng(20260829)
n=95000
teams=['Barcelona','Real Madrid','Atletico','Alaves','Sevilla','Betis']
# Ranges for Alaves, Betis and Sevilla starting goal differences used as priors.
def simulated(total,derby):
    basepts=np.array([6,6,4,4,6,6])
    startGD=np.array([7,4,2,1,2,2])
    goals=np.array([7,6,4,2,3,2])
    form=rng.normal(0,.1,(n,6))
    gf=np.zeros((n,6))+goals
    gd=np.zeros((n,6))+startGD
    pts=np.zeros((n,6))+basepts
    def add(i,x,y):
        pts[:,i]+=3*(x>y)+(x==y)
        gf[:,i]+=x
        gd[:,i]+=x-y
    def draw(i,att,opp):
        add(i,rng.poisson(att*np.exp(form[:,i])),rng.poisson(opp*np.exp(-form[:,i])))
    draw(0,2.95,.71) # Rayo at home
    draw(1,3.04,.64) # Malaga at home
    for i in range(6):
        for k in range(total-3-int(i in (1,2) and derby)):
            draw(i,[2.46,2.46,2.08,1.18,1.37,1.58][i],[1.04,.92,.99,1.42,1.4,1.23][i])
    if derby:
        x=rng.poisson(1.47,n)
        y=rng.poisson(1.27,n)
        add(1,x,y)
        add(2,y,x)
    saved=[pts,gf,gd]
    vals=[]
    for known in [False,True]:
        pts,gf,gd=[x.copy() for x in saved]
        if known:
            add(2, np.full(n,3),np.ones(n))
            add(4, np.ones(n),np.full(n,3))
            add(5, np.full(n,2),np.full(n,5))
            add(3, np.ones(n),np.zeros(n))
        else:
            x=rng.poisson(1.77,n)
            y=rng.poisson(1.12,n)
            add(2,x,y)
            add(4,y,x)
            draw(5,1.57,1.28)
            draw(3,1.2,1.34)
        idx=(1000*pts+20*gd+gf+rng.random(gd.shape)).argmax(axis=1)
        vals.append(np.bincount(idx,minlength=6)/n)
    return np.array(vals)
sims=[simulated(4,False)]+[simulated(k,d) for k in [5,6,7] for d in [True,False]]
baseline,actual=np.mean(sims,axis=0)
print('Weighted relative table chances for',teams)
p=np.array([.475,.351,.054,.014,.028,.031,.047])
p*=np.r_[(actual/baseline)**.85,1.]
print('model ratios',np.round(actual/baseline,3),'updated',(p/p.sum()).round(4))
# Opta, Betfred odds in The Telegraph, CanadaSportsBetting model. Preserve some of earlier prior.
bf=1/np.array([6,4.2,1+8/15])
p=.35*bf/bf.sum()+.35*np.array([.162,.227,.611])+.1*np.array([.186,.209,.605])+.2*np.array([.141,.216,.643])
print('Villa draw Arsenal',p.round(4))
for game,p,shift in [('Man Utd v City',[.302,.265,.433],-.039),
                    ('Villa v Forest',[.426,.287,.287],-.034),
                    ('Atletico v Real',[.263,.263,.474],.044)]:
    s=p*np.exp(np.array([shift,0,-shift]))
    print(game,(s/s.sum()).round(4))
# Betis vs Madrid first scorer. Give a limited role to the Betis defensive breakdown.
# Increase Parrott's start estimate after his first start and 56 minutes today.
for shift in [.06,.10,.15]:
    g=np.array([1.98*(1+shift),1.19])
    ratio=g/g.sum()*(1-np.exp(-g.sum()))/(np.array([1.98,1.19])/3.17*(1-np.exp(-3.17)))
    print('Mbappe, Vinicius, Bellingham, Parrott, Antony',np.round(np.array([.276,.108,.073,.061*1.14,.073])*ratio[[0,0,0,1,1]],4))
