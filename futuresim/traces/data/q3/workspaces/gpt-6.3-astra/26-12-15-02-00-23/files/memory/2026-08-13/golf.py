"""Estimate latent stroke strength from full-field odds, then condition on the partial leaderboard.
CBS FanDuel August 12. AP via PGA Tour, CBS Sports, Bleacher Report August 13.
Missing Thursday scores are imputed by rank using noisy strength and the reported score counts.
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
    rng=np.random.default_rng(20260813)
    # A common mean plus independent standard deviation of sd for each round.
    per=mu*sd/2
    known={65:['Jordan Spieth','Michael Kim','Michael Thorbjornsen','Kurt Kitayama','Jake Knapp'],
           66:['Tommy Fleetwood','Hideki Matsuyama','Adam Scott','Gary Woodland'],
           68:['Scottie Scheffler'],71:['Jackson Koivun'],74:['Rory McIlroy'],82:['Robert MacIntyre']}
    unknown=np.array([i for i,name in enumerate(names) if not any(name in v for v in known.values())])
    first=np.zeros((n,len(names)))
    for s,people in known.items():
        for name in people:first[:,names.index(name)]=s
    # AP has 7 at 66 and 4 at 67, Scheffler T17. Other scores estimated with 74 second-last.
    scores=np.repeat(np.arange(66,74),[3,4,10,10,11,8,6,len(unknown)-52])
    first[:,unknown]=scores[np.argsort(np.argsort(rng.normal(size=(n,len(unknown)))-per[unknown]/sd,axis=1),axis=1)]
    update=news*(69.5-first-per)
    update[:,names.index('Michael Thorbjornsen')]-=.18 # AFP reports illness
    total=first-3*(per+update)+np.sqrt(3)*sd*rng.normal(size=first.shape)
    pr=np.bincount(total.argmin(1),minlength=len(names))/n
    print('SD',sd,'form update',news, {names[i]:round(pr[i],4) for i in np.argsort(-pr)[:10]})
for sd,news in [(2.55,0),(2.74,.04),(2.95,.07)]:outcome(sd,news)
