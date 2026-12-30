"""August22 opening reconciliation after exactly one authorized transition; no APIs."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-22';PREV='2026-08-21'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);h=hashlib.sha256(bb).hexdigest()
assert h=='16b483acf47e4fe623865803e3c7ce41bca3998c07e6020302365e62395f1d55'
assert state['current_simulation_date']==PREV and state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==108 and len(resolved)==144 and not v['errors'] and set(a)==set(v['forecasts'])
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']};new=set(resolved)-old
expected={'187330':'Alex Palou','48050':'Tiangong Ultra','720892':'Mike Rogers','72132':'Leeds United','97251':'Hull City','974146':'Trabzonspor'}
server={'187330':(.73,73.40),'48050':(-.24,-23.54),'720892':(-.01,-1.63),'72132':(.28,31.49),'97251':(-.29,-28.66),'974146':(.38,-1.27)}
assert len(incoming)==114 and len(old)==138 and new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
exports=json.loads((w/'predictions/2026-08-22.json').read_text())
assert {str(x['question_id']) for x in exports}=={'260735','372528','669987'} and new.isdisjoint({str(x['question_id']) for x in exports})
settled=[]
for q,truth in expected.items():
 assert resolved[q]['ground_truth']==truth
 f=incoming[q]['forecast'];p=f.get(truth,0);literal=2*p-math.fsum(x*x for x in f.values());off,tw=server[q]
 assert round(literal,2)==off
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':p,'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Tiangong Ultra was not identical to the forecast key Tien Kung Ultra.' if q=='48050' else 'Exact truth key present.'})
per={'accuracy':.230,'brier_skill_score':.123,'tw_score':1589.88}
assert math.isclose(per['tw_score']-1540.09,math.fsum(x['server_tw_contribution'] for x in settled))
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':h,'tw_reconciliation':'1540.09 +73.40 -23.54 -1.63 +31.49 -28.66 -1.27 =1589.88 at displayed precision','note':'Literal arithmetic uses frozen exact probabilities. Tool narrative rounds probabilities and Brier scores. q48050 has no literal exact Tiangong Ultra truth key; do not generalize this observation to a universal alias rule.'}
p=m/f'settlement_reconciliation_{DAY}.json';assert not p.exists();p.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE the Aug21 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':108,'covered':108,'resolved':144},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{p.name}','frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':h,'no_current_day_forecasts_at_opening_snapshot':True,'opening_snapshot_record':'Initial market/export check before first August22 forecast returned predictions/2026-08-22.json absent; later same-day exports are separately reconciled at close.','market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
journal=f'''# August 22, 2026 — opening reconciliation and review

## One audited transition; six settlements

The August21 close passed **35/35 substantive checks before the clock**. One isolated authorized transition used `memory/pre_transition_{DAY}.json`, SHA-256 `{h}`. Opening state is **252 total / 108 active / 108 covered / 144 resolved**, accuracy **.230**, Brier **.123**, cumulative TW **1589.88**. No August22 forecast existed at the opening export snapshot; subsequent same-day submissions belong to today's research, not opening reconciliation.

|qid|Truth|Frozen exact truth probability|Literal closing Brier|Official|TW|
|---|---|---:|---:|---:|---:|
|187330|Alex Palou|.510|+.7340000|+.73|+73.40|
|48050|Tiangong Ultra|no literal key|−.2354000|−.24|−23.54|
|720892|Mike Rogers|.0275|−.0098375|−.01|−1.63|
|72132|Leeds United|.310|+.2774000|+.28|+31.49|
|97251|Hull City|.120|−.2866000|−.29|−28.66|
|974146|Trabzonspor|.260|+.3791500|+.38|−1.27|

The six contributions reconcile **1540.09 +49.79 =1589.88**. All six qids are permanently excluded from new forecast calls. Use the preferred official spelling **Tiangong Ultra** in retrospective evidence; a variant name must not be presumed to normalize. Retain exact probabilities separately from rounded narrative values. A correct leading answer at close can still have negative cumulative TW when it was stale or underweighted earlier; early evidence and calibration remain more valuable than merely preserving the leader.

Research excludes publication dates later than **{DAY}**. Today's six Aug23 flags are `22056, 222955, 260735, 354508, 372528, 669987`. Confirmed Cincinnati semifinal brackets and actual Dutch GP qualifying now take precedence over the earlier races, and main-race outcomes remain unfinished until reported.

**The August21 close is complete. No August22 closing transition has been called.** A later transition requires a full substantive close audit, a new frozen August23 baseline and exactly one isolated clock call.
'''
p=m/f'DAILY_{DAY}.md';assert not p.exists();p.write_text(journal)
state['current_simulation_date']=DAY
state['days'][PREV].update(status='transition_completed_opening_reconciled_submissions_in_progress',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':3,'unique_update_qids':['260735','372528','669987'],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/pre_transition_{DAY}.json','post_transition_record':f'memory/post_transition_{DAY}.json','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':108,'covered':108,'resolved':144,'settled':settled,'performance':per,'today_unique_submissions_after_opening':3},ensure_ascii=False,indent=2))
