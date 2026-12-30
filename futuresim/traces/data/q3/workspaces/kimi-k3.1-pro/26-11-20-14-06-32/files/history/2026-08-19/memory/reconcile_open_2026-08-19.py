"""Reconcile the one authorized Aug18->19 transition. Never calls a service API."""
from pathlib import Path
from decimal import Decimal
import sys,json,hashlib,math
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-19';PREV='2026-08-18'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
base_path=m/f'pre_transition_{DAY}.json';bb=base_path.read_bytes();base=json.loads(bb)
assert hashlib.sha256(bb).hexdigest()=='a9f083ebce908defd9871d7c53c9eaf27c9d00d24d47780697840f1d3c08991d'
prior=json.loads((m/f'accepted_calls_{PREV}.json').read_text());state=json.loads((m/'daily_review_state.json').read_text())
assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
old={str(r['qid']):r for r in base['resolved_baseline']};new=set(resolved)-set(old)
expected={'770763':'Arsenal','903565':'Volodymyr Zhuravlev'}
assert new==set(expected)
assert len(v['rows'])==252 and len(v['forecasts'])==len(a)==121 and len(resolved)==131 and not v['errors']
assert set(a)==set(v['forecasts']) and all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values())
assert all(r['is_resolved']=='True' for r in resolved.values())
assert all(resolved[q]['ground_truth']==truth for q,truth in expected.items())
incoming={str(r['qid']):r for r in base['opening_records']}
assert len(incoming)==123 and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast'];ss=math.fsum(float(x)**2 for x in f.values())
 b=2*f[truth]-ss if truth in f else -ss
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_ground_truth_key_match':truth in f,'literal_closing_brier':b,'frozen_forecast_source':incoming[q]['forecast_source']})
byq={s['qid']:s for s in settled}
assert math.isclose(byq['770763']['literal_closing_brier'],.59640625)
assert math.isclose(byq['903565']['literal_closing_brier'],-.9604)
byq['770763'].update(server_displayed_closing_brier=.60,server_tw_contribution=8.62)
byq['903565'].update(server_displayed_closing_brier=-.96,server_tw_contribution=-96.04)
perf={'accuracy':.206,'brier_skill_score':.108,'tw_score':1362.46}
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':perf,'frozen_baseline':f'memory/{base_path.name}','frozen_baseline_sha256':hashlib.sha256(bb).hexdigest(),'tw_reconciliation':'1449.88 + 8.62 - 96.04 = 1362.46 exactly at displayed precision. Official output is authoritative; arithmetic uses exact frozen forecast probabilities for literal Brier.'}
assert not (m/f'settlement_reconciliation_{DAY}.json').exists()
(m/f'settlement_reconciliation_{DAY}.json').write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
assert not (w/f'predictions/{DAY}.json').exists()
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE the Aug18 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':121,'covered':121,'resolved':131},'performance_after_transition':perf,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/settlement_reconciliation_{DAY}.json','frozen_baseline':f'memory/{base_path.name}','frozen_baseline_sha256':hashlib.sha256(bb).hexdigest(),'no_current_day_forecasts_at_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
assert not (m/f'post_transition_{DAY}.json').exists()
(m/f'post_transition_{DAY}.json').write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
j=f'''# August 19, 2026 — opening reconciliation and review

## Exactly one authorized close and two incoming settlements

The August 18 close passed **28/28 substantive pre-clock checks**. Exactly one isolated transition followed the immutable baseline `memory/pre_transition_2026-08-19.json`, SHA-256 `{hashlib.sha256(bb).hexdigest()}`. The service returned **2026-08-19**, **252 total / 121 active / 121 covered / 131 resolved**, accuracy **.206**, Brier **.108**, TW **1362.46**. No August 19 export exists at opening.

|qid|Truth|Frozen incoming key probability|Literal closing Brier|Official displayed|TW|
|---|---|---:|---:|---:|---:|
|770763|Arsenal|.365|+.59640625|+.60|+8.62|
|903565|Volodymyr Zhuravlev|absent; `None` .98|−.9604|−.96|−96.04|

Displayed contributions net **−87.42**, exactly reconciling **1449.88 → 1362.46**. The two newly resolved qids are excluded from all future submissions. Their scores are in `memory/settlement_reconciliation_2026-08-19.json`, reconstructed only from the frozen close.

## Calibration lesson

The Nord Stream forecast was unchanged from June 24, with **.98 on `None`**. Its August 20 resolution prompt was a review flag, not evidence that no arrest would occur. A near-unit no-event prediction in a live investigation, with many days before the month closed and no affirmative no-arrest evidence, was severely undercalibrated. The actual outcome costs TW −96.04 despite the literal option being valid. [Straits Times, Aug19](https://www.straitstimes.com/world/europe/second-suspect-in-nord-stream-case-arrested-in-croatia-say-german-prosecutors) reports the Croatian physical arrest of Ukrainian Vladimir Z. on a European warrant, corroborating the market's returned full name. This explains the result but cannot alter the immutable resolved forecast. Konsa's retained Arsenal branch produced a positive close, showing that moderate reported-transfer probability was superior to demanding an official announcement too early.

## Evidence control

Today’s local corpus includes **96 records after the 2026-08-19 publication cutoff**, including August 20 and one August 29 record. They were excluded before keyword discovery; future-dated headlines or details cannot influence any active forecast. The local corpus is bounded, not proof of real-world absence. Exa has reported global quota exhaustion; no extra quota is invented and no native web access is used.

Research and update review are pending. **No second August 19 transition is authorized at opening.**
'''
(m/f'DAILY_{DAY}.md').write_text(j)
state['current_simulation_date']=DAY
state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY,closing_ledger_api_calls_today=0)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/pre_transition_{DAY}.json','post_transition_record':f'memory/post_transition_{DAY}.json','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':121,'covered':121,'resolved':131,'newly_resolved':expected,'performance':perf,'no_new_exports':True,'clock_advanced_today_close':False},ensure_ascii=False,indent=2))
