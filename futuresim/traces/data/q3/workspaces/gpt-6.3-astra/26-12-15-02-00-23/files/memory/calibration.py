"""Audit top-choice calibration across the recorded resolutions. Rerun after exporting scores.
Use final matched probability to allow for aliases accepted by the judge.
This is final-day accuracy conditional on resolution, distinct from the total-market metric.
"""
import csv
from pathlib import Path
from statistics import mean
from math import sqrt
from collections import Counter
ledger=[]
for f in sorted(Path(__file__).parent.glob('????-??-??/resolutions.csv')):
    with f.open(encoding='utf-8-sig') as file:
        for r in csv.DictReader(file):
            if not r['Final favorite probability']:continue
            fav=float(r['Final favorite probability'])
            actual=float(r['Final probability assigned to outcome'])
            hit=(fav==actual)
            ledger.append((r['Question ID'],fav,actual,hit,float(r['Final Brier skill score'])))
assert len({r[0] for r in ledger})==len(ledger)
print('Adjudicated forecasts',len(ledger),'top matches',sum(x[3] for x in ledger),'expected',round(sum(x[1] for x in ledger),2))
print('Top probability range | Count | Mean probability | Win rate | 95% Wilson interval | Mean skill')
for a,b in [(0,.25),(.25,.5),(.5,.7),(.7,.9),(.9,1.001),(0,1.001)]:
    group=[x for x in ledger if a<=x[1]<b]
    if not group:continue
    n=len(group)
    p=mean(x[1] for x in group)
    y=mean(x[3] for x in group)
    z=1.96
    mid=(y+z*z/2/n)/(1+z*z/n)
    half=(z*sqrt(y*(1-y)/n+z*z/(4*n*n)))/(1+z*z/n)
    print(f'{a:.0%}–{b:.0%} | {n} | {p:.1%} | {y:.1%} | {mid-half:.1%} to {mid+half:.1%} | {mean(x[4] for x in group):.3f}')
print('Missed despite >=90%:',[q for q,p,_,y,_ in ledger if p>=.9 and not y])
