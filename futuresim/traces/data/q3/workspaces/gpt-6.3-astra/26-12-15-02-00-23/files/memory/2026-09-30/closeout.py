"""Reconcile the complete set of dated results with the final market and prediction logs."""
import csv,json
from collections import defaultdict
from decimal import Decimal as D
from pathlib import Path
from shutil import copyfile
home=Path(__file__).parent
files=sorted(Path('predictions').glob('*.json'))
market={q['qid']:q for q in csv.DictReader(open('market.csv'))}
assert len(market)==252 and all(q['is_resolved']=='True' for q in market.values())
subs=defaultdict(list)
for f in files:
    for s in json.loads(f.read_text(),parse_float=D):
        q=s['question_id']
        assert f.stem<market[q]['resolution_date']
        p=s['outcomes']
        assert 1<=len(p)<=5 and min(p.values())>0 and sum(p.values())<=1
        subs[q].append((f.stem,p))
assert len(subs)==251 and set(market)-set(subs)=={'126882'}
results={}
for f in sorted(home.parent.glob('????-??-??/resolutions.csv')):
    with f.open(encoding='utf-8-sig') as file:
        for r in csv.DictReader(file):
            q=r['Question ID']
            assert q not in results and f.parent.name==market[q]['resolution_date']
            results[q]=r
assert set(results)==set(market)
total=D(0)
tw=D(0)
hits=0
n=0
rows=[]
for q,r in results.items():
    entry=market[q]
    count=len(subs.get(q,[]))
    n+=count
    tw+=D(r['Time-weighted score'])
    out=[q,entry['resolution_date'],entry['title']]
    if count:
        date,p=subs[q][-1]
        assert p==json.loads(entry['my_prediction'],parse_float=D) and date==entry['my_prediction_date']
        assert entry['ground_truth']==r['Outcome']
        top=max(p,key=p.get)
        assert sum(u==p[top] for u in p.values())==1
        assert p[top]==D(r['Final favorite probability']) and r['Final favorite']==top
        assigned=D(r['Final probability assigned to outcome'])
        assert assigned==0 or assigned in p.values()
        skill=2*assigned-sum(u*u for u in p.values())
        assert abs(skill-D(r['Final Brier skill score']))<=D('.0051')
        total+=skill
        hit=p[top]==assigned
        hits+=int(hit)
        out.extend([subs[q][0][0],date,count,top,p[top],r['Outcome'],assigned,'Correct' if hit else 'Miss',skill,r['Time-weighted score'],r.get('Scoring note',''),r.get('Source','')])
    else:
        assert D(r['Time-weighted score'])==D(r['Final Brier skill score'])==0 and not entry['my_prediction']
        out.extend(['','',0,'','','','','Unforecast',0,0,'No forecast was submitted. The outcome is omitted.',''])
    rows.append(out)
fields=['Question ID','Resolution date','Question','First forecast date','Last forecast date','Dated submissions','Final favorite','Final favorite probability','Outcome','Probability credited to outcome','Top pick','Final Brier skill','Time-weighted score (rounded)','Scoring note','Source for note']
assert (hits,n)==(147,2264) and round(total/len(market),3)==D('.422')
assert all(len(row)==len(fields) for row in rows)
f=home/'forecast-results-2026-09-30.csv'
with f.open('w',encoding='utf-8-sig',newline='') as h:
    writer=csv.writer(h)
    writer.writerow(fields)
    writer.writerows(rows)
dest=Path('/mnt/data')/f.name
copyfile(f,dest)
with dest.open(encoding='utf-8-sig') as h:
    check=list(csv.DictReader(h))
    assert len(check)==len(market)==len({r['Question ID'] for r in check})
    assert sum(r['Top pick']=='Correct' for r in check)==hits and sum(D(r['Time-weighted score (rounded)']) for r in check)==tw
print('Questions',len(market),'forecast',len(subs),'logs',len(files),'submissions',n,'top matches',hits,'accuracy',hits/len(market))
print('Brier skill',total/len(market),'sum rounded TW',tw,'official TW',6108.00)
print('Verified',dest)
