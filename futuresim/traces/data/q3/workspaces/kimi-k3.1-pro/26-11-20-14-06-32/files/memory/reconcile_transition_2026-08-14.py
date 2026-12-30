"""Reconcile one authorized Aug14 opening; no forecast/clock API."""
from pathlib import Path
import json,csv,math,hashlib,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-14';prevday='2026-08-13'
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
assert pre['target_opening_date']==DAY and pre['state']['active']==145 and pre['state']['resolved']==107
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
with (w/'market.csv').open() as f:rows=list(csv.DictReader(f))
a={r['qid']:r for r in rows if r['is_resolved']=='False'};res={r['qid']:r for r in rows if r['is_resolved']=='True'}
opening={r['qid']:r for r in pre['opening_records']};new=set(opening)-set(a)
assert new=={'356699'}
assert len(rows)==252 and len(a)==len(v['forecasts'])==144 and len(res)==108
assert set(a)==set(v['forecasts']) and not new&set(v['forecasts'])
r=res['356699'];p=opening['356699']['forecast'];truth=r['ground_truth'];pt=p.get(truth,0)
record={'qid':'356699','title':r['title'],'truth':truth,'incoming_forecast':p,'incoming_forecast_source':opening['356699']['forecast_source'],'literal_key_brier':2*pt-math.fsum(x*x for x in p.values()),'truth_name_exact_match':truth in p,'server_displayed_brier':.34,'server_tw_contribution':-7.71,'resolution_date':r['resolution_date'],'scoring_note':'Tanzid Hasan .275 now exactly matches returned truth. Literal 2*.275 - .21005 = .33995, rounds +.34. Official TW contribution -7.71 includes prior dates/distributions; do not equate it to closing-day Brier. Mominul .34 at close was incorrect, not a label error.'}
led=json.loads((m/f'accepted_calls_{prevday}.json').read_text())
assert led['status']=='audited_and_frozen_ready_for_one_transition' and led['pre_transition_baseline_sha256']==hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()
led.update(clock_advanced_after_audit=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=144,post_resolved=108,post_score=1062.38,post_qids_resolved=sorted(new),clock_accounting='Exactly one August13 close executed after full corrected audit; August14 research/close has not started clock/forecast activity yet.')
(m/f'accepted_calls_{prevday}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{prevday}.md').open('a') as f:f.write('\n## One controlled transition reconciled\n\nExactly one close advanced August14: 144 active /108 resolved, TW-score 1062.38. q356699 truth Tanzid Hasan, +.34 Brier, −7.71 TW contribution, assessed against baseline rather than new overlay. No second August14/13 clock advance is authorized by this snapshot.\n')
out={'simulation_date':DAY,'transition_verified':True,'official_result':'Day advanced to 2026-08-14.','counts':{'total':252,'active':144,'covered':len(v['forecasts']),'resolved':108},'frozen_pre_transition':f'memory/pre_transition_{DAY}.json','frozen_pre_transition_sha256':led['pre_transition_baseline_sha256'],'closing_audit':f'memory/final_audit_{prevday}.json','closing_audit_sha256':hashlib.sha256((m/f'final_audit_{prevday}.json').read_bytes()).hexdigest(),'newly_resolved':{'356699':record},'forecast_exclusions':sorted(new),'performance_after_transition':{'accuracy':.155,'brier_skill_score':.076,'tw_score':1062.38},'searches_remaining':104,'no_forecast_calls_since_transition':True,'tomorrow_metadata_flags':['113668','277746','40115','541001','764544','777991','985937'],'no_new_clock_call_before_today_close_audit':True,'deliberate_clock_advances_this_session':0,'snapshot_scope':'Opening-only; evidence from current-day articles/searches must be capped Aug14 and handled after this file.'}
(m/f'post_transition_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
state=json.loads((m/'daily_review_state.json').read_text())
state.update(current_simulation_date=DAY,last_daily_completion_date=prevday,last_transition_date=DAY,last_review_date=None)
state['days'][prevday].update(status='closed_and_transition_reconciled',clock_advanced=True,clock_advanced_for_today_close=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=144,post_resolved=108,post_score=1062.38)
state['days'][DAY]={'active_questions_at_start':144,'active_covered_at_start':144,'resolved_questions_at_start':108,'status':'opening_reconciled_research_pending','newly_resolved_incoming_qids':sorted(new),'clock_advanced_after_prior_audit':True,'opening_tw_score':1062.38,'opening_record':f'memory/post_transition_{DAY}.json','clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'metadata_flags':out['tomorrow_metadata_flags'],'metadata_flags_are_not_literal_cutoffs':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'active':144,'covered':144,'resolved':108,'new_resolution':{'356699':truth},'literal_key_brier':record['literal_key_brier'],'official_tw':1062.38,'searches_remaining':104,'seven_priority_qids':out['tomorrow_metadata_flags']},ensure_ascii=False,indent=2))
