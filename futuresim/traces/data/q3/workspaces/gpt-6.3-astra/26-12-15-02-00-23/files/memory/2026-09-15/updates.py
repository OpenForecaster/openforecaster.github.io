"""Use two independent Campeones Cup 1X2 boards, final score scenarios,
and small changes where new evidence is suggestive. Assumptions other than
published prices/results are judgment calls, with exponents varied.
"""
import numpy as np, math,csv,json
from pathlib import Path
folder=Path(__file__).parent
records={r['qid']:json.loads(r['my_prediction']) for r in csv.DictReader(open(folder/'market_status.csv' if (folder/'market_status.csv').exists() else 'market.csv')) if r['is_resolved']=='False'}
def norm(a):return a/sum(a)
def update(qid,factors,mix=(.22,.55,.23)):
    before=records[str(qid)]
    assert len(factors)==len(before)+1
    base=np.array([*before.values(),1-sum(before.values())])
    adjusted=[norm(base*np.array(factors)**k) for k in [.35,1,1.51]]
    result=np.average(adjusted,axis=0,weights=mix)
    print(qid,dict(zip(before,result.round(4))))
# Normalize prices proportionally and by a power to remove bookmaker margin.
def fair(odds):
    p=1/np.array(odds)
    lo,hi=.8,1.7
    for _ in range(50):
        mid=(lo+hi)/2
        if sum(p**mid)>1:lo=mid
        else:hi=mid
    return (norm(p)+norm(p**mid))/2
one,two=fair([2.28,3.75,2.90]),fair([2.35,3.85,2.90])
miami=.5*(one+two)
print('Miami draw Cruz Azul',one.round(4),two.round(4))
# Anchor on the books. Small weight on SI's probabilities and the prior,
# allowing for Miami's recent results and a coach with little training time.
for shootout in [.46,.50,.54]:
    m=miami[0]+shootout*miami[1]
    si=(45+shootout*24)/101
    print('Miami',shootout,round(m,4),round(.77*m+.06*si+.17*.511,4))
# Current NGO requests and Yemen access crisis. Previous Sudan warning
# reinforced at UN News, but primarily an IOM statement.
update(101639,[1.31,1.02,.96,.96,.96,.95])
# Korea routed Qatar 4-1. Key opening result in a group with two games.
update(889545,[1.33,.99,1.,.876,1.,.968])
# Madrid struggled to defend a 2-goal lead vs bottom team. Mbappe fit,
# Bellingham rested. Small transfer to the derby, mainly on defense.
b=(folder.parent/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
p=np.array([.48,.2595,.2605])
d=soccer(1.61,1.182)-soccer(1.604,1.135)
print('Real Atletico draw',(p+d).round(4))
# Germany. Limited read-through from World Athletics awarding Munich 2031.
update(944956,[1.154,1.,1.,1.])
# Airline damage to competition implements. No injury and time for replacement.
update(695205,[.884,1,1,1,1])
# Parliament. Name-specific immunity report for Hanko, travel complaint
# against Szijjarto but unclear that it could reach parliament in a week.
# Scenarios in order Hanko, Szijjarto, Lazar, no qualifying minister, Gulyas, rest.
h=np.array([[.73,.08,.063,.071,.02,.036],
            [.245,.391,.142,.093,.05,.079],
            [.16,.153,.213,.275,.083,.116]])
print('Hanko Szijjarto Lazar None Gulyas remainder',np.average(h,axis=0,weights=[.49,.29,.22]).round(4))
