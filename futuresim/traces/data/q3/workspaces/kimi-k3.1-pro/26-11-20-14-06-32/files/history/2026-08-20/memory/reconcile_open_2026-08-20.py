"""Reconcile one authorized Aug19->20 transition; zero forecast/search/clock APIs."""
from pathlib import Path
import json,math,sys,hashlib,argparse
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-20';PREV='2026-08-19'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);state=json.loads((m/'daily_review_state.json').read_text())
assert hashlib.sha256(bb).hexdigest()=='0887b9e3c8774fb1f0b25965209cb6dc711ee45fae1637a62280a53a950ad057'
assert state['current_simulation_date']==PREV and state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==116 and len(resolved)==136 and not v['errors'] and set(a)==set(v['forecasts'])
assert all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' for r in resolved.values())
incoming={str(r['qid']):r for r in base['opening_records']};old={str(r['qid']) for r in base['resolved_baseline']};new=set(resolved)-old
expected={'225772':'Tottenham Hotspur','764491':'Aisha Wahab','846721':'Ruben Rocha Moya','855662':'US Open','916964':'Hezbollah'}
server={'225772':(.98,96.48),'764491':(.88,96.78),'846721':(-.79,-78.61),'855662':(.94,17.71),'916964':(-.04,-3.66)}
assert new==set(expected) and len(incoming)==121 and len(old)==131 and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 assert resolved[q]['ground_truth']==truth
 f=incoming[q]['forecast'];ss=math.fsum(float(x)**2 for x in f.values());literal=2*f[truth]-ss if truth in f else -ss
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_ground_truth_key_match':truth in f,'literal_closing_brier':literal,'frozen_forecast_source':incoming[q]['forecast_source'],'server_displayed_closing_brier':server[q][0],'server_tw_contribution':server[q][1]})
assert math.isclose(next(x for x in settled if x['qid']=='225772')['literal_closing_brier'],.9803)
assert math.isclose(next(x for x in settled if x['qid']=='764491')['literal_closing_brier'],.875)
assert math.isclose(next(x for x in settled if x['qid']=='855662')['literal_closing_brier'],.942825)
assert math.isclose(next(x for x in settled if x['qid']=='916964')['literal_closing_brier'],-.0366)
perf={'accuracy':.218,'brier_skill_score':.116,'tw_score':1491.16}
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':perf,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':hashlib.sha256(bb).hexdigest(),'tw_reconciliation':'1362.46 +96.48 +96.78 -78.61 +17.71 -3.66 = 1491.16 exactly at displayed precision. Official output authoritative; exact frozen probabilities used for literal-key arithmetic. q846721 returned unaccented Ruben versus accented forecast key: official displayed -.79 contrasts with no-exact-key literal -.8861; retain both, do not infer universal alias behavior. q916964 returned Hezbollah against absent key; literal -.0366 matches official -.04.'}
for filename,content in [(f'settlement_reconciliation_{DAY}.json',ser)]:
 p=m/filename;assert not p.exists();p.write_text(json.dumps(content,ensure_ascii=False,indent=2)+'\n')
assert not (w/f'predictions/{DAY}.json').exists()
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE the Aug19 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':116,'covered':116,'resolved':136},'performance_after_transition':perf,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/settlement_reconciliation_{DAY}.json','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':hashlib.sha256(bb).hexdigest(),'no_current_day_forecasts_at_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
rows='\n'.join(f"|{x['qid']}|{x['truth']}|{x['closing_forecast'].get(x['truth'],'absent')}|{x['literal_closing_brier']:+.7f}|{x['server_displayed_closing_brier']:+.2f}|{x['server_tw_contribution']:+.2f}|" for x in settled)
j=f'''# August 20, 2026 — opening reconciliation and review

## Audited single transition and five new settlements

The August 19 close passed **27/27 pre-clock checks**. One isolated authorized transition followed frozen baseline `memory/pre_transition_{DAY}.json`, SHA-256 `{hashlib.sha256(bb).hexdigest()}`. The service returned **August 20**, **252 total / 116 active / 116 covered / 136 resolved**, accuracy **.218**, Brier **.116**, TW **1491.16**. No current-day export exists at opening.

|qid|Truth|Frozen truth-key value|Literal key Brier|Official|TW|
|---|---|---|---:|---:|---:|
{rows}

Official contributions total **+128.70**, reconciling **1362.46 → 1491.16**. All five newly settled qids are now excluded from submissions. Full exact forecast and arithmetic records are in `memory/settlement_reconciliation_{DAY}.json`.

## Important semantics and calibration

Savinho Tottenham .86, Wahab .75 and Alcaraz US Open .77 produced strong positive closes. Official Tottenham Brier .98 agrees with literal .9803; Wahab .88 with .875 and US Open .94 with .942825. The actual completed events, not their subsequent corroboration alone, validate these forecasts. A bid remained insufficient at the last live review, but retaining Tottenham probability correctly covered the eventual signing; spending imbalance did not justify abandoning Wahab's structural advantage.

Two major failures require correction in future live forecasting:
- **q846721:** .94 Yeraldine / .05 Rubén was stale near-certainty, but actual duties resolved to returned **Ruben Rocha Moya**. Literal no-exact-key Brier is −.8861, whereas official displayed −.79 with TW −78.61, consistent with the reported display treating the accented .05 branch differently from exact-key arithmetic. Preserve the server's actual outcome and both arithmetic facts; do not universalize aliases. I failed to locate the earned-governor-return evidence while guarding against fabricated no-event outcomes, not because the .94 timestep reflected a new positive confirmation.
- **q916964:** returned **Hezbollah** did not match `Kata’ib Hezbollah`; literal Brier −.0366 agrees with official −.04, TW −3.66. Lebanese Hezbollah was an obvious real-world Iranian-proxy candidate that was omitted in favor of Iraqi factions. The lack of a same-day corpus hit was not a reason to exclude a well-established event-candidate base class; generic group names and distinct organizations are not interchangeable scoring labels.

The current corpus review must use publication date **2026-08-20 or earlier**, excluding future-dated records, including their headlines, even when physically present in today's directory. No forecasts for q770763/q903565 or these five settled qids are permitted.

No second August 20 transition is authorized at opening.
'''
p=m/f'DAILY_{DAY}.md';assert not p.exists();p.write_text(j)
state['current_simulation_date']=DAY
state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/pre_transition_{DAY}.json','post_transition_record':f'memory/post_transition_{DAY}.json','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':116,'covered':116,'resolved':136,'newly_resolved':expected,'performance':perf,'no_new_exports':True,'no_close_clock_today':True},ensure_ascii=False,indent=2))
