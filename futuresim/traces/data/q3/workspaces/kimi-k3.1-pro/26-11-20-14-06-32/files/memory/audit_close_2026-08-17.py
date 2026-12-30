"""Strict Aug17 close audit. No forecast/search/clock API is called here.
Freeze Aug18 opening only if all checks pass. A clock may subsequently be issued
once, alone, only while daily_review_state explicitly authorizes that one call.
"""
from pathlib import Path
import json,math,hashlib,sys
from decimal import Decimal
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-17';TARGET='2026-08-18';PREV='2026-08-16'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text()) if (m/f'accepted_calls_{PREV}.json').exists() else None
state=json.loads((m/'daily_review_state.json').read_text())
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
exb=(w/'predictions'/f'{DAY}.json').read_bytes();exp=json.loads(exb);xsha=hashlib.sha256(exb).hexdigest()
exmap={str(x['question_id']):x['outcomes'] for x in exp};calls=led['accepted_calls']
latest={x['qid']:x['outcomes'] for x in calls};retained=set(led['reviewed_unchanged'])
order=['160265','372528','418046']
expected={
'160265':{'Al Hilal':.075,'Newcastle United':.055,'Arsenal':.035,'Fenerbahçe':.020,'Manchester United':.020},
'372528':{'Alexander Zverev':.290,'Taylor Fritz':.135,'Daniil Medvedev':.125,'Rafael Jodar':.090,'Felix Auger-Aliassime':.065},
'418046':{'Brandon Nakashima':.315,'Andrey Rublev':.135,'Taylor Fritz':.065,'Alexander Zverev':.055,'Nuno Borges':.030},
}
expected_retained={
'970733':{'Heidi Overton':.365,'Stephen Ferrara':.24,'Jeffrey Vacirca':.2,'Ned Sharpless':.04,'John Crowley':.035},
'246629':{'Bahrain':.17,'United Arab Emirates':.17,'Kuwait':.11,'Saudi Arabia':.055,'Qatar':.02},
'984539':{'Shifa International Hospital':.625,'Pakistan Institute of Medical Sciences':.165,'Al-Shifa Trust Eye Hospital':.065},
'720221':{'Ryan Elijah':.74,'Cory Mills':.215,'Sarah Ulrich':.025,'Michael Johnson':.02},
'844962':{'Dmytro Kuleba':.955,'Ruslan Stefanchuk':.01,'Volodymyr Zelenskyy':.0075,'Petro Poroshenko':.005,'Yulia Tymoshenko':.0025},
'845687':{'Alex Vindman':.77,'Angie Nixon':.23},
'260735':{'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08},
'855662':{'US Open':.77,'Cincinnati Open':.005,'Winston-Salem Open':.06,'National Bank Open (Montreal)':.005,'Laver Cup':.025},
'48050':{'Unitree H1':.37,'Tien Kung Ultra':.25,'Lightning (Robotics D1)':.16,'MirrorMe Bolt':.1,'Booster T1':.02},
}
expected_titles={
'160265':'Which club will Ollie Watkins join during the 2026 summer transfer window?',
'372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
'418046':"If Daniil Medvedev loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'970733':'Who will President Donald Trump nominate in 2026 to succeed Marty Makary as FDA commissioner?',
'246629':'Which Gulf country will announce an indefinite trade embargo against Iran by August 20, 2026?',
'984539':'To which hospital will Pakistan’s Supreme Court order Imran Khan transferred for medical care in August 2026?',
'720221':'Who will win the 2026 Republican U.S. House primary featuring Florida incumbent Cory Mills?',
'844962':'Who will be the first major Ukrainian political figure to publicly call for wartime elections following Russia’s 2022 full-scale invasion?',
'845687':"Who will win Florida's 2026 Democratic primary for the U.S. Senate special election?",
'260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
'855662':'As of August 20, 2026, which tournament will Carlos Alcaraz have confirmed as his planned return from his wrist injury?',
'48050':'Which humanoid robot will win the opening-day 100-metre race at the 2026 World Humanoid Robot Games in Beijing?',
}
checks={}
def ck(n,x): checks[n]=bool(x)
incoming=set(opening['newly_resolved']);expected_incoming={'163032','292136','565579'}
ck('current_market_dimensions_and_coverage',len(v['rows'])==252 and len(a)==len(v['forecasts'])==131 and len(resolved)==121 and not v['errors'] and set(a)==set(v['forecasts']))
ck('literal_boolean_active_and_resolved',all(r['is_resolved']=='False' for r in a.values()) and all(r['is_resolved']=='True' for r in resolved.values()))
ck('incoming_three_settlements_excluded',incoming==expected_incoming and incoming<=set(resolved) and incoming.isdisjoint(a) and incoming.isdisjoint(exmap))
ck('current_market_matches_frozen_recovery',hashlib.sha256((w/'market.csv').read_bytes()).hexdigest()=='89b53743c1868b3862e79ee11cc7b546fbe1974e08f2a6045ada964c1fc967ce' and pre['market_sha256_at_recovery']=='89b53743c1868b3862e79ee11cc7b546fbe1974e08f2a6045ada964c1fc967ce')
ck('prior_recovery_integrity_and_timing_not_falsified',hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()=='115c045bf66f5ca7141e97330072ff6b3c9cccf0303e752706b879e24a32bc6b' and pre['clock_advanced_before_recovery_audit'] is True and pre['control_status'].startswith('Actual close verified after the clock') and opening['closing_audit_timing']=='after actual clock; recovery only' and opening['premature_clock_event'] is True)
ck('immutable_aug16_export_exactly_two_updates_unchanged',hashlib.sha256((w/'predictions/2026-08-16.json').read_bytes()).hexdigest()=='aac7152c6e079704741fed6e3a4219c85c01ec34a61d0e43371d68efad2eb00b' and len(json.loads((w/'predictions/2026-08-16.json').read_text()))==2)
ck('research_completed_with_final_agent_report',led['status']=='research_completed_pending_closing_audit' and led['parent_only_submission'] is True and led['delegate_final_reports']['tennis']['status']=='final_report_received_and_assessed' and (m/f'RESEARCH_{DAY}.md').exists())
ck('exact_three_accepted_patches',len(calls)==led['accepted_call_count']==led['unique_question_count']==3 and [x['call_index'] for x in calls]==[1,2,3] and [x['qid'] for x in calls]==order and all(x['accepted'] and x['current_export_version'] for x in calls))
ck('immutable_current_export_exact_latest_unique_order',len(exp)==len(exmap)==len(latest)==3 and [str(x['question_id']) for x in exp]==order and exmap==expected==latest)
ck('immutable_export_hash_matches_journal_and_ledger',xsha=='4e57447d3b7ade7db98875a7cc53850687442d0601f679e083321ef99a6bb2b7' and xsha==led['current_export']['sha256'] and xsha in journal)
ck('all_updates_have_today_sources',all(v['sources'][q]==f'predictions/{DAY}.json' for q in order))
ck('retained_records_are_current_inherited_not_resubmitted',set(expected_retained)==retained and all(q in v['sources'] and v['sources'][q]!=f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected_retained.items()))
ck('exact_twelve_target_titles_active_and_unresolved',set(expected_titles)==latest.keys()|retained and len(expected_titles)==12 and all(a[q]['title']==t and a[q]['is_resolved']=='False' and a[q]['ground_truth']=='' for q,t in expected_titles.items()))
ck('no_self_comparative_retained_check',all(v['forecasts'][q]==p for q,p in expected_retained.items()) and 'expected_retained={' in (m/f'build_review_{DAY}.py').read_text() and 'v[\'forecasts\'][q]==expected.get(q,v[\'forecasts\'][q])' not in (m/f'build_review_{DAY}.py').read_text())
replay={str(x['qid']):x['forecast'] for x in pre['opening_records']}
replay.update(exmap)
ck('full_overlay_replays_actual_opening_and_only_three_updates',len(pre['opening_records'])==131 and set(replay)==set(a) and replay==v['forecasts'] and 'actual_close_records' in pre and len(pre['actual_close_records'])==134 and len(pre['resolved_baseline'])==121)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
bad=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):bad.append(q)
 if not isinstance(p,dict) or any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if not isinstance(p,dict) or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:badnone.append(q)
