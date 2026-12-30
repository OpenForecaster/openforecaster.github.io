"""August23 opening reconciliation after one authorized transition; local files only."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-23';PREV='2026-08-22';H='c649707b220feedc883df8796ac72fca0bbde2dba2a93836ed74578024d80690'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);h=hashlib.sha256(bb).hexdigest()
assert h==H and state['current_simulation_date']==PREV and state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==102 and len(resolved)==150 and not v['errors'] and set(a)==set(v['forecasts'])
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']};new=set(resolved)-old
expected={'22056':'Alison Dos Santos','222955':'Manchester City','260735':'Coco Gauff','354508':'Melissa Jefferson-Wooden','372528':'Arthur Fils','669987':'Lando Norris'}
server={'22056':(.45,18.65),'222955':(.97,16.86),'260735':(.28,-9.30),'354508':(.52,62.66),'372528':(.19,-22.48),'669987':(.67,-14.04)}
assert len(incoming)==108 and len(old)==144 and new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
assert not (w/'predictions/2026-08-23.json').exists()
audit=json.loads((m/f'final_audit_{PREV}.json').read_text());ledger=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
assert audit['status']=='passed' and audit['timing']=='BEFORE any August22 closing clock call' and len(audit['check_results'])==31 and all(audit['check_results'].values())
assert hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()==base['forecast_overlay_audit_sha256'] and ledger['pre_transition_baseline_sha256']==H
settled=[]
for q,truth in expected.items():
 assert resolved[q]['ground_truth']==truth
 f=incoming[q]['forecast'];off,tw=server[q];literal=2*f.get(truth,0)-math.fsum(x*x for x in f.values())
 if q=='22056':
  # The public truth uses capital D; preserve the key discrepancy and the displayed official score.
  assert round(literal,2)==-.41 and round(2*f['Alison dos Santos']-math.fsum(x*x for x in f.values()),2)==off
  label='Truth Alison Dos Santos differs in capitalization from accepted Alison dos Santos. Official score is separately recorded; no general case rule is inferred.'
 else:
  assert round(literal,2)==off
  label='Exact truth key is present in the frozen forecast. Narrative probabilities may round to two decimals; calculations retain accepted values.'
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':f.get(truth,0),'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':label})
per={'accuracy':.242,'brier_skill_score':.135,'tw_score':1642.22}
assert math.isclose(per['tw_score']-1589.88,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.011)
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':h,'tw_reconciliation':'1589.88 + official displayed individual contributions =1642.23 due to rounding; official unrounded change +52.34 =1642.22.','note':'q22056 preserves the literal capitalization difference separately from the official score. Complete semifinal normalization and main-race pole improved closings but cannot erase previous weaker TW days.'}
p=m/f'settlement_reconciliation_{DAY}.json';assert not p.exists();p.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE the Aug22 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':102,'covered':102,'resolved':150},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{p.name}','frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':h,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
journal=f'''# August 23, 2026 — opening reconciliation and review

## One audited transition; six settlements

The August22 close passed **31/31 substantive checks before the clock**. One isolated authorized transition used `memory/pre_transition_{DAY}.json`, SHA-256 `{h}`. Opening state is **252 total / 102 active / 102 covered / 150 resolved**, accuracy **.242**, Brier **.135**, cumulative TW **1642.22**. No August23 forecast existed at opening.

|qid|Truth|Frozen exact truth probability|Literal closing Brier|Official|TW|
|---|---|---:|---:|---:|---:|
|22056|Alison Dos Santos|no exactly capitalized key (`Alison dos Santos .43`)|−.4090250|+.45|+18.65|
|222955|Manchester City|.830|+.96951875|+.97|+16.86|
|260735|Coco Gauff|.280|+.2786000|+.28|−9.30|
|354508|Melissa Jefferson-Wooden|.380|+.5209000|+.52|+62.66|
|372528|Arthur Fils|.225|+.1863500|+.19|−22.48|
|669987|Lando Norris|.510|+.6711750|+.67|−14.04|

The six official TW contributions sum to **+52.35 at displayed precision**, while the unrounded official cumulative change is **+52.34**, reconciling 1589.88 to **1642.22**. All six are permanently excluded from new forecast calls. The q22056 truth key has different capitalization from my accepted key; the official +.45 is consistent with .43 receiving credit, but this is retained as an observation rather than a universal normalization rule.

Research excludes publication dates later than **{DAY}**. Today's metadata flags are `388162, 461239, 623398, 964047`. Dates are review prompts, not event results. Lincoln departure/current reports of personnel still aboard do not independently satisfy the required Navy/AP-confirmed arrival. A weekend deterioration in King Harald's health requires updating previously high incumbent probability without asserting an accession; the palace also reports an antibiotic response.

**The August22 close is complete. No August23 closing transition has been called.** A later transition requires a fresh substantive close audit, frozen August24 baseline and exactly one isolated clock call.
'''
p=m/f'DAILY_{DAY}.md';assert not p.exists();p.write_text(journal)
state['current_simulation_date']=DAY
state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/pre_transition_{DAY}.json','source_frozen_baseline_sha256':h,'post_transition_record':f'memory/post_transition_{DAY}.json','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':102,'covered':102,'resolved':150,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
