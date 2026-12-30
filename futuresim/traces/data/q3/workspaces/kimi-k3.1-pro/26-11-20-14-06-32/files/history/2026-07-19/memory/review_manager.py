#!/usr/bin/env python3
"""Persistent review bookkeeping, independent of market.csv and predictions/.
Use after agents finish. Values describe research dates, not submission dates.
"""
import csv, json, pathlib, datetime, argparse
ROOT = pathlib.Path('/agent/workspace')
MEM = ROOT / 'memory'
DEFAULT_STATE = MEM / 'daily_review_state.json'
p = argparse.ArgumentParser()
p.add_argument('--state', type=pathlib.Path, default=DEFAULT_STATE)
p.add_argument('--mark-reviews', help='Sets last_review_date to state current_simulation_date for reviewed qids')
p.add_argument('--show-before', help='Print questions not reviewed since given YYYY-MM-DD')
a = p.parse_args()
state = json.load(a.state.open())
state.setdefault('last_review_date', {})
rows = list(csv.DictReader((ROOT / 'market.csv').open(encoding='utf-8')))
for q in {r['qid'] for r in rows}:
    state['last_review_date'].setdefault(q, '2026-06-24')
if a.mark_reviews:
    date = state['current_simulation_date']
    if a.mark_reviews != date:
        raise ValueError(f'--mark-reviews only writes logs for the current day {date}; never backdate bundled submissions over a historical audit.')
    day = state['days'][a.mark_reviews]
    # Reconstruct each date from its own day's reviews, not from the date
    # on which this current-day command happens to run.
    state['last_review_date'] = {}
    for review_date in sorted(state['days']):
        d = state['days'][review_date]
        for agent in d.get('review_agents', {}).values():
            for q in agent['qids']:
                state['last_review_date'][q] = max(
                    state['last_review_date'].get(q, '2026-06-24'), review_date
                )
    for r in rows:
        q = r['qid']
        state['last_review_date'].setdefault(q, '2026-06-24')
    cat_path = MEM / 'all_submissions_latest.json'
    logs_path = MEM / 'submitted_from_agent_logs.json'
    cat = json.load(cat_path.open())
    logs = json.load(logs_path.open())
    # Compare with the last verified accepted-call baseline, not potentially
    # stale display fields in market.csv. All current qids have a baseline.
    assert set(cat) == {r['qid'] for r in rows}
    before = {r['qid']: cat[r['qid']]['outcomes'] for r in rows}
    changed = []
    for q, item in logs.items():
        pred = item['outcomes']
        assert q in before and 0 < len(pred) <= 5
        assert all(isinstance(v,(int,float)) and 0 <= v <= 1 for v in pred.values())
        assert sum(pred.values()) <= 1.000001
        assert not any(str(k).strip().lower() in {'unknown','other','tbd','n/a',''} for k in pred)
        cat[q]['outcomes'] = pred
        cat[q]['last_research_agent'] = item['agent']
        if pred != before[q]:
            changed.append(q)
    # Store exact current-date evidence, not an altered read-only submission export.
    (MEM / f'changed_{date}.json').write_text(json.dumps({q:{
        'before': before[q], 'after': logs[q]['outcomes'],
        'confirmation': logs[q]['tool_result'] } for q in changed},
        ensure_ascii=False, indent=2), encoding='utf-8')
    cat_path.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding='utf-8')
    if changed:
        day['updated_qids'] = sorted(set(day.get('updated_qids',[])) | set(changed))
    reviewed = set().union(*(set(agent['qids']) for agent in day.get('review_agents', {}).values()))
    day['unchanged_after_targeted_review'] = sorted(reviewed - set(day['updated_qids']))
    day['ready_to_advance'] = True
    print('Changed', len(changed), changed)
    print('Reviewed', len(reviewed), 'unchanged', len(reviewed-set(changed)))
if a.show_before:
    cutoff = a.show_before
    active = [r for r in rows if r['is_resolved'].lower() != 'true']
    for r in sorted(active, key=lambda x:(state['last_review_date'].get(x['qid'],''),x['resolution_date'])):
        q = r['qid']
        if state['last_review_date'].get(q,'') <= cutoff:
            print(q, state['last_review_date'].get(q,''), r['resolution_date'], r['title'])
a.state.write_text(json.dumps(state, indent=2), encoding='utf-8')
