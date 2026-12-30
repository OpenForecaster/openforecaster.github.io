"""Read-only August 12 close. Freeze only a reconciled state; no forecast/clock API."""
from pathlib import Path
import csv,json,hashlib,math,re,sys
from decimal import Decimal
m=Path(__file__).resolve().parent;w=m.parent;sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-12';TARGET='2026-08-13';PREV='2026-08-11'
v=validate_current_market(str(w),DAY)
assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']) for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
state=json.loads((m/'daily_review_state.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
expath=w/'predictions'/f'{DAY}.json';xb=expath.read_bytes();exp=json.loads(xb)
xsha=hashlib.sha256(xb).hexdigest()
latest={str(x['qid']):x['outcomes'] for x in led['accepted_calls']}
exmap={str(x['question_id']):x['outcomes'] for x in exp}
checks={}
def ck(k,value):checks[k]=bool(value)
ck('market_dimensions',len(v['rows'])==252 and len(a)==147 and len(res)==105)
ck('all_active_covered',len(v['forecasts'])==147 and set(a)==set(v['forecasts']) and not v['errors'])
ck('ledger_research_complete',led['status']=='research_completed_auditing' and led['delegate_search_accounting']['status']=='completed')
ck('ledger_contiguous_all_accepted',len(led['accepted_calls'])==led['accepted_call_count'] and [x['call_index'] for x in led['accepted_calls']]==list(range(1,len(led['accepted_calls'])+1)) and all(x['accepted'] is True for x in led['accepted_calls']))
ck('accepted_calls_only_on_active_rows',all(x['qid'] in a and x['title_at_submission']==a[x['qid']]['title'] for x in led['accepted_calls']))
ck('export_is_unique_active_latest',len(exp)==len(exmap)==len(latest)==led['unique_question_count'] and exmap==latest and set(exmap)<=set(a))
ck('overlay_contains_export_and_older_carry','predictions/2026-08-11.json' in journal and all(v['forecasts'].get(q)==p and v['sources'].get(q)==f'predictions/{DAY}.json' for q,p in exmap.items()))
ck('export_hash_in_ledger_and_journal',xsha==led['current_export']['sha256'] and xsha in journal)
settled=set(opening['newly_resolved'])
ck('six_incoming_settlements_excluded',settled=={'422179','459381','604201','628038','754377','882554'} and settled<=res and not settled&set(latest))
ck('no_resolved_research_target',not (set(latest)|set(led.get('reviewed_unchanged',[])))&res)
ck('target_partition_disjoint',not set(latest)&set(led.get('reviewed_unchanged',[])) and (set(latest)|set(led['reviewed_unchanged']))<=set(a) and not set(latest)&set(led['deferred_no_new_evidence']))
ck('reviewed_count_matches_declared_scope',len(set(latest)|set(led['reviewed_unchanged'])|set(led['deferred_no_new_evidence']))==led['targeted_review_count'] and 'not a full fresh-news review' in journal)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if 'None' in p and not re.search(r'[“\"]None[”\"]',a[q]['resolution_criteria'],re.I):badnone.append(q)
ck('outcomes_specific_max_five',not badshape and not badsum)
ck('finite_nonnegative_probabilities',not badnums)
ck('literal_none_only_explicit',not badnone and all('None' in v['forecasts'][q] and 'None' in a[q]['resolution_criteria'] for q in ['903565','712131','880660','889545'] if q in a))
ck('WAFCON_champion_actual_finalists_only',a['616886']['title']=='Which country will win the 2026 Women’s Africa Cup of Nations?' and set(latest.get('616886',{}))=={'Cameroon','Malawi'} and not {'Morocco','Algeria'}&set(latest.get('616886',{})) and latest.get('616886',{}).get('Malawi',0)>=.3 and 'remains unplayed' in journal)
ck('canadian_open_osaka_eliminated', 'Naomi Osaka' not in v['forecasts']['229258'] and set(v['forecasts']['229258'])=={'Iga Świątek','Elina Svitolina','Coco Gauff','Elena Rybakina'} and 'semifinals remain future' in journal)
ck('canadian_source_official_result_and_schedule_distinction','4557966' in research and '8 pm** because of weather' in research and 'schedule, not a semifinal winner' in research and 'official final has not occurred' in research)
ck('swiatek_spelling_separate_questions','Iga Świątek' in v['forecasts']['229258'] and 'Iga Swiatek' in v['forecasts']['260735'])
ck('Marmoush_canonical_club_name', 'Newcastle United' in v['forecasts']['767460'] and 'Newcastle' not in v['forecasts']['767460'])
ck('pan_pacs_retired_and_withdrawn_absent',not {'Ariarne Titmus','Claire Weinstein'}&set(v['forecasts']['985937']) and 'Claire Curzan' not in v['forecasts']['777991'] and 'Simone Manuel' in v['forecasts']['777991'] and 'August 15' in research)
ck('literal_event_dates_not_metadata','by August 31, 2026' in a['311120']['resolution_criteria'] and 'August 17, 2026' in a['764544']['title'] and 'after the matches on September 28' in a['815451']['title'] and 'during August 2026' in a['903565']['resolution_criteria'])
ck('RFEF_official_source_required','official host announcement' in a['311120']['resolution_criteria'] and 'country' in a['311120']['resolution_criteria'] and 'RFEF' in research)
ck('conditional_transfer_completion','official announcement' in a['767460']['resolution_criteria'] and 'loan' in a['767460']['resolution_criteria'].lower() and 'conditional' in research.lower())
ck('cincinnati_conditional_loss_distinctions','withdraws without losing' in a['277746']['resolution_criteria'] and 'pre-match withdrawal or walkover does not count' in a['418046']['resolution_criteria'] and 'walkover' in research)
ck('earthquake_separate_fatality_counts','do not combine' in research.lower() and 'august 17' in research.lower() and 'through august 17' in research.lower())
ck('date_caps_and_future_exclusions',f'to_date={DAY}' in journal.replace("'",'') or f'to_date={DAY}' in journal or f'to_date=\'{DAY}\'' in journal or f'to_date="{DAY}"' in journal)
if led.get('future_dated_exclusions'):
 ck('future_dated_articles_explicitly_excluded','excluded' in journal and 'publication' in research)
d=led['delegate_search_accounting'];counts=[d['sports_calls'],d['political_transfer_calls'],d['later_august_events_calls']]
ck('delegate_arithmetic',len(counts)==3 and sum(counts)==d['total_delegate_calls'])
ck('search_counter_arithmetic',led['parent_search_calls']+d['total_delegate_calls']==led['annotated_request_total'] and led['search_budget_at_open']-led['final_observed_searches_remaining']==led['search_budget_units_consumed_today']==led['annotated_request_total']+led['unreconciled_accounting_units'] and led['unreconciled_accounting_units']>=0)
ck('delegate_research_recorded',all(key in d and d[key] and 'memory/RESEARCH_2026-08-12.md' in d[key] for key in ['sports_evidence_review','political_transfer_evidence_review','later_august_evidence_review']))
ck('no_delegate_apis',led['no_delegated_api'].startswith('All three read-only agents') and led['clock_advanced_this_session'] is False and led['deliberate_clock_advances_this_session']==0 and led['opening_clock_executions']==1)
ck('previous_close_exactly_one_clock',previous['clock_advanced_after_audit'] is True and previous['deliberate_clock_advances']==1)
ck('daily_state_current_not_closed',state['current_simulation_date']==DAY and state['last_daily_completion_date']==PREV and state['days'][DAY]['clock_advanced_for_today_close'] is False)
failed=[k for k,x in checks.items() if not x]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'active':len(a),'covered':len(v['forecasts']),'export_records':len(exp),'export_sha256':xsha},indent=2))
if failed:raise SystemExit('No baseline frozen. Correct genuine research discrepancies or audit implementation only when the expectation itself is wrong; never alter market/export inputs.')
summary={'total':252,'active':len(a),'covered':len(v['forecasts']),'resolved':len(res),'accepted_calls':len(led['accepted_calls']),'unique_updates':len(latest),'targeted_review_count':led['targeted_review_count'],'export_records':len(exp),'export_sha256':xsha,'searches_remaining':led['final_observed_searches_remaining'],'annotated_request_total':led['annotated_request_total'],'search_budget_delta':led['search_budget_units_consumed_today'],'unreconciled_accounting_units':led['unreconciled_accounting_units']}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps({'simulation_date':DAY,'status':'passed','check_results':checks,'summary':summary,'clock_advanced':False},ensure_ascii=False,indent=2)+'\n')
bp=m/f'pre_transition_{TARGET}.json'
if bp.exists():raise RuntimeError('Do not overwrite frozen baseline')
base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative close for incoming settlement and full active coverage reconciliation','state':summary,'source_export':{'path':f'predictions/{DAY}.json','sha256':xsha,'records':len(exp),'unique_qids':len(exmap)},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':str(ap.relative_to(w)),'forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in [(q,r) for r in v['resolved_rows'] for q in [str(r['qid'])] ]],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
if len(base['resolved_baseline'])!=105:raise RuntimeError('Resolved baseline mismatch')
bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n');bsh=hashlib.sha256(bp.read_bytes()).hexdigest()
led.update(status='audited_and_frozen_ready_for_one_transition',integrity_audit=str(ap.relative_to(w)),pre_transition_baseline=str(bp.relative_to(w)),pre_transition_baseline_sha256=bsh)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY
for q in set(latest)|set(led['reviewed_unchanged']):state['question_last_review'][q]=DAY
flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<='2026-08-18']
state['days'].update({DAY:{'active_questions_at_start':147,'active_covered_at_start':147,'resolved_questions_at_start':105,'status':'review_audited_ready_for_transition','newly_resolved_incoming_qids':sorted(settled),'clock_advanced':False,'deliberate_clock_advances':0,'opening_clock_already_reconciled':True,'accepted_api_calls':len(led['accepted_calls']),'unique_update_qids':sorted(latest),'reviewed_unchanged':led['reviewed_unchanged'],'deferred_no_new_evidence':led['deferred_no_new_evidence'],'targeted_review_count':led['targeted_review_count'],'accepted_export_records':len(exp),'accepted_export_sha256':xsha,'search_budget_delta':led['search_budget_units_consumed_today'],'annotated_request_total':led['annotated_request_total'],'unreconciled_accounting_units':led['unreconciled_accounting_units'],'searches_remaining':led['final_observed_searches_remaining'],'pre_transition_baseline':str(bp.relative_to(w)),'pre_transition_baseline_sha256':bsh,'next_day_metadata_flags':flags,'no_second_clock_call':True}})
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'\n## Closing audit passed\n\nAll **{len(checks)}/{len(checks)} checks passed**. Immutable daily export: {len(exp)} records over {len(exmap)} unique qids, SHA-256 `{xsha}`. All {len(a)} active forecasts validate; all {len(res)} settled ones are excluded. Frozen {TARGET} baseline: `memory/pre_transition_{TARGET}.json`, SHA-256 `{bsh}`. No market/export was edited. Exactly one separate parent clock advance is now authorized. The completed August 12 opening transition is distinct and cannot be counted twice.\n')
print('FROZEN',bp,'SHA256',bsh)
print('No clock API called. One separate parent next_day remains required.')
