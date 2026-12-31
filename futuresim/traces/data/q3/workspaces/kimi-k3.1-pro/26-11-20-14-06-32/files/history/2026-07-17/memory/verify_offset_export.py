#!/usr/bin/env python3
"""Audit current accepted calls when a next_day response failure left the
submission date-index one day behind the market/article date.

Requires a precision-declared day.export_reconciliation policy. Compare the
immutable export's known prefix to the preceding audited day, and its exact
suffix to today's accepted changes. Never writes market.csv, predictions/,
or any forecast. This is NOT a substitute for missing accepted-call evidence.
"""
import csv,json,pathlib
ROOT=pathlib.Path('/agent/workspace'); MEM=ROOT/'memory'
state=json.loads((MEM/'daily_review_state.json').read_text())
date=state['current_simulation_date']; day=state['days'][date]
policy=day.get('export_reconciliation')
assert policy,'No declared export-offset policy; use verify_day.py normally'
assert not day.get('ready_to_advance'),'Finalize offset audit before declaring ready'
assert policy['source_simulation_date']=='2026-07-17' and date=='2026-07-18'
path=ROOT/'predictions'/f"{policy['source_simulation_date']}.json"
records=json.load(path.open())
prefix_count=policy['verified_prefix_count']; suffix=records[prefix_count:]
previous=json.loads((MEM/'changed_2026-07-17.json').read_text())
changes=json.loads((MEM/f'changed_{date}.json').read_text())
logs=json.loads((MEM/'submitted_from_agent_logs.json').read_text())
assert len(records)==prefix_count+len(changes),(len(records),prefix_count,len(changes))
assert not (ROOT/'predictions'/f'{date}.json').exists(),'New daily export now exists; reconcile both, do not ignore it'
for rec in records[:prefix_count]:
 q=str(rec['question_id'])
 assert q in previous and rec['outcomes']==previous[q]['after'],f'Previous immutable prefix changed at {q}'
assert len({str(r['question_id']) for r in records})==len(records),'Duplicate in export'
assert {str(r['question_id']) for r in suffix}==set(changes),'Suffix/changed qid mismatch'
for rec in suffix:
 q=str(rec['question_id']); p=rec['outcomes']
 assert p==changes[q]['after']==logs[q]['outcomes'],f'Accepted-call/export mismatch {q}'
 assert changes[q]['confirmation'],'Missing accepted result proof'
 assert 1<=len(p)<=5
 assert all(isinstance(v,(int,float)) and 0<=v<=1 for v in p.values())
 assert sum(p.values())<=1.000001
 assert not any(str(k).strip().lower() in {'','unknown','other','tbd','n/a'} for k in p)
rows={r['qid']:r for r in csv.DictReader((ROOT/'market.csv').open(encoding='utf-8'))}
active={q for q,r in rows.items() if r['is_resolved'].strip().lower()!='true'}
assert set(changes)<=active
assert all(rows[q]['my_prediction'] for q in active),'Active forecast coverage missing'
print(f'{date} OFFSET EXPORT VERIFIED: {prefix_count} unchanged prior prefix + {len(suffix)} new unique accepted records in {path.name}')
print(f'ACTIVE COVERAGE {len(active)}/{len(active)};RESOLVED {len(rows)-len(active)}')
print('Exact suffix/accepted-call/change agreement; immutable export untouched; no invented 18 file')
