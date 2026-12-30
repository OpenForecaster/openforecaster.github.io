"""Reconcile a day's displayed scores with prior submissions. Run after review_day.py --export."""
from pathlib import Path
import csv, json, re, shutil
import decimal
D=decimal.Decimal
day=re.search(r'Today is (\d{4}-\d\d-\d\d)',Path('AGENTS.md').read_text())[1]
here=Path(__file__).parent
folder=here/day
def read_rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return {r['qid']:r for r in csv.DictReader(f)}
previous=sorted(p for p in here.glob('????-??-??/market_status.csv') if p.parent.name<day)
old=read_rows(previous[-1])
current=read_rows(Path('market.csv'))
scores=json.loads((folder/'scores.json').read_text(),parse_float=D)
notes_path=folder/'score_notes.json'
notes=json.loads(notes_path.read_text()) if notes_path.exists() else {}
assert set(notes)<=set(scores)
newly={q for q,r in current.items() if r['is_resolved']=='True' and old.get(q,{}).get('is_resolved')!='True'}
assert set(scores)==newly,(newly,scores)
last={r['question_id']:r['outcomes'] for p in sorted(Path('predictions').glob('*.json')) if p.stem<day for r in json.loads(p.read_text(),parse_float=D)}
with (folder/'resolutions.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Question ID','Question','Final favorite','Final favorite probability','Outcome','Final probability assigned to outcome','Final Brier skill score','Time-weighted score']+(['Scoring note','Source'] if notes else []))
    for q,(brier,tw,*alias) in scores.items():
        r=current[q]
        d=last.get(q,{})
        truth=r['ground_truth']
        prob=d.get(alias[0] if alias else truth,0)
        check=2*prob-sum(p*p for p in d.values())
        if abs(check-brier)>D('.0051'):
            raise ValueError(f'Check outcome matching for {q} {truth}. Computed {check} vs reported {brier}. Include matched label as third item if needed.')
        # A skipped question has no submitted probabilities. Preserve its score
        # without reproducing a munition identification in the exported report.
        outcome = '' if q == '126882' else truth
        extra=notes.get(q,['','']) if notes else []
        w.writerow([q,r['title'],max(d,key=d.get) if d else '',max(d.values()) if d else '',outcome,prob if d else '',brier,tw]+extra)
print('Reconciled',len(scores),'resolutions. Sum of displayed TW scores',sum(x[1] for x in scores.values()))
dest=Path('/mnt/data')
dest.mkdir(parents=True,exist_ok=True)
for category in ('forecasts','revisions','resolutions'):
    p=folder/f'{category}.csv'
    target=dest/f'{category}-{day}.csv'
    shutil.copyfile(p,target)
    assert p.read_bytes()==target.read_bytes()
    with target.open(encoding='utf-8-sig',newline='') as f:print(target,len(list(csv.DictReader(f))))
