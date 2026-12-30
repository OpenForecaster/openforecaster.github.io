"""Revisions conditional on news up to 16 September. Probabilities for
unobserved scenarios and effect magnitudes are judgments, not reported data.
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
# PSA. Both safely in the semis. Orfi has Hutton. El Hammamy has a
# walkover but also the more serious opponent in Sivasangari. Walkovers
# in both halves of the latter match limit the edge of extra rest.
def squash(o,h,final,vs_siva):
    wins=o*(h*final+(1-h)*vs_siva)
    better_round=o*(1-h)+o*h*final
    return np.array([wins,better_round,better_round+.5*(1-h)*(1-o)])
possible=np.array([squash(.84,.72,.49,.695),squash(.89,.66,.55,.735),squash(.79,.80,.43,.65)])
p=np.average(possible,axis=0,weights=[.5,.25,.25])
print('Orfi title, finishes ahead, half tiebreak',p.round(4),'rank 1',round(np.average(p,weights=[.45,.46,.09]),4))
# Asian Games squash. Rachel Arnold beat El Sherbini but lost to Hutton.
# Singles roster uncertainty and a walkover in Sivasangari's QF limit effects.
update(556932,[1.12,.97,.99,1.64,.95,1])
# Sindhu. Round probabilities conditional on being in the competition.
# Fitter and likely higher-seeded, but not yet seen an official bracket.
# The Times mentions An as a barrier to a medal, not a confirmed QF opponent.
def draw(first,r16,qf,sf):
    q=first*r16
    return np.array([q*(1-qf),first*(1-r16),q*qf*(1-sf),q*qf*sf,1-first])
s=np.average([draw(.978,.854,.135,.38),draw(.954,.742,.453,.32),draw(.943,.688,.476,.32)],axis=0,weights=[.285,.49,.225])
print('Sindhu QF R16 SF F R32',(.997*s).round(4))
# Madrid. Atletico routed Osasuna with Alvarez absent, David scoring
# and creating. Little extra defensive credit for a home shutout.
b=(folder.parent/'2026-09-06/sport.py').read_text()
exec(b[b.index('def soccer'):b.index('for label,prior')])
p=np.array([.471,.27,.259])
d=soccer(1.583,1.249)-soccer(1.61,1.182)
print('Real Atletico draw',(p+d).round(4))
# Replacement implements confirmed and an optimistic Reuters preview
# for Nadeem. Place most weight on current measured performances.
update(695205,[1.052,1.283,.985,.99,1])
# Irish Times 796 specifically names Lekjaa. Party victory uncertain.
update(935351,[1.59,1.02,.939,.91,.94,1.])
# Sharma retained, Jadeja recalled after missing two series. A new
# interview now more likely for both. No retirement declaration identified.
update(540490,[.98,1.31,2.1,.76,.53,.9])
