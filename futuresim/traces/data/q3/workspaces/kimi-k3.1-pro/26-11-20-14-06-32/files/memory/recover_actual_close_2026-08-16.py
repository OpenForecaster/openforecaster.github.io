"""Recover and validate the actual Aug16 close AFTER an early clock call.

This script performs NO forecast, search, or clock API. It does not pretend the
closing audit preceded the transition. It replays frozen opening forecasts plus
immutable accepted updates and reconciles the three newly settled qids.
"""
from pathlib import Path
import json,math,hashlib,sys,re
from decimal import Decimal
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-16';TODAY='2026-08-17'
v=validate_current_market(str(w),TODAY)
a={str(r['qid']):r for r in v['active_rows']}
res={str(r['qid']):r for r in v['resolved_rows']}
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
prehash=hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()
opening={x['qid']:x for x in pre['opening_records']}
assert pre['state']['active']==137 and pre['state']['resolved']==115 and len(opening)==137
# pre_transition_2026-08-16 was the Aug15 close, frozen before the Aug16 open.
# The updated Aug16 close therefore begins with post_transition opening records.
post16=json.loads((m/f'post_transition_{DAY}.json').read_text())
incoming16=set(post16['newly_resolved'])
opening16={q:r for q,r in opening.items() if q not in incoming16}
assert len(opening16)==134 and incoming16=={'279786','616886','969395'}
exb=(w/f'predictions/{DAY}.json').read_bytes();exp=json.loads(exb)
exmap={str(x['question_id']):x['outcomes'] for x in exp}
expected={'844962':{'Dmytro Kuleba':.955,'Ruslan Stefanchuk':.01,'Volodymyr Zelenskyy':.0075,'Petro Poroshenko':.005,'Yulia Tymoshenko':.0025},'222955':{'Manchester City':.83,'Arsenal':.03,'Real Madrid':.015,'Liverpool':.02,'Paris Saint-Germain':.0075}}
expected_titles={'844962':'Who will be the first major Ukrainian political figure to publicly call for wartime elections following Russia’s 2022 full-scale invasion?','222955':'Which club will sign Ayyoub Bouaddi from Lille during the 2026 summer transfer window?'}
new=set(opening16)-set(a)
assert new=={'163032','292136','565579'} and len(v['rows'])==252 and len(a)==len(v['forecasts'])==131 and len(res)==121
close={q:r['forecast'] for q,r in opening16.items()}
close.update(exmap)
assert set(close)==set(opening16) and len(close)==134
expected_current={q:p for q,p in close.items() if q not in new}
checks={}
def ck(n,x): checks[n]=bool(x)
ck('control_event_explicitly_recorded','closing `next_day` occurred **before**' in (m/f'DAILY_{DAY}.md').read_text())
ck('frozen_aug15_close_integrity',prehash=='6487b52d77a420020cff4681f404a86e49674642a452f4ba0222ce3259863fe5')
ck('three_incoming_aug16_settlements_excluded_from_opening',len(incoming16)==3 and len(opening16)==134 and set(opening16)==set(a)|new)
ck('actual_market_dimensions_and_coverage',len(v['rows'])==252 and len(a)==len(v['forecasts'])==131 and len(res)==121 and not v['errors'])
ck('exactly_two_immutable_accepted_records',len(exp)==len(exmap)==2 and [str(x['question_id']) for x in exp]==['844962','222955'] and exmap==expected)
ck('accepted_titles_and_active_at_forecast_input',all(opening16[q]['title']==t for q,t in expected_titles.items()))
ck('actual_close_reconstructs_to_134',len(close)==134 and all(close[q]==exmap.get(q,opening16[q]['forecast']) for q in close))
ck('current_forecasts_replay_actual_close',v['forecasts']==expected_current)
ck('updates_have_current_day_sources',all(v['sources'][q]==f'predictions/{DAY}.json' for q in exmap))
ck('all_settlements_excluded',not (incoming16|new)&set(v['forecasts']) and not new&set(exmap))
ck('proper_market_boolean_mapping',all(r['is_resolved']=='False' for r in a.values()) and all(res[q]['is_resolved']=='True' for q in new))
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
ck('probability_and_outcome_shape',all(1<=len(p)<=5 and all(isinstance(k,str) and k.strip().lower() not in forbidden and type(x) in (int,float) and math.isfinite(x) and 0<=x<=1 for k,x in p.items()) and Decimal('0')<sum(Decimal(str(x)) for x in p.values())<=1 for p in close.values()))
ck('literal_none_only_explicit',all('None' not in p or 'None' in opening16[q]['resolution_criteria'] for q,p in close.items()) and close['903565']=={'None':.98})
ck('kuleba_direct_wartime_call_not_speculation','should not wait until the end of the war' in (m/f'DAILY_{DAY}.md').read_text() and close['844962']['Dmytro Kuleba']==.955)
ck('bouaddi_progress_not_completed_signing','Maresca still described Bouaddi as a Lille player' in (m/f'DAILY_{DAY}.md').read_text() and close['222955']['Manchester City']==.83)
ck('medvedev_loss_not_fabricated_and_trungelliti_stale','Medvedev defeated Marco Trungelliti' in (m/f'DAILY_{DAY}.md').read_text() and 'R3 opponent was still the pending Nakashima–Kovacevic winner' in (m/f'DAILY_{DAY}.md').read_text())
ck('gauff_shelton_scheduled_not_eliminated','Gauff–Samsonova and Shelton–Faria were only verified as scheduled, not completed' in (m/f'DAILY_{DAY}.md').read_text())
ck('gdp_expectations_not_official_result','No actual component data were found yet' in (m/f'DAILY_{DAY}.md').read_text() and close['565579']=={'Private demand':.47,'Net exports of goods and services':.37,'Public demand':.16})
ck('pool_opening_results_not_finished_pool','Four initial-pool matches remained scheduled' in (m/f'DAILY_{DAY}.md').read_text() and close['292136']['England']==.67)
ck('senegal_retained_pending_primary_source_under_cap','No clean primary-source announcement was retrieved under the August 16 cap' in (m/f'DAILY_{DAY}.md').read_text() and close['163032']['Patrick Vieira']==.86)
ck('jcer_not_cabinet_official','JCER is a monthly estimate, not the official quarterly decomposition' in (m/f'DAILY_{DAY}.md').read_text())
ck('nordstream_2025_arrest_not_aug2026','August 2025' in (m/f'DAILY_{DAY}.md').read_text() and close['903565']=={'None':.98})
ck('alcaraz_third_party_opinion_not_player_confirmation','third-party readiness opinion, not Alcaraz confirming a new tournament' in (m/f'DAILY_{DAY}.md').read_text())
ck('delegate_controls_and_full_final_reports','7/7 searches (task a6c599b487b32e058)' in (m/f'DAILY_{DAY}.md').read_text() and '9/9 searches (task a5ca07efe46483963)' in (m/f'DAILY_{DAY}.md').read_text() and 'Neither delegate submitted forecasts, wrote files, nor advanced the clock' in (m/f'DAILY_{DAY}.md').read_text())
ck('exact_search_reconciliation',43-12-7-9==15 and '43 opening − 12 parent − 7 tennis − 9 imminent = 15 remaining' in (m/f'DAILY_{DAY}.md').read_text())
ck('no_aug17_forecast_calls_yet',not (w/f'predictions/{TODAY}.json').exists())
truths={'163032':('Patrick Vieira','Patrick Vieira',.97,7.86),'292136':('England','England',.83,83.03),'565579':('Net exports','Net exports of goods and services',.36,12.49)}
settled={}
for q in sorted(new):
 r=res[q];gt,key,disp,tw=truths[q];p=close[q]
 ck(f'{q}_truth_and_brier',r['ground_truth']==gt and key in p and abs((2*p[key]-math.fsum(x*x for x in p.values()))-disp)<=.005)
 settled[q]={'title':r['title'],'truth':gt,'incoming_forecast':p,'forecast_source':(f'predictions/{DAY}.json' if q in exmap else opening16[q]['forecast_source']),'scoring_key':key,'exact_ground_truth_key_match':gt==key,'mathematically_equivalent_standard_name_mapping':gt!=key,'literal_key_brier':2*p[key]-math.fsum(x*x for x in p.values()),'server_displayed_brier':disp,'server_tw_contribution':tw,'scoring_note':'Exact frozen probabilities used; q565579 maps the official short ground-truth label to the accepted standard-name outcome, consistent with the displayed server score. Presentation rounding is not used in arithmetic.'}
