#!/usr/bin/env python3
"""Validate a current day's immutable prediction export against accepted updates.
Run after collect_agent_results.py and review_manager.py --mark-reviews DATE.
Never edits market.csv, predictions, or accepted forecast calls.
"""
import argparse, csv, json, pathlib, collections

ROOT = pathlib.Path('/agent/workspace')
parser = argparse.ArgumentParser()
parser.add_argument('--date')
args = parser.parse_args()
state = json.loads((ROOT/'memory/daily_review_state.json').read_text())
date = args.date or state['current_simulation_date']
assert date == state['current_simulation_date'], 'Audit only the current simulated day'
assert state['days'][date].get('ready_to_advance'), 'Reviews are not finalized'
rows = {r['qid']: r for r in csv.DictReader((ROOT/'market.csv').open(encoding='utf-8'))}
active = {q for q, r in rows.items() if r['is_resolved'].strip().lower() != 'true'}
changed = json.loads((ROOT/'memory'/f'changed_{date}.json').read_text())
logs = json.loads((ROOT/'memory/submitted_from_agent_logs.json').read_text())
records = json.loads((ROOT/'predictions'/f'{date}.json').read_text())
byq = collections.defaultdict(list)
for record in records:
    assert set(record) >= {'question_id', 'outcomes'}, record
    byq[str(record['question_id'])].append(record['outcomes'])
errors = []
assert set(byq) == set(changed), f'Export/change disagreement: {set(byq)^set(changed)}'
for q, versions in byq.items():
    if len(versions) != 1:
        errors.append(f'{q}: {len(versions)} same-day records; inspect before advancing')
        continue
    pred = versions[0]
    if q not in active:
        errors.append(f'{q}: not active')
    if pred != changed[q]['after'] or pred != logs[q]['outcomes']:
        errors.append(f'{q}: export/accepted-call mismatch')
    if not isinstance(pred, dict) or not 1 <= len(pred) <= 5:
        errors.append(f'{q}: invalid outcome count')
        continue
    if not all(type(v) in (int, float) and 0 <= v <= 1 for v in pred.values()):
        errors.append(f'{q}: numeric probability outside [0,1]')
    if sum(pred.values()) > 1.000001:
        errors.append(f'{q}: total probability > 1')
    invalid = {'', 'unknown', 'other', 'tbd', 'n/a'}
    if any(str(k).strip().lower() in invalid for k in pred):
        errors.append(f'{q}: forbidden placeholder')
assert not errors, '; '.join(errors)
missing = [q for q in active if not rows[q]['my_prediction']]
assert not missing, f'Active qids without forecasts: {missing}'
print(f'{date} EXPORT VERIFIED: {len(records)} records / {len(byq)} unique qids')
print(f'ACTIVE COVERAGE: {len(active)}/{len(active)}; RESOLVED: {len(rows)-len(active)}')
print('Exact accepted-call match; no same-day duplicates; outcomes and probabilities valid')
