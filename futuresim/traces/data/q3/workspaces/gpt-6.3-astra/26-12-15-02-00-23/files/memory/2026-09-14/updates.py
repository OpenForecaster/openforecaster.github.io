"""Small probability changes, September 14. Multipliers are subjective likelihood
ratios for selected news, including an explicit category for unlisted answers.
They are sensitivity assumptions, not estimated from historical outcomes.
"""
import csv,json
from pathlib import Path
import numpy as np
p=Path(__file__).parent
records={r['qid']:json.loads(r['my_prediction']) for r in csv.DictReader(open(p/'market_status.csv' if (p/'market_status.csv').exists() else 'market.csv')) if r['is_resolved']=='False'}
def norm(a):return a/sum(a)
def update(qid,factors,mix=(.22,.55,.23)):
    before=records[str(qid)]
    assert len(factors)==len(before)+1
    base=np.array([*before.values(),1-sum(before.values())])
    adjusted=[norm(base*np.array(factors)**k) for k in [.35,1,1.51]]
    result=np.average(adjusted,axis=0,weights=mix)
    print(qid,dict(zip(before,result.round(4))))
# Nigerian Mining Marshals nationwide operations have increased, with a named
# commander. No link to the particular deaths yet. Avoid overconfidence on
# current office holders given the gap in local reporting.
update(660356,[.965,.99,.98,.90,2.1,1.09])
# Aid warning from IOM plus Sudanese-led language in UNGA preparation.
# A Yemen-specific joint appeal at the 2025 session remains relevant.
update(101639,[1,1.64,.94,.85,.85,.90])
# Senate ethics work by Tillis and fresh Russia-related focus of coverage.
update(934953,[1.44,1.08,1.0,1.13,.77,.94])
# Increased likelihood incumbent counts if no sportswear deal announced.
update(729308,[1.105,.99,.97,.95,.94,1])
# Lee Young-jun absent at least for group match 1. Some risk to the Korean
# team winning group D. His planned arrival is before the knockouts.
update(889545,[.918,1.012,1.,1.056,1.,1.04])
# FAI reporting no players have opted out as of Sep 14.
update(158157,[.985,1.017,1.002,1.])
# A Saudi warning had already been delivered by Pakistan, but the wording
# of the forecast refers to a private request following a Saudi appeal.
# Allow both a follow-up to the earlier warning and an independent request.
# AP on China's criticism on Sep 14 raises the second possibility.
# Pakistan, China, Turkey, Oman, Russia, residual.
old=np.array([.95,.023,.013,.007,.004,.003])
separate=np.array([.184,.699,.042,.033,.026,.016])
for later in [.54,.70,.82]:
    print('56802',later,((1-later)*old+later*separate).round(4))
