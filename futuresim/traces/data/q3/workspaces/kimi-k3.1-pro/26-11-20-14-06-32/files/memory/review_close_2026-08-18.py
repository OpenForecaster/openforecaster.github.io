"""Strict Aug18 close audit; no search, forecast, or clock API.
Baseline is frozen only after every substantive check passes.
"""
from pathlib import Path
from decimal import Decimal
import sys,json,math,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-18';PREV='2026-08-17';TARGET='2026-08-19'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
prior=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
state=json.loads((m/'daily_review_state.json').read_text())
journal=(m/f'DAILY_{DAY}.md').read_text();research=(m/f'RESEARCH_{DAY}.md').read_text()
exb=(w/f'predictions/{DAY}.json').read_bytes();exp=json.loads(exb)
xsha=hashlib.sha256(exb).hexdigest();exmap={str(x['question_id']):x['outcomes'] for x in exp}
order=['372528','764491']
expected={
 '372528':{'Alexander Zverev':.3,'Taylor Fritz':.145,'Brandon Nakashima':.115,'Rafael Jodar':.095,'Alex de Minaur':.095},
 '764491':{'Aisha Wahab':.75,'Melissa Hernandez':.25},
}
expected_titles={
 '372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
 '764491':"Who will win the 2026 special election for California's 14th congressional district?",
 '260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
 '48050':'Which humanoid robot will win the opening-day 100-metre race at the 2026 World Humanoid Robot Games in Beijing?',
 '608158':"Who will win the women's singles title at the 2026 US Open?",
 '770763':'Which club will sign Ezri Konsa from Aston Villa during the 2026 summer transfer window?',
 '772246':'If Novak Djokovic and Aryna Sabalenka play mixed doubles together at the 2026 US Open, which pair, if any, will eliminate them?',
 '846721':"Who will be exercising the duties of governor of Mexico's Sinaloa state on August 21, 2026?",
 '855662':'As of August 20, 2026, which tournament will Carlos Alcaraz have confirmed as his planned return from his wrist injury?',
 '891014':"Who will win the men's singles title at the 2026 US Open?",
 '903565':"Which Ukrainian suspect, if any, will be arrested in August 2026 in connection with Germany's investigation into the Nord Stream pipeline bombings?",
 '916964':'Which armed group will the United States explicitly identify as an Iranian proxy in an August 2026 designation update?',
}
retained={
 '260735':{'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08},
 '48050':{'Unitree H1':.37,'Tien Kung Ultra':.25,'Lightning (Robotics D1)':.16,'MirrorMe Bolt':.1,'Booster T1':.02},
 '608158':{'Aryna Sabalenka':.34,'Elena Rybakina':.18,'Mirra Andreeva':.14,'Coco Gauff':.12,'Iga Swiatek':.1},
 '770763':{'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075},
 '772246':{'Errani and Vavassori':.025,'Swiatek and Ruud':.025,'Rybakina and Fritz':.015,'Andreeva and Medvedev':.005,'Navarro and Sinner':.005},
 '846721':{'Yeraldine Bonilla Valverde':.94,'Rubén Rocha Moya':.05},
 '855662':{'US Open':.77,'Cincinnati Open':.005,'Winston-Salem Open':.06,'National Bank Open (Montreal)':.005,'Laver Cup':.025},
 '891014':{'Jannik Sinner':.43,'Carlos Alcaraz':.21,'Alexander Zverev':.12,'Ben Shelton':.07,'Novak Djokovic':.06},
 '903565':{'None':.98},
 '916964':{'Kata’ib Hezbollah':.12,'Asa’ib Ahl al-Haq':.1,'Harakat al-Nujaba':.08,'Kata’ib Sayyid al-Shuhada':.07,'Ansar Allah (Houthis)':.03},
}
new=set(opening['forecast_exclusions']);expected_new={'160265','246629','418046','720221','844962','845687','970733','984539'}
checks={}
def ck(n,x):checks[n]=bool(x)
ck('current_market_dimensions_coverage_and_no_errors',len(v['rows'])==252 and len(a)==len(v['forecasts'])==123 and len(resolved)==129 and not v['errors'] and set(a)==set(v['forecasts']))
ck('literal_market_boolean_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' for r in resolved.values()))
ck('eight_new_settlements_exact_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(a) and new.isdisjoint(exmap))
ck('authorized_previous_close_and_baseline_integrity',opening['closing_audit_timing']=='BEFORE the Aug17 closing clock call' and opening['premature_clock_event'] is False and hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()=='73c8e4c0730a5f5e8996f313c849d610f35154f39ac2c6bd532dccf09e1b880f')
prior_audit=json.loads((m/f'final_audit_{PREV}.json').read_text())
ck('aug17_prior_forecast_overlay_immutable',pre['forecast_overlay_audit_sha256']==hashlib.sha256((m/'final_audit_2026-08-17.json').read_bytes()).hexdigest() and prior_audit['status']=='passed' and prior_audit['clock_advanced'] is False)
ck('current_export_exact_two_unique_call_order',len(exp)==len(exmap)==2 and [str(x['question_id']) for x in exp]==order and exmap==expected)
ck('every_export_record_active_title_now',all(q in a and a[q]['is_resolved']=='False' for q in exmap) and all(a[q]['title']==expected_titles[q] for q in exmap))
ck('twelve_review_scope_titles_active',set(expected_titles)==set(expected)|set(retained) and len(expected_titles)==12 and all(a[q]['title']==t for q,t in expected_titles.items()))
ck('updates_from_today_and_retained_not_refetched',all(v['sources'][q]==f'predictions/{DAY}.json' for q in expected) and all(v['sources'][q]!=f'predictions/{DAY}.json' for q in retained))
ck('retained_distributions_not_self_comparing',all(v['forecasts'][q]==p for q,p in retained.items()))
replay={str(x['qid']):x['forecast'] for x in pre['opening_records']};replay.update(exmap)
replayed_active={q:p for q,p in replay.items() if q in a}
ck('all_123_replayed_from_frozen_close_two_patches_and_eight_settlement_exclusions',len(pre['opening_records'])==131 and set(replay)==set(a)|new and replayed_active==v['forecasts'] and len(pre['resolved_baseline'])==121)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'};badshape=[];badnum=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if not isinstance(p,dict) or any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnum.append(q)
 if not isinstance(p,dict) or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:badnone.append(q)
ck('all_123_outcome_shapes_nums_and_sums_valid',not badshape and not badnum and not badsum)
ck('none_is_explicit_and_no_fake_stay',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'] and all(k.lower()!='stay' for p in v['forecasts'].values() for k in p))
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
ck('mens_actual_medvedev_elimination_removed','Daniil Medvedev' not in expected['372528'] and expected['372528']['Brandon Nakashima']==.115 and resolved['418046']['ground_truth']=='Brandon Nakashima' and any(x['qid']=='418046' and x['truth']=='Brandon Nakashima' for x in settle['newly_resolved']) and 'brandon nakashima as medvedev' in research.lower())
ck('men_key_r16_results_and_field_preserved',all(s in research for s in ['7–6(4), 7–6(6)','7–5, 7–6(3)','6–2, 6–1']) and 'Cobolli, Musetti and Auger-Aliassime' in research and 'No R3 Fritz result is asserted' in research and sum(Decimal(str(x)) for x in expected['372528'].values())==Decimal('.750'))
ck('future_aug19_article_explicitly_excluded','date_publish `2026-08-19`' in research and 'explicitly excluded' in research and 'No R3 Fritz result is asserted' in research)
ck('womens_not_assigned_future_results',retained['260735']['Aryna Sabalenka']==.33 and 'no valid new completed R3 result for Sabalenka, Gauff or Andreeva' in research)
ck('california_open_race_not_premature_result',expected['764491']['Aisha Wahab']==.75 and 'Neither source announces or projects a winner' in research and '$3.7m' in research and 'just under $400,000' in research)
ck('humanoid_claim_not_race_winner','manufacturer claim' in research and 'not official race finishes' in journal and retained['48050']['Unitree H1']==.37)
ck('transfers_not_official_signatures','Konsa links/rejected bid and Savinho verbal/club-level reports are not official transfers' in journal and retained['770763']=={'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075} and v['forecasts']['225772']=={'Tottenham Hotspur':.86,'Arsenal':.01})
ck('bounded_local_check_not_absence_proof','no current corpus finding establishes a new governor of sinaloa, an alcaraz personal return confirmation' in journal.lower() and 'This is not proof of nonexistence' in research and 'Explicit `None` in the criteria remains permitted' in research)
ck('date_cap_and_no_web',research.startswith('# August 18, 2026') and 'Official evidence cutoff: 2026-08-18' in research and 'Native web access is disabled' in research)
ck('no_completed_delegate_used_or_partial_research_overclaim','No partial transcript' in research and 'No completed delegate final report was used' in research and 'No partial execution output was used as evidence' in journal)
ck('search_exhaustion_correctly_recorded',all(s in research for s in ['global 3,000-search quota','Parent successful searches today: **0**','Failed searches do not count as positive evidence']))
ck('targeted_scope_not_complete_market_overclaim','12 targeted active qids' in research and 'not a fresh comprehensive review of all 123' in research and 'This is not a fresh research review' not in research and len(expected)+len(retained)==12)
ck('no_aug18_closing_call_yet',state['current_simulation_date']==DAY and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and not (w/f'predictions/{TARGET}.json').exists())
ck('single_isolated_close_rule_recorded','one isolated call, only after a passing substantive audit and an immutable next-day baseline freeze' in journal)
pending=set(a)-set(expected)-set(retained)
ck('uncovered_set_explicitly_only_nonfresh_research_qids',pending and set(a)==pending|set(expected)|set(retained) and all(q in v['forecasts'] for q in pending))
failed=[k for k,ok in checks.items() if not ok]
summary={'total':252,'active':123,'covered':123,'resolved':129,'accepted_calls':2,'unique_updates':2,'reviewed_unchanged':10,'targeted_review_count':12,'export_records':len(exp),'export_sha256':xsha,'successful_search_calls':0,'quota_exhaustion_error':True,'completed_delegate_reports_used':0,'no_future_dated_evidence':True}
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('No August 19 baseline frozen. No clock authorized. Objective state/evidence mismatch must be corrected, never by editing exports or market.')
for p in [m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json',m/f'accepted_calls_{DAY}.json']:
 if p.exists():raise RuntimeError(f'Do not overwrite audit/baseline/ledger: {p}')
accepted={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Two updated active forecasts and ten freshly reviewed retentions; no claim of comprehensive fresh research on all 123 active questions.','accepted_call_count':2,'unique_question_count':2,'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'research_source':'parent_local_source_review_and_actual_market_state'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'deferred_no_new_evidence':sorted(pending),'search_success_count':0,'search_attempt_returned_global_exhaustion':1,'delegate_final_reports_used':0,'partial_agent_transcripts_used':False,'local_evidence_is_bounded':True,'current_export':{'path':f'predictions/{DAY}.json','records':len(exp),'unique_qids':len(exmap),'sha256':xsha},'incoming_settlements_excluded':sorted(new),'research_notebook':f'memory/RESEARCH_{DAY}.md','closing_journal':f'memory/DAILY_{DAY}.md','clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0}
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE the Aug18 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August 18 close for August 19 settlement and active coverage reconciliation','state':summary,'source_export':accepted['current_export']|{'accepted_api_calls':2,'same_day_refined_qids':[]},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(base['opening_records'])==123 and len(base['resolved_baseline'])==129
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
accepted.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,integrity_audit=f'memory/{ap.name}',clock_authorized_once_isolated=True)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(accepted,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY
state['question_last_review'].update({q:DAY for q in expected_titles})
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=2,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=12,accepted_export_records=len(exp),accepted_export_sha256=xsha,search_budget_delta=0,search_global_quota_exhausted=True,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],metadata_flags_are_not_literal_cutoffs=True,no_second_clock_call=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'\n## Closing audit passed — one isolated transition authorized\n\nAll **{len(checks)}/{len(checks)} direct checks passed before the clock**. Two accepted qids and ten targeted retentions were reconciled, while all 123 current active forecasts validate and all 129 resolved questions are excluded. Exact export SHA `{xsha}`. The frozen baseline `memory/pre_transition_{TARGET}.json` has SHA `{bsha}`. Successful search calls today: zero after confirmed global quota exhaustion; no completed agent report or partial transcript was used, and future-dated publication content was excluded. **Exactly one isolated next_day call is now authorized. No second advance after arrival is permitted to clean up next-day review.**\n')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call authorized after successful pre-close audit.')
