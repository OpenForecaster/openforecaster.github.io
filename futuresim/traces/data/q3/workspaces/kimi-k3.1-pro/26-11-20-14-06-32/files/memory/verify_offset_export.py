#!/usr/bin/env python3
"""Audit the exact immutable export segments after the Jul17->18 response failure.

The failed return partially loaded Jul18 data but left subsequent submission and
search date indexes at Jul17. The later one-call recovery confirmed Jul18; new
submissions might appear in the proper current-date file. Compare the known
unchanged prefix, pre-recovery suffix, and any proper-date records to accepted
calls. Never write market.csv, predictions/, or forecasts. This is not a
substitute for missing accepted-call evidence.
"""
import csv,json,pathlib
ROOT=pathlib.Path('/agent/workspace'); MEM=ROOT/'memory'
state=json.loads((MEM/'daily_review_state.json').read_text())
date=state['current_simulation_date']; day=state['days'][date]
policy=day.get('export_reconciliation')
assert policy,'No declared export-offset policy; use verify_day.py normally'
assert not day.get('ready_to_advance'),'Finalize offset audit before declaring ready'
assert policy['source_simulation_date']=='2026-07-17' and date=='2026-07-18'
prefix_count=policy['verified_prefix_count']
source_path=ROOT/'predictions'/f"{policy['source_simulation_date']}.json"
current_path=ROOT/'predictions'/f'{date}.json'
source=json.load(source_path.open())
current=json.load(current_path.open()) if current_path.exists() else []
prefix,suffix=source[:prefix_count],source[prefix_count:]
previous=json.loads((MEM/'changed_2026-07-17.json').read_text())
changes=json.loads((MEM/f'changed_{date}.json').read_text())
logs=json.loads((MEM/'submitted_from_agent_logs.json').read_text())
for rec in prefix:
 q=str(rec['question_id'])
 assert q in previous and rec['outcomes']==previous[q]['after'],f'Prior immutable prefix changed at {q}'
for label,records in [('prior source',source),('proper-date',current)]:
 assert len({str(r['question_id']) for r in records})==len(records),f'Duplicate in {label}'
late={str(r['question_id']) for r in suffix}
now={str(r['question_id']) for r in current}
assert late.isdisjoint(now),f'qids duplicated across offset/proper-date records: {late&now}'
assert late|now==set(changes),f'Export/change qid mismatch: {(late|now)^set(changes)}'
assert len(suffix)==len(late)
for rec in suffix+current:
 q=str(rec['question_id']); p=rec['outcomes']
 assert p==changes[q]['after']==logs[q]['outcomes'],f'Accepted-call/export mismatch {q}'
 assert changes[q]['confirmation'],f'Missing accepted result proof {q}'
 assert 1<=len(p)<=5
 assert all(type(v) in (int,float) and 0<=v<=1 for v in p.values())
 assert sum(p.values())<=1.000001
 assert not any(str(k).strip().lower() in {'','unknown','other','tbd','n/a'} for k in p)
rows={r['qid']:r for r in csv.DictReader((ROOT/'market.csv').open(encoding='utf-8'))}
active={q for q,r in rows.items() if r['is_resolved'].strip().lower()!='true'}
assert set(changes)<=active
assert all(rows[q]['my_prediction'] for q in active),'Active forecast coverage missing'
print(f'{date} OFFSET EXPORT VERIFIED: original prefix {len(prefix)} + offset suffix {len(suffix)} in {source_path.name} + {len(current)} proper-date records')
print(f'ACTIVE COVERAGE {len(active)}/{len(active)}; RESOLVED {len(rows)-len(active)}')
print('Exact accepted-call/change/export agreement; immutable exports untouched')
