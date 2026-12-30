"""Reconcile the one authorized August 13 opening; never calls forecast/clock API."""
from pathlib import Path
import json,csv,math,hashlib,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-13';prevday='2026-08-12'
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
assert pre['target_opening_date']==DAY and pre['state']['active']==147 and pre['state']['resolved']==105
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
with (w/'market.csv').open() as f:rows=list(csv.DictReader(f))
a={r['qid']:r for r in rows if r['is_resolved']=='False'};res={r['qid']:r for r in rows if r['is_resolved']=='True'}
opening={r['qid']:r for r in pre['opening_records']};new=set(opening)-set(a)
assert new=={'229258','311120'},new
assert len(rows)==252 and len(a)==len(v['forecasts'])==145 and len(res)==107
assert set(a)==set(v['forecasts']) and not new&set(v['forecasts'])
server={'229258':{'brier':.57,'tw':8.33},'311120':{'brier':-.43,'tw':-71.71}}
records={}
for q in sorted(new):
 p=opening[q]['forecast'];truth=res[q]['ground_truth'];pt=p.get(truth,0)
 records[q]={'qid':q,'title':res[q]['title'],'truth':truth,'incoming_forecast':p,'incoming_forecast_source':opening[q]['forecast_source'],'literal_key_brier':2*pt-math.fsum(x*x for x in p.values()),'truth_name_exact_match':truth in p,'server_displayed_brier':server[q]['brier'],'server_tw_contribution':server[q]['tw'],'resolution_date':res[q]['resolution_date']}
assert records['311120']['truth']=='Türkiye' and records['229258']['truth']=='Iga Swiatek'
records['229258']['scoring_note']='Iga Świątek .43 appears to have matched unaccented truth: conventional normalized calculation 2*.43-.2946=.5654, rounds to server +.57. Separate Tennis champion forecast q260735 already uses unaccented Iga Swiatek.'
records['311120']['scoring_note']='Returned Türkiye did not match named Turkey .27 under conventional literal score; server displayed -.43 is consistent with missing that label and -.426551. Do not generalize an exact-match universal rule from this: other accent, apostrophe and name variants have normalized differently. Prefer official-source and options spellings when available.'
led=json.loads((m/f'accepted_calls_{prevday}.json').read_text())
assert led['status']=='audited_and_frozen_ready_for_one_transition' and led['pre_transition_baseline_sha256']==hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()
led.update(clock_advanced_after_audit=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=145,post_resolved=107,post_score=1070.09,post_qids_resolved=sorted(new),clock_accounting='One separate close transition now executed and reconciled; opening_clock_executions=1 is an earlier separate transition, not a license for another current-day advance.')
(m/f'accepted_calls_{prevday}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{prevday}.md').open('a') as f:f.write('\n## One authorized transition reconciled\n\nExactly one close transition was executed and resulted in 145 active / 107 resolved. Official cumulative TW-score 1070.09. Incoming q229258 resolved Iga Swiatek (+.57 server Brier); q311120 resolved Türkiye (-.43 server Brier). Both taken from frozen pre-transition baseline, not the changed active overlay. No new August 14 clock call is authorized. Server scores are retained separately from literal-key checks.\n')
out={'simulation_date':DAY,'transition_verified':True,'official_result':'Day advanced to 2026-08-13.','counts':{'total':252,'active':145,'covered':len(v['forecasts']),'resolved':107},'frozen_pre_transition':f'memory/pre_transition_{DAY}.json','frozen_pre_transition_sha256':led['pre_transition_baseline_sha256'],'closing_audit':f'memory/final_audit_{prevday}.json','closing_audit_sha256':hashlib.sha256((m/f'final_audit_{prevday}.json').read_bytes()).hexdigest(),'newly_resolved':records,'forecast_exclusions':sorted(set(led.get('resolved_qids_not_resubmitted',[]))|new),'performance_after_transition':{'accuracy':.155,'brier_skill_score':.074,'tw_score':1070.09},'server_tw_delta':'Use official endpoint performance 1133.46→1070.09; do not treat additive rounded per-question TW values as independently exact.','opening_search_calls_remaining':168,'no_forecast_calls_since_transition':True,'tomorrow_metadata_flags':['356699'],'no_new_clock_call_before_today_close_audit':True,'deliberate_clock_advances_this_session':0,'snapshot_scope':'Opening-only reconciliation after transition; any later research must use new date cap, and active exports only.'}
(m/f'post_transition_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
state=json.loads((m/'daily_review_state.json').read_text())
state.update(current_simulation_date=DAY,last_daily_completion_date=prevday,last_transition_date=DAY,last_review_date=None)
state['days'][prevday].update(status='closed_and_transition_reconciled',clock_advanced=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=145,post_resolved=107,post_score=1070.09)
state['days'][DAY]={'active_questions_at_start':145,'active_covered_at_start':145,'resolved_questions_at_start':107,'status':'opening_reconciled_research_pending','newly_resolved_incoming_qids':sorted(new),'clock_advanced_after_prior_audit':True,'opening_tw_score':1070.09,'opening_record':f'memory/post_transition_{DAY}.json','clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'metadata_flags':['356699']}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'active':len(a),'covered':len(v['forecasts']),'resolved':len(res),'newly_resolved':{q:records[q]['truth'] for q in sorted(new)},'literal_key_briers':{q:round(records[q]['literal_key_brier'],6) for q in sorted(new)},'tw_score':1070.09,'searches_remaining':168,'active_forecasts_containing_Turkey':[q for q,p in v['forecasts'].items() if 'Turkey' in p]},indent=2,ensure_ascii=False))
