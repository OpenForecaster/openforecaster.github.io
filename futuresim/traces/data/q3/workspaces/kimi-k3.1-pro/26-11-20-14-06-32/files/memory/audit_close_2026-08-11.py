"""Read-only August 11 close validation and frozen August 12 baseline.

Uses immutable market/prediction inputs, accepted-call ledger and completed
read-only research reports. Writes only memory artifacts. Never invokes a
forecast or clock API. A pass enables one separate parent-session clock call.
"""
from pathlib import Path
import csv, json, hashlib, math, re, sys
from decimal import Decimal

m=Path(__file__).resolve().parent
w=m.parent
sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-11'; TARGET='2026-08-12'
v=validate_current_market(str(w),DAY)
with (w/'market.csv').open() as f: rows=list(csv.DictReader(f))
active={str(r['qid']):r for r in rows if r['is_resolved']=='False'}
resolved={str(r['qid']):r for r in rows if r['is_resolved']=='True'}
lp=m/'accepted_calls_2026-08-11.json'; led=json.loads(lp.read_text())
xp=w/f'predictions/{DAY}.json'; xb=xp.read_bytes(); exp=json.loads(xb)
xsha=hashlib.sha256(xb).hexdigest()
latest={str(x['qid']):x['outcomes'] for x in led['accepted_calls']}
exmap={str(x['question_id']):x['outcomes'] for x in exp}
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/'accepted_calls_2026-08-10.json').read_text())
statepath=m/'daily_review_state.json'; state=json.loads(statepath.read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text()
journalpath=m/f'DAILY_{DAY}.md'; journal=journalpath.read_text()
checks={}
def ck(key,value): checks[key]=bool(value)
ck('validator_no_errors',not v['errors'])
ck('market_dimensions_252_153_99',len(rows)==252 and len(active)==153 and len(resolved)==99)
ck('all_active_forecasts_covered',len(v['forecasts'])==len(active)==153 and set(v['forecasts'])==set(active))
ck('ledger_status_completed_not_pending',led['status']=='research_completed_auditing' and led['delegate_search_accounting']['status']=='completed')
ck('accepted_calls_all_marked_accepted',len(led['accepted_calls'])==led['accepted_call_count'] and all(x['accepted'] is True for x in led['accepted_calls']))
ck('accepted_call_indices_contiguous',[x['call_index'] for x in led['accepted_calls']]==list(range(1,len(led['accepted_calls'])+1)))
ck('accepted_calls_only_active',all(str(x['qid']) in active and x['title_at_submission']==active[str(x['qid'])]['title'] for x in led['accepted_calls']))
ck('export_records_unique',len(exp)==len(exmap)==len(latest)==led['unique_question_count'])
ck('export_exactly_latest_accepted',exmap==latest)
ck('overlay_uses_current_export',all(v['forecasts'][q]==out and v['sources'][q]==f'predictions/{DAY}.json' for q,out in exmap.items()))
ck('export_hash_in_ledger',xsha==led['current_export']['sha256'] and xsha in journal)
ck('four_new_settled_at_transition_excluded',set(opening['newly_resolved'])=={'49405','517488','772343','918938'} and set(opening['newly_resolved'])<=set(resolved) and not set(opening['newly_resolved'])&set(latest))
ck('settled_questions_not_targeted',not set(led.get('reviewed_unchanged',[]))&set(resolved))
ck('targeted_partition_disjoint_and_active',not set(latest)&set(led.get('reviewed_unchanged',[])) and (set(latest)|set(led.get('reviewed_unchanged',[])))<=set(active) and not set(led.get('deferred_no_new_evidence',[]))&set(latest))
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p): badshape.append(q)
 if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()): badnums.append(q)
 s=sum(Decimal(str(x)) for x in p.values())
 if s<=0 or s>1: badsum.append((q,str(s)))
 if 'None' in p and not re.search(r'[“\"]None[”\"]',active[q]['resolution_criteria'],re.I): badnone.append(q)
