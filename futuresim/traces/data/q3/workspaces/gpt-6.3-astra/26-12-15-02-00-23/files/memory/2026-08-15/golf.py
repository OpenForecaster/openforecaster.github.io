"""Estimate latent stroke strength from full-field odds, then condition on the partial leaderboard.
CBS FanDuel August 12. BBC Sport, PGA Tour, AFP and USA Today August 15.
Missing Saturday scores are imputed by rank using noisy strength and the estimated counts below the known top five.
"""
from pathlib import Path
import numpy as np, json
from scipy.special import ndtr, ndtri
from numpy.polynomial.hermite import hermgauss
odds=json.loads(Path(__file__).with_name('golf_odds.json').read_text())
names=list(odds)
p=100/(100+np.array(list(odds.values())))
p=p**1.0950123956181246
# Invert the integral of each player's normal density times the CDF of the field maximum.
x,w=hermgauss(40)
mu=ndtri(p)
for j in range(25):
    cdf=ndtr(mu[:,None,None]-mu[None,:,None]+np.sqrt(2)*x)
    modeled=(np.prod(cdf,axis=1)/ndtr(np.sqrt(2)*x))@w/np.sqrt(np.pi)
    mu+=.3*np.log(p/modeled)
    mu-=np.mean(mu)
print('largest pre-tournament error',np.max(abs(p-modeled)))
def outcome(sd=2.74,news=.04,n=90000):
    rng=np.random.default_rng(20260815)
    per=mu*sd/2

    known={-13:['Scottie Scheffler'],-11:['Sam Burns','Sungjae Im'],-8:['Tommy Fleetwood','Jake Knapp'],
           -7:['Brian Harman'],-6:['Viktor Hovland'],-5:['Wyndham Clark'],-4:['Matt Fitzpatrick','Jordan Spieth'],
           -3:['Ludvig Åberg'],-2:['Harry Hall'],-1:['Aaron Rai'],6:['Justin Rose','Rory McIlroy'],100:['Robert MacIntyre']}
    # BBC selected leaders. Impute places below 5th. MacIntyre withdrew earlier.
    assert not set(sum(known.values(),[]))-set(names)
    unknown=np.array([i for i,name in enumerate(names) if not any(name in v for v in known.values())])
    first=np.zeros((n,len(names)))
    for s,people in known.items():
        for name in people:first[:,names.index(name)]=s
    scores=np.repeat(np.arange(-7,9),[1,2,4,5,6,6,6,5,4,4,3,2,2,1,1,1])
    assert len(unknown)==len(scores),(len(unknown),len(scores))
    first[:,unknown]=scores[np.argsort(np.argsort(rng.normal(size=(n,len(unknown)))-np.sqrt(3)*per[unknown]/sd,axis=1),axis=1)]
    update=news*(-.55-first/3-per)
    # Round to integer scores. Break playoff ties at random, giving a small edge for player strength.
    total=first+np.rint(-.55-(per+update)+sd*rng.normal(size=first.shape))
    total+=.3*np.tanh(rng.normal(size=first.shape)-.10*per)
    pr=np.bincount(total.argmin(1),minlength=len(names))/n
    print('SD',sd,'form update',news, {names[i]:round(pr[i],4) for i in np.argsort(-pr)[:10]})
for sd,news in [(2.5,0),(2.72,.05),(2.98,.08)]:outcome(sd,news)