ck('official_tw_reconciles',abs(sum(settled[q]['server_tw_contribution'] for q in settled)+1336.61-1439.99)<1e-8)
failed=[name for name,ok in checks.items() if not ok]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'actual_close_active_inputs':len(close),'post_transition_active':len(a),'covered':len(v['forecasts']),'post_transition_resolved':len(res),'export_records':len(exp),'export_sha256':hashlib.sha256(exb).hexdigest(),'newly_settled':{q:s['truth'] for q,s in settled.items()},'task_constraint':'Clock advanced before this recovery audit; do not label this an authorized early clock.'},ensure_ascii=False,indent=2))
if failed:raise SystemExit('Reconstruction failed; no closing baseline written.')
audit={'simulation_date':DAY,'status':'passed_post_transition_recovery','timing':'Recovery audit performed after the actual next_day call; NOT a pre-close audit.','premature_clock_event':True,'checks_passed':len(checks),'check_results':checks,'summary':{'total':252,'actual_close_forecast_inputs':len(close),'post_transition_active':len(a),'covered':len(v['forecasts']),'resolved':len(res),'accepted_calls':2,'unique_updates':2,'export_records':len(exp),'export_sha256':hashlib.sha256(exb).hexdigest(),'search_units_used':28,'searches_remaining':15,'parent_searches':12,'tennis_delegate_searches':7,'imminent_delegate_searches':9},'clock_advanced':True}
ap=m/f'final_audit_{DAY}.json'
assert not ap.exists(), 'Do not overwrite existing recovery audit'
ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
bp=m/f'pre_transition_{TODAY}.json'
assert not bp.exists(), 'Do not overwrite another actual baseline'
base={'simulation_date':DAY,'target_opening_date':TODAY,'purpose':'Reconstructed actual August 16 close, recovered after early clock; used to score three incoming resolutions and anchor August 17 active coverage','control_status':'Actual close verified after the clock; audit was NOT completed before transition.','state':audit['summary'],'source_export':{'path':f'predictions/{DAY}.json','sha256':hashlib.sha256(exb).hexdigest(),'records':len(exp),'unique_qids':len(exmap),'accepted_api_calls':2,'same_day_refined_qids':[]},'market_sha256_at_recovery':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(close,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'actual_close_records':[{'qid':q,'title':opening16[q]['title'],'forecast':close[q],'forecast_source':(f'predictions/{DAY}.json' if q in exmap else opening16[q]['forecast_source'])} for q in sorted(close)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(res.items())],'incoming_settlement_forecasts':settled,'opening_performance_from_aug16':post16['performance_after_transition'],'recovery_check_count':len(checks),'clock_advanced_before_recovery_audit':True,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(base['opening_records'])==131 and len(base['actual_close_records'])==134 and len(base['resolved_baseline'])==121
bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
out={'simulation_date':TODAY,'transition_verified':True,'official_result':'Day advanced to 2026-08-17.','counts':{'total':252,'active':131,'covered':131,'resolved':121},'frozen_pre_transition':f'memory/pre_transition_{TODAY}.json','frozen_pre_transition_sha256':bsha,'closing_audit':f'memory/final_audit_{DAY}.json','closing_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'closing_audit_timing':'after actual clock; recovery only','premature_clock_event':True,'newly_resolved':settled,'forecast_exclusions':sorted(new),'performance_after_transition':{'accuracy':.183,'brier_skill_score':.102,'tw_score':1439.99},'searches_remaining_at_opening':15,'no_forecast_calls_since_transition':True,'tomorrow_metadata_flags':['160265','970733','246629','984539','418046','720221','844962','845687'],'metadata_flags_are_not_literal_cutoffs':True,'no_new_clock_call_before_today_close_audit':True,'deliberate_clock_advances_this_session':0,'snapshot_scope':'August 17 opening after an early August 16 close. All subsequent updates must belong to August 17 and must have a separate substantive closing audit before the next clock call. Rounded TW contributions 7.86 + 83.03 + 12.49 = 103.38, reconciling 1336.61 to 1439.99.'}
(m/f'post_transition_{TODAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
state=json.loads((m/'daily_review_state.json').read_text())
state.update(current_simulation_date=TODAY,last_daily_completion_date=None,last_transition_date=TODAY,last_review_date=None,deliberate_clock_advances_this_session=1)
state['days'][DAY]={'active_questions_at_start':134,'active_covered_at_start':134,'resolved_questions_at_start':118,'status':'actual_close_reconstructed_after_premature_clock','accepted_api_calls':2,'unique_update_qids':['844962','222955'],'accepted_export_records':len(exp),'accepted_export_sha256':hashlib.sha256(exb).hexdigest(),'parent_searches':12,'tennis_delegate_searches':7,'imminent_delegate_searches':9,'search_budget_delta':28,'searches_remaining':15,'clock_advanced':True,'clock_advanced_before_closing_audit':True,'recovery_audit':f'memory/final_audit_{DAY}.json','post_transition_record':f'memory/post_transition_{TODAY}.json','pre_transition_baseline':f'memory/pre_transition_{TODAY}.json','pre_transition_baseline_sha256':bsha,'deliberate_clock_advances':1,'clock_advanced_for_today_close':True,'note':'Do not present the recovery audit as authorization for the prior clock call.'}
state['days'][TODAY]={'active_questions_at_start':131,'active_covered_at_start':131,'resolved_questions_at_start':121,'status':'opening_reconciled_research_pending','newly_resolved_incoming_qids':sorted(new),'clock_advanced_after_prior_audit':False,'prior_clock_required_recovery':True,'opening_tw_score':1439.99,'opening_record':f'memory/post_transition_{TODAY}.json','clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'metadata_flags':out['tomorrow_metadata_flags'],'metadata_flags_are_not_literal_cutoffs':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/'SCORING_LESSONS.md').open('a') as f:f.write('\n## August 17 transition — process control and three scores\n\n- The August 16 closing clock occurred before the closing audit. Do not retroactively call the recovery audit pre-transition authorization. Preserve the immutable two-call export and freeze a clearly labelled actual-close reconstruction; isolate every future next_day call from unrelated tool batches and only issue it after the daily audit explicitly authorizes it.\n- q163032 Patrick Vieira .86: literal closing Brier **+.973225**, server +.97, TW +7.86. A pending primary source under yesterday’s cap is not evidence that no announcement exists in the market’s evidence state.\n- q292136 England .67: literal closing Brier **+.8298**, server +.83, TW +83.03. Opening pool results do not alone establish a final winner, but retaining a strong calibrated favorite protected the close.\n- q565579 official short truth `Net exports` corresponds to the accepted standard-name outcome `Net exports of goods and services` .37. Literal Brier **+.3566**, server +.36, TW +12.49. GDP consensus previews were not substituted for the official component result; this is legitimate server-supported short-name scoring, not an invented exact string match.\n- Three incoming TW contributions total **+103.38**, reconciling 1336.61 to **1439.99**.\n')
print('RECOVERED',bp,'SHA256',bsha)
print('NO API CALLED. August 17 research may begin; DO NOT ADVANCE CLOCK AGAIN until audited close.')
