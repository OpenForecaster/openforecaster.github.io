"""Reconcile the one authorized Aug15 opening; no forecast or clock API."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-15';PREV='2026-08-14'
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
assert pre['target_opening_date']==DAY and pre['state']['active']==144 and pre['state']['resolved']==108
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
opening={r['qid']:r for r in pre['opening_records']};new=set(opening)-set(a)
expected={'113668','277746','40115','541001','764544','777991','985937'}
assert new==expected and len(v['rows'])==252 and len(a)==len(v['forecasts'])==137 and len(res)==115
assert set(a)==set(v['forecasts']) and not new&set(v['forecasts'])
truth={'113668':'Mackenzie Dern','277746':'Thiago Tirante','40115':'Islam Makhachev','541001':'Nashville','764544':'East Nusa Tenggara','777991':'Kate Douglass','985937':'Lani Pallister'}
scoring_keys={'541001':'Nashville SC','277746':'Thiago Agustin Tirante'}
display_brier={'113668':.76,'277746':.11,'40115':.88,'541001':.85,'764544':-.46,'777991':.44,'985937':.07}
tw={'113668':74.28,'277746':-6.08,'40115':89.29,'541001':68.95,'764544':-61.69,'777991':62.11,'985937':-24.80}
settled={}
for q in sorted(new):
 r=res[q];assert r['ground_truth']==truth[q]
 p=opening[q]['forecast'];key=truth[q] if truth[q] in p else scoring_keys[q]
 pt=p[key];b=2*pt-math.fsum(x*x for x in p.values())
 assert abs(b-display_brier[q])<=.005
 settled[q]={'title':r['title'],'truth':truth[q],'incoming_forecast':p,'forecast_source':opening[q]['forecast_source'],'scoring_key':key,'exact_ground_truth_key_match':truth[q] in p,'literal_key_brier':b,'server_displayed_brier':display_brier[q],'server_tw_contribution':tw[q],'scoring_note':'TW contribution includes earlier predictions; closing Brier is not the total TW contribution.'}
led=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
assert led['status']=='audited_and_frozen_ready_for_one_transition'
assert led['pre_transition_baseline_sha256']==hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()
led.update(clock_advanced_after_audit=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=137,post_resolved=115,post_score=1264.45,post_qids_resolved=sorted(new),clock_accounting='Exactly one August 14 close advanced to August 15 after the 33-pass audit. This record is opening-only; no new-day forecasts or clock calls yet.')
(m/f'accepted_calls_{PREV}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{PREV}.md').open('a') as f:f.write('\n## One controlled transition reconciled\n\nExactly one close advanced to August15: **137 active / 115 resolved**, TW-score **1264.45**. Newly settled qids: `113668`, `277746`, `40115`, `541001`, `764544`, `777991`, `985937`. All closing Brier calculations match the displayed server rounding, including matched short-name keys Thiago Tirante and Nashville. Official TW contributions include prior days and are not identical to the final Brier. East Nusa Tenggara beat the late .125 probability; early no-confirmed-BNPB-fatality evidence did not support a full move. All settled questions are excluded from subsequent submissions. No second August15 transition is authorized.\n')
out={'simulation_date':DAY,'transition_verified':True,'official_result':'Day advanced to 2026-08-15.','counts':{'total':252,'active':137,'covered':137,'resolved':115},'frozen_pre_transition':f'memory/pre_transition_{DAY}.json','frozen_pre_transition_sha256':hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest(),'closing_audit':f'memory/final_audit_{PREV}.json','closing_audit_sha256':hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest(),'newly_resolved':settled,'forecast_exclusions':sorted(new),'performance_after_transition':{'accuracy':.167,'brier_skill_score':.086,'tw_score':1264.45},'searches_remaining_at_opening':87,'no_forecast_calls_since_transition':True,'tomorrow_metadata_flags':['279786','616886','969395'],'no_new_clock_call_before_today_close_audit':True,'deliberate_clock_advances_this_session':0,'snapshot_scope':'Opening-only; current-day research and any forecast calls occur later. Official rounded contributions sum to 202.06; displayed cumulative rounded baseline plus these is 1264.44 while the unrounded server cumulative is 1264.45.'}
(m/f'post_transition_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
state=json.loads((m/'daily_review_state.json').read_text())
state.update(current_simulation_date=DAY,last_daily_completion_date=PREV,last_transition_date=DAY,last_review_date=None,deliberate_clock_advances_this_session=1)
state['days'][PREV].update(status='closed_and_transition_reconciled',clock_advanced=True,clock_advanced_for_today_close=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=137,post_resolved=115,post_score=1264.45)
state['days'][DAY]={'active_questions_at_start':137,'active_covered_at_start':137,'resolved_questions_at_start':115,'status':'opening_reconciled_research_pending','newly_resolved_incoming_qids':sorted(new),'clock_advanced_after_prior_audit':True,'opening_tw_score':1264.45,'opening_record':f'memory/post_transition_{DAY}.json','clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'metadata_flags':['279786','616886','969395'],'metadata_flags_are_not_literal_cutoffs':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
# Keep separate positive and negative matched-name evidence, not a universal alias theorem.
with (m/'SCORING_LESSONS.md').open('a') as f:f.write('\n## August 15 transition — explicit returned-name checks\n\n- q277746 returned **Thiago Tirante** with positive Brier +.11 against `Thiago Agustin Tirante .09`; literal calculation yields +.112875. This is positive evidence for the shortened name match.\n- q541001 returned **Nashville** with positive Brier +.85 against `Nashville SC .73`; literal calculation yields +.8542. q777991 Kate Douglass .425 yields +.4397, q113668 Dern .657 +.764702, q40115 Makhachev .755 +.87995.\n- q764544 returned **East Nusa Tenggara** against .125, literal Brier −.45525, displayed −.46 and TW −61.69. The prior fatal-earthquake leader still carried .83 because early reports lacked a BNPB fatality balance; `.125` improved the assigned chance but preserved prior earthquake exposure too heavily. Future initial no-casualty balances should be tempered with elapsed reporting time and credible catastrophe severity, without pretending fatalities are already known.\n- q985937 Pallister .29 yields +.07235, official TW −24.80. A positive last-day Brier need not overcome prior lower-probability days. Rounded incoming TW increments sum to 202.06; displayed baseline plus those increments is 1264.44 while the official unrounded cumulative rounding is 1264.45.\n')
print(json.dumps({'active':137,'covered':137,'resolved':115,'new_resolutions':{q:r['truth'] for q,r in settled.items()},'official_tw':1264.45,'searches_remaining_at_open':87,'three_tomorrow_flags':['279786','616886','969395']},ensure_ascii=False,indent=2))
