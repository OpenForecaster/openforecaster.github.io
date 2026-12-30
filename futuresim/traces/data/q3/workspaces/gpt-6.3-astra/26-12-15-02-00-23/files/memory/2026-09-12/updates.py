"""Re-estimate Madrid, Manchester, US Open and Budapest after Saturday news."""
from pathlib import Path
import math
import numpy as np
past=Path(__file__).parent.parent
b=(past/'2026-09-10/tennis.py').read_text()
exec(b[b.index('def implied'):b.index('def title')])
# Collapse VSiN, ESPN and RotoWire quotes from the same oddsmaker.
dk=(implied(150,123)+implied(152,124))/2
book=.45*dk+.30*implied(146,122)+.25*implied(152,126)
# 5-0 record, first final for Shelton, who has recently improved his return.
# Hard-court season win percentages suggest a close match excluding head-to-head.
independent=np.average([.548,.633,.701],weights=[.33,.47,.20])
print('Zverev market, independent, blended',book,independent,.76*book+.24*independent)
b=(past/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
# Small changes for Doku missing and O'Reilly's availability, while
# Rashford is fit for United but Baleba and Amad remain unavailable.
city=np.array([.463,.286,.251])+soccer(1.656,1.278)-soccer(1.665,1.272)
print('City United draw',(.53*np.array([.442,.316,.242])+.47*city).round(4))
# Mbappe double and assist at home against a weaker side.
print('Real Atletico draw',(np.array([.457,.279,.264])+soccer(1.6,1.182)-soccer(1.55,1.176)).round(4))
# Use Snai and Betpassion prices via Agipro, and The Lines for US markets.
# The two tail entries are estimated prices for Piastri and rest of field.
drivers=['Norris','Antonelli','Verstappen','Hamilton','Leclerc','Russell','Piastri','rest']
def adjust(a):
    p=1/np.array(a)
    k=1.
    while sum(p**k)>1:k+=.0002
    return .44*norm(p)+.56*norm(p**k)
it=adjust([2.50,2.25,7.50,9,12,16,30,37])
us=adjust([2.45,2.45,8,9,12,16,30,37])
odds=.44*it+.56*us
# Order from grid. First case strong benefit to pole, second a strategic
# race with Mercedes faster, third a highly interrupted race.
sim=np.average([norm([.542,.281,.07,.040,.026,.027,.009,.005]),
                norm([.256,.413,.123,.064,.043,.073,.019,.009]),
                norm([.235,.282,.127,.106,.092,.084,.042,.032])],
                axis=0,weights=[.44,.36,.20])
print('Madrid market',odds.round(3),'scenarios',sim.round(3))
print('Combined',dict(zip(drivers,(.62*odds+.38*sim).round(4))))
# Change from Sep 7 model of the 200m. Bednarek ran 9.85 in Saturday's
# 100 after 19.62 twice. Update health/form, allow some extra fatigue risk.
b=(past/'2026-09-07/budapest.py').read_text()
exec(b[b.index("names=['Bednarek'"):b.index('runs=[]',b.index("names=['Bednarek'"))])
rng=np.random.default_rng(20260912)
n=96000
def sprint(delta,drag,exit_prob):
    arr=[]
    for sigma in [.105,.134,.162]:
        day=mu+rng.normal(size=(n,len(mu)))*sigma*.68
        day[:,0]-=delta
        day[:,[0,3]]+=(rng.random((n,2))<[drag,.146])*.135
        drop=np.full(len(mu),.027)
        drop[0]=exit_prob
        day[rng.random(day.shape)<drop]+=2
        semi=day+rng.normal(size=day.shape)*sigma*.88
        final=day+rng.normal(size=day.shape)*sigma*.82
        final[np.arange(n)[:,None],semi.argsort(axis=1)[:,8:]]=99.
        arr.append(np.bincount(final.argmin(1),minlength=len(mu))/n)
    return np.average(arr,axis=0,weights=[.23,.54,.23])
before=sprint(0,.146,.027)
runs=np.array([sprint(.014,.25,.037),sprint(.032,.16,.017),sprint(.052,.109,.013)])
after=np.average(runs,axis=0,weights=[.25,.50,.25])
print('Bednarek scenarios',runs[:,0].round(4))
for i,p in [(0,.552),(3,.151),(1,.103),(8,.052),(5,.046)]:
    print(names[i], round(before[i],4), round(after[i],4), round(p+.89*(after[i]-before[i]),4))
# Baku. Favor Norris and Verstappen slightly following Saturday's one-lap
# performance but allow for the greater importance of straight-line speed.
# Carry over remaining odds from the 6 September model.
b=(past/'2026-09-06/sport.py').read_text()
exec(b[b.index("names="):b.index("    print(name,dict")])
baku=norm(prior*factors)
ratio=np.array([1.019,.94,.936,.975,1.151,.963,1.107,1.])
print('Baku',dict(zip(names,norm(baku*ratio**.82).round(4))))