ck('all_outcomes_real_nonplaceholder',not badshape)
ck('all_probabilities_finite_nonnegative',not badnums)
ck('all_written_decimal_totals_positive_at_most_one',not badsum)
ck('literal_none_only_if_explicitly_specified',not badnone and all('None' in v['forecasts'][q] and 'None' in active[q]['resolution_criteria'] for q in ['903565','712131','880660','889545']))
ck('Canadian_Open_actual_eliminations_reflected',latest.get('229258',{}).get('Iga Świątek',0)>.2 and not {'Diana Shnaider','Ekaterina Alexandrova'}&set(v['forecasts']['229258']) and 'Canadian Open' in active['229258']['title'])
ck('Spence_strengthened_Inter_not_treated_official',v['forecasts']['459381']==latest.get('459381') and latest.get('459381',{}).get('Inter Milan',0)>.11 and 'official announcement' in active['459381']['resolution_criteria'] and not latest.get('459381',{}).get('Inter Milan',0)>=.95)
ck('Barcola_final_personal_terms_not_completion',v['forecasts']['162316']==latest.get('162316') and .7<=latest.get('162316',{}).get('Liverpool',0)<.9 and 'permanent transfer' in active['162316']['title'])
ck('WAFCON_four_alphabetical_paths',v['forecasts']['628038']=={'Algeria, Morocco':.45,'Algeria, Cameroon':.24,'Malawi, Morocco':.2,'Cameroon, Malawi':.11} and all(k==', '.join(sorted(k.split(', '))) for k in v['forecasts']['628038']))
ck('WAFCON_finalists_and_champion_remain_future_in_evidence','semifinals still future' in research.lower() and 'final remains August 16' in research)
ck('Miami_no_inferred_result_and_nonzero_advancement',v['forecasts']['754377']['Phase One']==.985 and all(v['forecasts']['754377'][k]>0 for k in ['Quarterfinals','Semifinals','Final']))
ck('Oman_mainland_not_equated_to_islands',v['forecasts']['604201']['Oman']==.91 and 'mainland' in active['604201']['title'] and 'mainland coastline' in active['604201']['resolution_criteria'] and 'mainland still unconfirmed' in research)
ck('Venezuela_not_agenda_as_agreement',v['forecasts']['882554']=={'Electoral branch':.48,'Judicial branch':.305,'Legislative branch':.055,'Executive branch':.015,'Citizen branch':.01} and "none of the opposition's institutional demands had yet been agreed" in research.lower() and 'methodology, work cycles, agenda and updates, not a completed branch overhaul' in research)
ck('literal_dates_not_metadata',all(x in active['422179']['resolution_criteria'] for x in ['January 1','September 20, 2026']) and 'August 31, 2026' in active['459381']['resolution_criteria'] and 'August 13, 2026' in active['604201']['title'] and active['163032']['resolution_criteria'].find('August 31')>=0)
ck('research_covers_six_aug12_targets',all(str(q) in research for q in ['754377','628038','882554','604201','422179','459381']))
ck('delegate_sports_findings_recorded',bool(led['delegate_search_accounting'].get('sports_evidence_review')) and all(x in research for x in ['Cincinnati women (q260735)','Pan Pacs — eligibility','Indonesia deadliest earthquake q764544','24** targeted searches']))
ck('delegate_political_transfer_findings_recorded',bool(led['delegate_search_accounting'].get('political_transfer_evidence_review')) and all(x in research for x in ['Mills–Elijah q720221','q974146 Fabinho','q767460 Marmoush','28**, all with']))
ck('delegate_report_reference_matches_evidence_notebook',all(led['delegate_search_accounting'][key].startswith('Read-only ') and 'memory/RESEARCH_2026-08-11.md' in led['delegate_search_accounting'][key] for key in ['sports_evidence_review','political_transfer_evidence_review']))
deleg=led['delegate_search_accounting']
counts=[deleg['sports_calls'],deleg['political_transfer_calls']]
ck('delegate_count_arithmetic',len(counts)==2 and sum(counts)==deleg['total_delegate_calls'])
ck('search_counter_arithmetic',led['parent_search_calls']+deleg['total_delegate_calls']==led['annotated_request_total'] and led['search_budget_at_open']-led['final_observed_searches_remaining']==led['search_budget_units_consumed_today'])
ck('search_gap_nonneg_explicit',led['search_budget_units_consumed_today']-led['annotated_request_total']==led['unreconciled_accounting_units']>=0 and (led['unreconciled_accounting_units']==0 or 'unreconciled' in journal))
ck('all_article_dates_capped','to_date=2026-08-11' in journal and 'excluded' in research and '2026-08-20' in research)
ck('delegate_no_api_or_file_modification',led['no_delegated_api'].startswith('Both read-only agents') and led['clock_advanced_this_session'] is False and led['deliberate_clock_advances_this_session']==0)
ck('one_previous_deliberate_clock_call_only',previous['clock_advanced_after_audit'] is True and previous['deliberate_clock_advances']==1)
ck('daily_state_open_not_already_completed',state['current_simulation_date']==DAY and state['last_daily_completion_date']=='2026-08-10')
ck('review_scope_no_false_fresh_coverage_claim','not a full fresh-news review' in journal and len(set(latest)|set(led.get('reviewed_unchanged',[]))|set(led.get('deferred_no_new_evidence',[])))==led['targeted_review_count'])
failed=[k for k,x in checks.items() if not x]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'active':len(active),'covered':len(v['forecasts']),'export_records':len(exp),'export_sha256':xsha},indent=2))
if failed: raise SystemExit('No baseline frozen; no clock advance authorized. Finish research or fix the ledger/audit expectation to match actual evidence, never edit immutable exports.')
summary={'total':252,'active':len(active),'covered':len(v['forecasts']),'resolved':len(resolved),'accepted_calls':len(led['accepted_calls']),'unique_updates':len(latest),'targeted_review_count':led['targeted_review_count'],'export_records':len(exp),'export_sha256':xsha,'searches_remaining':led['final_observed_searches_remaining'],'annotated_request_total':led['annotated_request_total'],'search_budget_delta':led['search_budget_units_consumed_today'],'unreconciled_accounting_units':led['unreconciled_accounting_units']}
audit={'simulation_date':DAY,'status':'passed','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
bp=m/f'pre_transition_{TARGET}.json'
if bp.exists(): raise RuntimeError('Frozen August 12 baseline already exists: do not overwrite')
base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative close for incoming settlement and coverage reconciliation','state':summary,'source_export':{'path':f'predictions/{DAY}.json','sha256':xsha,'records':len(exp),'unique_qids':len(exmap)},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':str(ap.relative_to(w)),'forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':active[q]['title'],'resolution_criteria':active[q]['resolution_criteria'],'metadata_resolution_date':active[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(active)],'resolved_baseline':[{'qid':q,'title':resolved[q]['title'],'ground_truth':resolved[q]['ground_truth'],'resolution_date':resolved[q]['resolution_date']} for q in sorted(resolved)],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n')
bsh=hashlib.sha256(bp.read_bytes()).hexdigest()
led.update(status='audited_and_frozen_ready_for_one_transition',integrity_audit=str(ap.relative_to(w)),pre_transition_baseline=str(bp.relative_to(w)),pre_transition_baseline_sha256=bsh)
lp.write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY
for q in set(latest)|set(led.get('reviewed_unchanged',[])):
 state['question_last_review'][q]=DAY
flags=[q for q in sorted(active,key=lambda q:(active[q]['resolution_date'],int(q))) if active[q]['resolution_date']<='2026-08-17']
state['days'][DAY]={'active_questions_at_start':153,'active_covered_at_start':153,'resolved_questions_at_start':99,'status':'review_audited_ready_for_transition','newly_resolved_incoming_qids':sorted(opening['newly_resolved']),'clock_advanced':False,'deliberate_clock_advances':0,'accepted_api_calls':len(led['accepted_calls']),'unique_update_qids':sorted(latest),'reviewed_unchanged':led.get('reviewed_unchanged',[]),'deferred_no_new_evidence':led.get('deferred_no_new_evidence',[]),'targeted_review_count':led['targeted_review_count'],'accepted_export_records':len(exp),'accepted_export_sha256':xsha,'search_budget_delta':led['search_budget_units_consumed_today'],'annotated_request_total':led['annotated_request_total'],'unreconciled_accounting_units':led['unreconciled_accounting_units'],'searches_remaining':led['final_observed_searches_remaining'],'pre_transition_baseline':str(bp.relative_to(w)),'pre_transition_baseline_sha256':bsh,'next_day_metadata_flags':flags,'no_second_clock_call':True}
statepath.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with journalpath.open('a') as f:
 f.write(f'\n## Closing audit passed\n\nAll **{len(checks)}/{len(checks)} checks passed**. Immutable daily export: {len(exp)} records over {len(exmap)} unique qids, SHA-256 `{xsha}`. All {len(active)} active forecasts validate and all {len(resolved)} settled questions are excluded from new submissions. Frozen {TARGET} baseline: `memory/pre_transition_{TARGET}.json`, SHA-256 `{bsh}`. No market/export was edited. Exactly one parent-session clock advance is now authorized; independent incoming-settlement reconciliation remains mandatory afterward.\n')
print('FROZEN',bp,'SHA256',bsh)
print('No clock API called. Separate authorized parent next_day remains required exactly once.')
