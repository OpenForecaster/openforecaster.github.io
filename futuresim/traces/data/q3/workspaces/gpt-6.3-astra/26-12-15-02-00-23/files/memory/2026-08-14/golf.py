"""Estimate latent stroke strength from full-field odds, then condition on the partial leaderboard.
CBS FanDuel August 12. BBC Sport, PGA Tour, AFP and USA Today August 14.
Missing Friday scores are imputed by rank using noisy strength and the reported score counts.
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
    rng=np.random.default_rng(20260814)
    per=mu*sd/2
    known={-11:['Scottie Scheffler'],-8:['Viktor Hovland','Sungjae Im'],-7:['Ludvig Åberg'],
           -6:['Nico Echavarria','Tommy Fleetwood','Jordan Spieth','Brian Harman'],
           -5:['Sudarshan Yellamaraju','Keith Mitchell','Patrick Cantlay','Jake Knapp','Wyndham Clark'],
           -3:['Matt Fitzpatrick','Justin Thomas'],-2:['Aaron Rai'],0:['Harry Hall'],1:['Shane Lowry'],3:['Justin Rose'],
           4:['Rory McIlroy','Jordan Smith'],5:['Alex Fitzpatrick'],100:['Robert MacIntyre']}
    # MacIntyre withdrew. The first 8 scores are confirmed by the BBC and AFP. Five finished on -5 per USA Today.
    # Infer scores for the rest from plausible partial leaderboard counts, assigning by noisy rank.
    assert not set(sum(known.values(),[]))-set(names)
    unknown=np.array([i for i,name in enumerate(names) if not any(name in v for v in known.values())])
    first=np.zeros((n,len(names)))
    for s,people in known.items():
        for name in people:first[:,names.index(name)]=s
    scores=np.repeat(np.arange(-5,8),[2,5,6,6,6,5,4,3,3,2,1,1,len(unknown)-44])
    first[:,unknown]=scores[np.argsort(np.argsort(rng.normal(size=(n,len(unknown)))-np.sqrt(2)*per[unknown]/sd,axis=1),axis=1)]
    update=news*(-.55-first*.5-per)
    update[:,names.index('Scottie Scheffler')]*=.5 # Nearly four shots gained putting Friday unlikely to continue
    total=first-2*(per+update)+np.sqrt(2)*sd*rng.normal(size=first.shape)
    pr=np.bincount(total.argmin(1),minlength=len(names))/n
    print('SD',sd,'form update',news, {names[i]:round(pr[i],4) for i in np.argsort(-pr)[:10]})
for sd,news in [(2.5,0),(2.72,.05),(2.98,.08)]:outcome(sd,news)