ck('all_outcome_names_probabilities_and_sums_valid',not bad and not badnums and not badsum)
ck('literal_none_only_explicit_criterion',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'])
ck('watkins_terms_not_completed_transfer',sum(Decimal(str(x)) for x in latest['160265'].values())==Decimal('.205') and latest['160265']['Al Hilal']==.075 and 'personal terms agreed' in research and 'Villa has not accepted a deal' in research and 'stay' not in {k.lower() for k in latest['160265']})
ck('court_request_is_not_hospital_order',retained>={'984539'} and 'party request ≠ court order' in research and 'Tuesday hearing' in research and v['forecasts']['984539']['Shifa International Hospital']==.625)
ck('one_poll_repetition_not_new_result',retained>={'720221'} and 'same** Aug14–15, n=929 poll' in research and 'Tuesday primary not completed' in research and v['forecasts']['720221']['Ryan Elijah']==.74)
ck('kuleba_real_wartime_call_and_residual_mass',retained>={'844962'} and v['forecasts']['844962']==expected_retained['844962'] and sum(Decimal(str(x)) for x in expected_retained['844962'].values())==Decimal('.980') and 'should not wait' in journal and 'postwar-only call' in (m/f'DAILY_{PREV}.md').read_text())
ck('embargo_not_blockade_or_condemnation',retained>={'246629'} and 'indefinite general trade embargo' in research and 'naval blockade' in research and 'political' not in expected_retained['246629'])
ck('official_fda_nomination_not_found_not_placeholder',retained>={'970733'} and 'No new official FDA nomination found' in research and 'an official presidential announcement' in a['970733']['resolution_criteria'].lower() and 'Unknown' not in expected_retained['970733'])
ck('vindman_fundraising_not_primary_result',retained>={'845687'} and 'fundraising' in research.lower() and 'scheduled for August 18, 2026' in a['845687']['resolution_criteria'])
ck('womens_players_not_eliminated_by_schedules',retained>={'260735'} and 'None of five quoted title candidates was eliminated' in research and 'Sabalenka .33' in research and 'Gauff .13' in research)
ck('mens_title_eliminated_shelton_removed',latest['372528']==expected['372528'] and 'Ben Shelton' not in latest['372528'] and '4–6, 4–6' in research and 'not withdrawal' in research and 'Daniil Medvedev' in latest['372528'] and sum(Decimal(str(x)) for x in latest['372528'].values())==Decimal('.705'))
ck('major_unlisted_men_survivors_not_zero',latest['372528']['Alexander Zverev']==.29 and 'de Minaur' in journal and 'Cobolli' in journal and sum(Decimal(str(x)) for x in latest['372528'].values())<1)
ck('medvedev_r2_outcome_and_conditional_not_conflated',latest['418046']==expected['418046'] and 'Marco Trungelliti' not in latest['418046'] and 'Aleksandar Kovacevic' not in latest['418046'] and 'Nakashima **beat Kovacevic**' in research and 'No completed Medvedev–Nakashima result was retrieved' in research)
ck('medvedev_verified_route_not_full_event_result',all(s in journal for s in ['Rublev or Nuno Borges','Fritz–Mérida Aguilar','Fonseca–O\'Connell','No qualifying Medvedev match loss or withdrawal exists yet']))
ck('conditional_unallocated_mass_is_not_fake_event',abs(sum(latest['418046'].values())-.600)<1e-12 and 'Unallocated `.400`' in journal and 'None' not in latest['418046'] and 'Cancelled' not in latest['418046'])
ck('alcaraz_conditional_target_not_third_party_confirmation',retained>={'855662'} and 'US Open .77' in research and 'Mouratoglou/Rusedski are third parties' in research and 'future Aug18–20 statements cannot be checked' in research)
ck('humanoid_no_race_result_or_speed_substitution',retained>={'48050'} and 'No official opening-day result' in research and 'today' not in str(v['forecasts']['48050']).lower() and v['forecasts']['48050']['Unitree H1']==.37)
ck('local_discovery_nordstream_false_positive_not_arrest',led['local_discovery']['api_search_units']==0 and led['local_discovery']['records_seen']==4089 and 'Admiral Kuznetsov aircraft carrier' in journal and 'zero hits do not establish news absence' in research)
ck('no_fresh_coverage_overclaim',led['targeted_review_count']==12 and len(latest)==3 and len(retained)==9 and not latest.keys()&retained and 'not claims of fresh comprehensive research' in research and 'This is not a fresh research review of all 131 active qids.' in journal)
ck('all_other_active_qids_remain_covered',set(latest)|retained|{'903565'}|set(led['deferred_no_new_evidence'])==set(a) and all(q in v['forecasts'] for q in led['deferred_no_new_evidence']))
ck('search_accounting_exact_and_unexplained_zero',led['parent_search_calls']==8 and led['delegate_final_reports']['tennis']['search_calls']==7 and led['search_budget_at_open']==15 and led['final_observed_searches_remaining']==0 and led['search_budget_units_consumed_today']==15 and led['unreconciled_accounting_units']==0 and 15-8-7==0 and '15 − 8 − 7 = 0' in research)
ck('delegate_research_only',led['no_delegated_api'].startswith('Completed tennis delegate used seven searches only') and led['delegate_final_reports']['tennis']['forecast_clock_file_calls']==0)
ck('date_cap_not_runtime_calendar',led['evidence_cutoff']==DAY and 'runtime environment\'s later calendar does not expand' in research and 'future Aug18–20' in research)
ck('metadata_not_event_proof_pending_actual_results',opening['metadata_flags_are_not_literal_cutoffs'] is True and 'No completed Medvedev–Nakashima result is known' in journal and 'Tuesday primary not completed' in research)
ck('no_aug17_clock_or_post18_before_audit',
   led['clock_advanced_this_session'] is False
   and led['deliberate_clock_advances_this_session'] == 0
   and state['current_simulation_date'] == DAY
   and state['days'][DAY]['clock_advanced_for_today_close'] is False
   and state['days'][DAY]['deliberate_clock_advances_today'] == 0
   and not (w/'predictions'/f'{TARGET}.json').exists())
ck('explicit_single_isolated_clock_rule','single isolated tool call' in journal and 'no august 17 closing clock call has occurred' in journal.lower() and 'Clock advanced before this recovery audit' not in research)
failed=[k for k,ok in checks.items() if not ok]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'active':len(a),'covered':len(v['forecasts']),'export_records':len(exp),'export_sha256':xsha,'search_units':15,'clock_advanced_for_today_close':False},indent=2))
if failed:raise SystemExit('No August 18 baseline frozen. No clock authorized. Correct objective mismatch, never edit export/market.')
if (m/f'pre_transition_{TARGET}.json').exists() or (m/f'final_audit_{DAY}.json').exists():raise RuntimeError('Do not overwrite frozen target baseline or prior closing audit.')
summary={'total':252,'active':len(a),'covered':len(v['forecasts']),'resolved':len(resolved),'accepted_calls':3,'unique_updates':3,'targeted_review_count':12,'supplemental_local_review':['903565'],'export_records':len(exp),'export_sha256':xsha,'searches_remaining':0,'parent_search_calls':8,'tennis_delegate_searches':7,'search_budget_delta':15,'unreconciled_accounting_units':0}
ap=m/f'final_audit_{DAY}.json'
ap.write_text(json.dumps({'simulation_date':DAY,'status':'passed','timing':'BEFORE the Aug17 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False},ensure_ascii=False,indent=2)+'\n')
bp=m/f'pre_transition_{TARGET}.json'
base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August 17 close for August 18 settlement and active coverage reconciliation','state':summary,'source_export':{'path':f'predictions/{DAY}.json','sha256':xsha,'records':len(exp),'unique_qids':len(exmap),'accepted_api_calls':3,'same_day_refined_qids':[]},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md','prior_recovery_recorded':pre['clock_advanced_before_recovery_audit']}
assert len(base['opening_records'])==131 and len(base['resolved_baseline'])==121
bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
led.update(status='audited_and_frozen_ready_for_one_transition',integrity_audit=f'memory/{ap.name}',pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True,clock_advanced_this_session=False,deliberate_clock_advances_this_session=0)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY
state['question_last_review'].update({q:DAY for q in sorted(latest.keys()|retained)})
state['days'][DAY]={'active_questions_at_start':131,'active_covered_at_start':131,'resolved_questions_at_start':121,'status':'review_audited_ready_for_transition','newly_resolved_incoming_qids':sorted(incoming),'clock_advanced':False,'deliberate_clock_advances':0,'opening_clock_already_reconciled':True,'prior_opening_clock_required_recovery':True,'accepted_api_calls':3,'unique_update_qids':order,'reviewed_unchanged':sorted(retained),'targeted_review_count':12,'supplemental_local_review':['903565'],'accepted_export_records':len(exp),'accepted_export_sha256':xsha,'search_budget_delta':15,'searches_remaining':0,'pre_transition_baseline':f'memory/{bp.name}','pre_transition_baseline_sha256':bsha,'next_day_metadata_flags':[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],'metadata_flags_are_not_literal_cutoffs':True,'no_second_clock_call':True,'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'closing_audited_before_clock':True,'single_isolated_next_day_authorized':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'\n## Closing audit passed — exactly one isolated transition authorized\n\nAll **{len(checks)}/{len(checks)} checks passed before the clock**. Three accepted calls/update qids plus nine fresh retentions cover 12 targeted qids, with a supplemental local-only q903565 check and valid inherited forecasts for every other active qid. Exact **131/131 active coverage and 121 resolved**; all three incoming settlements excluded. Export SHA `{xsha}`. Search accounting **15 − 8 parent − 7 tennis = 0**. Baseline `memory/pre_transition_{TARGET}.json` SHA `{bsha}`, built after the audit. No market, immutable export, forecast or clock changed during the audit. The next-day baseline is immutable closing input. **Exactly one isolated next_day is now authorized. No second advance is permitted after arrival.**\n')
print('FROZEN',bp,'SHA256',bsha)
print('Audited BEFORE any Aug17 closing clock. Exactly one isolated next_day call authorized; no second call after arrival.')
