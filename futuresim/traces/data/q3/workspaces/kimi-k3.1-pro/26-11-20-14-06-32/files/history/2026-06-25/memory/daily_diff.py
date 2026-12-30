#!/usr/bin/env python3
"""Read-only daily comparison of market snapshots and the logged forecast catalog.
Run from /agent/workspace after the market refreshes. Does not edit market.csv or predictions/.
"""
import ast, csv, json, pathlib, sys
ROOT = pathlib.Path('/agent/workspace')
MEM = ROOT / 'memory'
rows = list(csv.DictReader((ROOT / 'market.csv').open(encoding='utf-8')))
byq = {r['qid']: r for r in rows}
catalog_path = MEM / 'all_submissions_latest.json'
old = json.load(catalog_path.open(encoding='utf-8')) if catalog_path.exists() else {}
active = [r for r in rows if r['is_resolved'].strip().lower() != 'true']
resolved = [r for r in rows if r['is_resolved'].strip().lower() == 'true']

def structured(value):
    if not isinstance(value, str) or not value.strip():
        return value
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        try:
            return ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return value

def probs(value):
    value = structured(value)
    if isinstance(value, dict):
        # Market format is commonly the distribution itself, sometimes wrapped.
        inner = value.get('outcomes')
        if isinstance(inner, dict):
            value = inner
        if value and all(isinstance(v, (float, int)) for v in value.values()):
            return value
    return None

print(f'SNAPSHOT: {len(rows)} total, {len(active)} active, {len(resolved)} resolved')
blank = [r for r in active if not structured(r.get('my_prediction'))]
logged_missing = [r for r in active if r['qid'] not in old]
for r in resolved:
    if r.get('ground_truth'):
        print(f"RESOLVED {r['qid']} {r['ground_truth']} | {r['title']}")
print(f'ACTIVE WITHOUT MARKET FORECAST: {len(blank)}')
for r in blank:
    print('MISSING MARKET', r['qid'], r['title'])
print(f'ACTIVE NOT IN LOCAL FORECAST CATALOG: {len(logged_missing)}')
for r in logged_missing:
    print('NOT CATALOGED', r['qid'], r['title'])
new_q = [r['qid'] for r in rows if r['qid'] not in old]
print(f'NEW OR CHANGED QUESTION IDS: {new_q}')

# Title-invariant or criteria-invariant changes must not accidentally become untracked.
for q, r in byq.items():
    if q in old:
        pred = probs(r.get('my_prediction'))
        if pred is not None and pred != old[q].get('outcomes'):
            print('MARKET DIFFERS FROM CATALOG', q, 'market=', pred, 'catalog=', old[q]['outcomes'])

if '--full' in sys.argv:
    print('\nACTIVE BY ADVERTISED RESOLUTION DATE:')
    for r in sorted(active, key=lambda x: x['resolution_date']):
        p = probs(r.get('my_prediction')) or old.get(r['qid'], {}).get('outcomes')
        print(r['qid'], r['resolution_date'], r['title'], '\n ', p)

# Save only immutable read-only-derived data so the next day can compare snapshots.
if '--archive' in sys.argv:
    date = sys.argv[sys.argv.index('--archive') + 1]
    target = MEM / f'market_{date}.csv'
    if target.exists():
        print('REFUSING TO OVERWRITE SNAPSHOT', target)
    else:
        target.write_text((ROOT / 'market.csv').read_text(encoding='utf-8'), encoding='utf-8')
        print('Archived read-only-derived snapshot to', target)

# These searches are suggestions, not permission to use news searches indiscriminately.
if '--watch' in sys.argv:
    terms = {
        'world cup': 'World Cup fixtures/standings/appointments',
        'wimbledon': 'Wimbledon draw, injuries, results',
        'formula one': 'F1 standings, sessions, announcements',
        'grand prix': 'GP sessions and standings',
        't20': 'T20 fixtures and individual records',
        'commonwealth': 'Commonwealth Games draw/form',
        'asian games': 'Asian Games entries, draws, results',
        'fomc': 'Fed voter signals and policy',
        'typhoon': 'storm tracks and warnings',
    }
    matches = {}
    for r in active:
        txt = (r['title'] + ' ' + (r.get('background') or '')).lower()
        for key, label in terms.items():
            if key in txt:
                matches.setdefault(label, []).append(r['qid'])
    print('\nREVIEW CLUSTERS:')
    for label, qids in matches.items():
        print(label, len(qids), ' '.join(qids))
