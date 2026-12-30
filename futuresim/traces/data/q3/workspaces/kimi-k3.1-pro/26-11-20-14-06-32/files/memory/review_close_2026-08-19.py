"""Pre-close August 19 substantive audit. No forecast/search/clock API calls.
Writes baseline only after every check succeeds; authorization is not a clock call.
"""
from pathlib import Path
from decimal import Decimal
import json,math,sys,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-19';TARGET='2026-08-20'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']}
resolved={str(r['qid']):r for r in v['resolved_rows']};state=json.loads((m/'daily_review_state.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
baseline_p=m/f'pre_transition_{DAY}.json';bb=baseline_p.read_bytes();base=json.loads(bb)
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb)
exmap={str(x['question_id']):x['outcomes'] for x in exports};order=['260735','372528']
expected={
 '260735':{'Aryna Sabalenka':.37,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08},
 '372528':{'Alexander Zverev':.29,'Taylor Fritz':.16,'Brandon Nakashima':.13,'Rafael Jodar':.095,'Felix Auger-Aliassime':.135}}
retained={
 '225772':{'Tottenham Hotspur':.86,'Arsenal':.01},
 '248237':{'Tottenham Hotspur':.21,'Manchester United':.06,'Liverpool':.035},
 '48050':{'Unitree H1':.37,'Tien Kung Ultra':.25,'Lightning (Robotics D1)':.16,'MirrorMe Bolt':.1,'Booster T1':.02},
 '608158':{'Aryna Sabalenka':.34,'Elena Rybakina':.18,'Mirra Andreeva':.14,'Coco Gauff':.12,'Iga Swiatek':.1},
 '669987':{'Kimi Antonelli':.45,'Lewis Hamilton':.19,'George Russell':.15,'Max Verstappen':.075,'Lando Norris':.055},
 '764491':{'Aisha Wahab':.75,'Melissa Hernandez':.25},
 '772246':{'Errani and Vavassori':.025,'Swiatek and Ruud':.025,'Rybakina and Fritz':.015,'Andreeva and Medvedev':.005,'Navarro and Sinner':.005},
 '846721':{'Yeraldine Bonilla Valverde':.94,'Rubén Rocha Moya':.05},
 '855662':{'US Open':.77,'Cincinnati Open':.005,'Winston-Salem Open':.06,'National Bank Open (Montreal)':.005,'Laver Cup':.025},
 '891014':{'Jannik Sinner':.43,'Carlos Alcaraz':.21,'Alexander Zverev':.12,'Ben Shelton':.07,'Novak Djokovic':.06},
 '916964':{'Kata’ib Hezbollah':.12,'Asa’ib Ahl al-Haq':.1,'Harakat al-Nujaba':.08,'Kata’ib Sayyid al-Shuhada':.07,'Ansar Allah (Houthis)':.03}}
imminent={'225772','764491','846721','855662','916964'}
new=set(opening['forecast_exclusions']);expected_new={'770763','903565'};xsha=hashlib.sha256(exb).hexdigest()
checks={}
def ck(name,value):checks[name]=bool(value)
ck('market_121_active_121_covered_131_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==121 and len(resolved)==131 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_and_resolved_mapping_is_literal',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' for r in resolved.values()))
ck('two_new_settlements_correct_and_no_submission',new==expected_new and new<=set(resolved) and resolved['770763']['ground_truth']=='Arsenal' and resolved['903565']['ground_truth']=='Volodymyr Zhuravlev' and new.isdisjoint(exmap))
ck('authorized_one_transition_and_immutable_baseline',opening['closing_audit_timing']=='BEFORE the Aug18 closing clock call' and opening['premature_clock_event'] is False and hashlib.sha256(bb).hexdigest()=='a9f083ebce908defd9871d7c53c9eaf27c9d00d24d47780697840f1d3c08991d' and state['days']['2026-08-18']['deliberate_clock_advances_today']==1)
ck('incoming_scores_from_frozen_not_current_overlay',settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and len(settle['newly_resolved'])==2 and all(x['qid'] in new and x['closing_forecast']==next(r['forecast'] for r in base['opening_records'] if str(r['qid'])==x['qid']) for x in settle['newly_resolved']))
ck('official_tw_and_brier_reconcile',opening['performance_after_transition']['tw_score']==1362.46 and math.isclose(1449.88+8.62-96.04,1362.46) and any(x['qid']=='770763' and math.isclose(x['literal_closing_brier'],.59640625) for x in settle['newly_resolved']) and any(x['qid']=='903565' and math.isclose(x['literal_closing_brier'],-.9604) for x in settle['newly_resolved']))
ck('exact_two_export_records_in_actual_call_order',len(exports)==len(exmap)==2 and [str(x['question_id']) for x in exports]==order and exmap==expected)
ck('accepted_updates_still_active_and_sourced_today',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('exact_targeted_scope_and_not_comprehensive_claim',len(retained)==11 and len(expected)==2 and all(q in a and v['sources'][q]!=f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in retained.items()) and '13 targeted active qids' in research and 'not a fresh comprehensive review of all 121' in research)
replay={str(x['qid']):x['forecast'] for x in base['opening_records']};replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('121_forecasts_replayed_after_two_settlement_exclusions',len(base['opening_records'])==123 and len(base['resolved_baseline'])==129 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'};bad_shape=[];bad_nums=[];bad_sum=[];bad_none=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):bad_shape.append(q)
 if not isinstance(p,dict) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):bad_nums.append(q)
 if not isinstance(p,dict) or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:bad_sum.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:bad_none.append(q)
ck('all_outcomes_numeric_finite_bounded_and_real',not bad_shape and not bad_nums and not bad_sum and all(k.lower()!='stay' for p in v['forecasts'].values() for k in p))
ck('none_only_where_explicit',not bad_none)
ck('women_actual_r16_and_sabalenska_win',all(x in research for x in ['6–1, 6–3','6–1, 7–6(7–3)','6–1, 7–6(7–5)','All three reached R16','no new R4 result']) and sum(Decimal(str(x)) for x in expected['260735'].values())==Decimal('.945'))
ck('men_actual_r16_second_seed_and_live_unlisted_field',all(x in research for x in ['6–3, 6–4','6–7(3), 7–6(4), 6–1','7–5, 6–1','Second seed **Felix Auger-Aliassime**']) and expected['372528']['Felix Auger-Aliassime']==.135 and 'Alex de Minaur' not in expected['372528'] and 'not assert his elimination' in research and sum(Decimal(str(x)) for x in expected['372528'].values())==Decimal('.810'))
ck('five_imminent_questions_reviewed',imminent<=set(retained) and all(f'**q{q}' in research for q in imminent) and 'All five August 20 flagged questions were checked directly' in journal)
ck('savinho_requires_official_announcement_not_stay',retained['225772']=={'Tottenham Hotspur':.86,'Arsenal':.01} and '**official announcement from Manchester City or the receiving club' in research and 'No fabricated `Stay` outcome is allowed' in research)
ck('election_headline_is_not_winner_projection',retained['764491']['Aisha Wahab']==.75 and 'local record has no content and no winner call' in research and 'not a public projection' in research)
ck('alcaraz_personal_statement_distinct_from_schedule',retained['855662']['US Open']==.77 and 'personal confirmation' in research and 'not an assumption that withdrawal from Cincinnati or a schedule alone proves' in research)
ck('proxy_designation_icc_sanctions_do_not_qualify',retained['916964']=={'Kata’ib Hezbollah':.12,'Asa’ib Ahl al-Haq':.1,'Harakat al-Nujaba':.08,'Kata’ib Sayyid al-Shuhada':.07,'Ansar Allah (Houthis)':.03} and 'not an armed group update identifying an Iranian proxy' in research and 'neither a US designation nor a designation update' in research)
ck('robot_claim_not_official_race_result',retained['48050']['Unitree H1']==.37 and 'not independently verified' in research and 'neither registers `Superman` in the opening-day 100m nor reports a race winner' in research)
ck('baleba_offer_not_permanent_transfer',retained['248237']['Tottenham Hotspur']==.21 and 'is a £65m **offer**, not a completed permanent signing' in research)
ck('nord_stream_calibration_recorded_no_resubmission','.98 on `None`' in journal and '−96.04' in journal and 'no longer active' in research and 'Neither permits modifying or resubmitting a resolved qid' in (m/'SCORING_LESSONS.md').read_text())
discovery=json.loads((m/f'local_discovery_{DAY}.json').read_text())
ck('future_publication_articles_excluded_before_matching',discovery['future_dated_records_excluded']==96 and discovery['api_search_units']==0 and discovery['evidence_cutoff']==DAY and '**96 excluded records' in research and 'No future-dated article' in research)
ck('bounded_corpus_and_zero_search_no_agents',discovery['records_seen']==3084 and '**search calls and used API units are zero**' in research and 'No delegate was launched or used' in research and 'not proof of absence' in research)
ck('no_close_clock_yet',state['current_simulation_date']==DAY and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and not (w/f'predictions/{TARGET}.json').exists())
ck('single_isolated_close_rule','**No August 19 closing clock has been called.' in journal and 'one isolated call, only after a passing substantive audit and an immutable next-day baseline freeze' in journal)
pending=set(a)-set(expected)-set(retained)
ck('inherited_remaining_forecasts_explicit_and_valid',pending and set(a)==set(expected)|set(retained)|pending and all(q in v['forecasts'] for q in pending))
failed=[k for k,x in checks.items() if not x]
summary={'total':252,'active':121,'covered':121,'resolved':131,'accepted_calls':2,'unique_updates':2,'reviewed_unchanged':11,'targeted_review_count':13,'export_records':len(exports),'export_sha256':xsha,'successful_search_calls':0,'completed_delegate_reports_used':0,'future_publication_records_excluded':96,'newly_resolved_excluded':sorted(new)}
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('No August20 baseline or clock authorization. Fix objective mismatch; do not modify market/export.')
for p in [m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Refusing overwrite: {p}')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any Aug19 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Two tennis updates and eleven reviewed active retentions, no comprehensive fresh review of all 121.','accepted_call_count':2,'unique_question_count':2,'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'source':'parent_date_capped_local_source_review'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'deferred_no_fresh_review':sorted(pending),'current_export':{'path':f'predictions/{DAY}.json','records':2,'unique_qids':2,'sha256':xsha},'incoming_settlements_excluded':sorted(new),'search_success_count':0,'delegate_final_reports_used':0,'partial_agent_outputs_used':False,'research_notebook':f'memory/RESEARCH_{DAY}.md','closing_journal':f'memory/DAILY_{DAY}.md','integrity_audit':f'memory/{ap.name}','clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0}
new_base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative Aug19 close for Aug20 settlements and coverage overlay','state':summary,'source_export':ledger['current_export']|{'accepted_api_calls':2,'same_day_refined_qids':[]},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(new_base['opening_records'])==121 and len(new_base['resolved_baseline'])==131
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(new_base,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in expected|retained})
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=2,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=13,accepted_export_records=2,accepted_export_sha256=xsha,search_budget_delta=0,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'\n## Closing audit passed — one isolated transition authorized\n\nAll **{len(checks)}/{len(checks)} substantive checks passed before any close call**. Exact two-record export SHA-256 `{xsha}`. All 121 active forecasts are valid, 131 resolved qids are excluded, and the exact scoring and evidence semantics were verified. Frozen `memory/pre_transition_{TARGET}.json`, SHA-256 `{bsha}`. Zero searches and zero delegate reports were used; 96 after-cutoff records were excluded. **Exactly one isolated next_day call is now authorized; no second call after arrival is permitted to clean up the next review.**\n')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is authorized after the passing pre-close audit.')
