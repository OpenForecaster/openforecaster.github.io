"""Strict August 14 close audit. No forecast or clock API. Freeze only if every check passes."""
from pathlib import Path
import json,hashlib,math,re,sys
from decimal import Decimal
m=Path(__file__).resolve().parent;w=m.parent;sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-14';TARGET='2026-08-15';PREV='2026-08-13'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']) for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text());opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text());state=json.loads((m/'daily_review_state.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
expath=w/'predictions'/f'{DAY}.json';xb=expath.read_bytes();exp=json.loads(xb)
xsha=hashlib.sha256(xb).hexdigest();calls=led['accepted_calls'];latest={str(x['qid']):x['outcomes'] for x in calls}
exmap={str(x['question_id']):x['outcomes'] for x in exp}
checks={}
def ck(k,value):checks[k]=bool(value)
ck('market_dimensions_and_full_coverage',len(v['rows'])==252 and len(a)==144 and len(res)==108 and len(v['forecasts'])==144 and set(a)==set(v['forecasts']) and not v['errors'])
ck('ledger_research_finished_before_audit',led['status']=='research_completed_pending_closing_audit' and led['parent_only_review'] is True)
ck('all_twelve_accepted_calls',len(calls)==led['accepted_call_count']==12 and [x['call_index'] for x in calls]==list(range(1,13)) and all(x['accepted'] is True for x in calls))
ck('accepted_calls_match_current_exact_titles',all(x['qid'] in a and x['title_at_submission']==a[x['qid']]['title'] for x in calls))
ck('export_exact_latest_per_qid',len(exp)==len(exmap)==len(latest)==led['unique_question_count']==11 and exmap==latest and set(exmap)<=set(a))
ck('all_current_updates_from_correct_date_export',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in exmap.items()))
ck(' Twelve_calls_with_one_same_day_women_refinement'.strip(),led['same_day_refinement']['qid']=='260735' and led['same_day_refinement']['accepted_calls']==[10,12] and calls[9]['qid']==calls[11]['qid']=='260735' and calls[9]['outcomes']!=calls[11]['outcomes'] and not calls[9]['current_export_version'] and calls[11]['current_export_version'] and exmap['260735']==calls[11]['outcomes'])
ck('export_hash_and_no_edit_to_immutable_files',xsha=='0a2767d7112b8eba4597a5d37825d81ca5c62fcb433736f1cbbce116f4ac16cb'==led['current_export']['sha256'] and xsha in journal)
settled=set(opening['newly_resolved'])
ck('incoming_settlement_excluded',settled=={'356699'} and settled<=res and not settled&set(a) and not settled&set(exmap))
retained=set(led['reviewed_unchanged'])
ck('nineteen_targets_disjoint',len(retained)==8 and not set(latest)&retained and len(set(latest)|retained)==led['targeted_review_count']==19 and (set(latest)|retained)<=set(a) and not (set(latest)|retained)&res)
expected_titles={
'969395':"Who will win the 2026 St Jude Championship on the PGA Tour?",
'777991':"Who will win the women's 50m freestyle at the 2026 Pan Pacific Swimming Championships?",
'985937':"Who will win the women's 800m freestyle at the 2026 Pan Pacific Swimming Championships?",
'279786':"Which club will win the 2026 FA Community Shield?",
'764544':"Which Indonesian province will be struck by the country's deadliest earthquake between January 1 and August 17, 2026?",
'113668':"Who will leave UFC 330 as the UFC women's strawweight champion?",
'40115':"Who will win the welterweight championship main event at UFC 330?",
'616886':"Which country will win the 2026 Women’s Africa Cup of Nations?",
'225772':"Which club will sign Savinho from Manchester City during the summer 2026 transfer window?",
'770763':"Which club will sign Ezri Konsa from Aston Villa during the 2026 summer transfer window?",
'260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
'372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
'277746':"If Novak Djokovic loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'720221':"Who will win the 2026 Republican U.S. House primary featuring Florida incumbent Cory Mills?",
'541001':"Which club will lead Major League Soccer's Eastern Conference at the end of play on August 19, 2026?",
'292136':"Which country will finish top of Pool D at the 2026 men's Hockey World Cup?",
'876325':"If Enzo Fernandez leaves Chelsea permanently during the 2026 summer transfer window, which club will sign him?",
'163032':"Who will be appointed to succeed Pape Thiaw as head coach of Senegal's men's national football team by August 31, 2026?",
'970733':"Who will President Donald Trump nominate in 2026 to succeed Marty Makary as FDA commissioner?"}
ck('every_target_exact_title',set(expected_titles)==set(latest)|retained and all(a[q]['title']==t for q,t in expected_titles.items()))
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if not p or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if 'None' in p and not re.search(r'[“\"]None[”\"]',a[q]['resolution_criteria'],re.I):badnone.append(q)
ck('outcome_names_probability_validity',not badshape and not badnums and not badsum)
ck('literal_none_only_explicit',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'])
ck('frozen_opening_replay_except_authorized_updates',all(x['qid'] in res or x['qid'] in set(latest) or v['forecasts'][x['qid']]==x['forecast'] for x in json.loads((m/'pre_transition_2026-08-14.json').read_text())['opening_records']))
ck('golf_halfway_not_final',latest['969395']=={'Scottie Scheffler':.445,'Sungjae Im':.1425,'Viktor Hovland':.135,'Ludvig Aberg':.0775,'Jordan Spieth':.04} and sum(Decimal(str(x)) for x in latest['969395'].values())==Decimal('.84') and 'three-shot lead' in research and 'not the tournament result' in research)
ck('pan_pac_event_differentiation',latest['777991']['Gretchen Walsh']==.475 and latest['777991']['Kate Douglass']==.425 and '23.55 and 23.59' in research and "does not make Harris's 100-free result the target 50-free final" in research and retained>={'985937'} and '2.53 seconds behind' in research and 'not in the target 800' in research)
ck('earthquake_bnpb_vs_magnitude_window',latest['764544']=={'Central Sulawesi':.83,'East Nusa Tenggara':.125,'East Java':.02,'West Java':.015,'West Sumatra':.01} and '21:58 GMT August 14' in research and 'no confirmed BNPB official fatality/damage balance' in research and 'magnitude alone is insufficient' in research and '2026-08-17' in a['764544']['resolution_criteria'])
ck('ufc_fights_future_and_derived_odds',latest['113668']=={'Mackenzie Dern':.657,'Gillian Robertson':.343} and latest['40115']=={'Islam Makhachev':.755,'Ian Machado Garry':.245} and '.6575/.3425' in research and '.7509/.2491' in research and 'weigh-ins are not results' in research and a['113668']['resolution_date']=='2026-08-15' and a['40115']['resolution_date']=='2026-08-15')
ck('wafcon_future_final_and_suspension',latest['616886']=={'Malawi':.52,'Cameroon':.48} and all(x in research for x in ['Sunday August 16 in Rabat','Rose Kadzere','expressly lacked available odds','No final has been played']))
ck('community_shield_penalties_included_and_prices',latest['279786']=={'Arsenal':.52,'Manchester City':.48} and abs((5/9)/(5/9+20/39)-.52)<.00001 and 'incl' in a['279786']['resolution_criteria'].lower() and 'penalty' in a['279786']['resolution_criteria'].lower())
ck('cincinnati_latest_order_and_partial_price_caution',latest['260735']=={'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08} and latest['260735']['Elena Rybakina']>latest['260735']['Iga Swiatek'] and 'Sabalenka +220, Elena Rybakina +650, Iga Swiatek +800' in research and 'not a complete, vig-free model' in research and retained>={'372528'} and 'Djokovic +600' in research)
ck('conditional_djokovic_actual_loss_only',retained>={'277746'} and 'Thiago Agustin Tirante' in v['forecasts']['277746'] and 'withdraws without losing' in a['277746']['resolution_criteria'] and 'No Djokovic loss or title result had occurred' in research)
ck('mls_literal_full_aug19_table',retained>={'541001'} and 'after all matches dated August 19, 2026' in a['541001']['resolution_criteria'] and 'Nashville 40 points' in research and 'Inter Miami 38' in research and 'meeting remained future' in research and 'not August15 head-to-head or metadata' in journal)
ck('hockey_zero_played_future_fixtures',retained>={'292136'} and v['forecasts']['292136']=={'England':.67,'India':.24,'Pakistan':.055,'Wales':.015} and 'zero played points' in research and 'not results' in research)
ck('transfers_uncompleted_not_stay_placeholders',latest['225772']=={'Tottenham Hotspur':.84,'Arsenal':.015} and latest['770763']=={'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075} and retained>={'876325'} and sum(Decimal(str(x)) for x in latest['225772'].values())==Decimal('.855') and sum(Decimal(str(x)) for x in latest['770763'].values())==Decimal('.4025') and 'bid was rejected' in research and 'No invented' in research and 'Stay' not in v['forecasts']['876325'] and 'Other' not in v['forecasts']['876325'])
ck('florida_update_not_vote_result',latest['720221']=={'Cory Mills':.435,'Ryan Elijah':.51,'Sarah Ulrich':.03,'Michael Johnson':.025} and all(x in research for x in ['Mills 28.3 / Elijah 22.0','Mills 29.5 / Elijah 13.9','I do not support Corey Mills','not a primary result']))
ck('senegal_future_presentation_no_appointment',retained>={'163032'} and 'no official appointment' in research and 'presentation is not necessarily the official appointment date' in research and 'Resolve to the person publicly announced' in a['163032']['resolution_criteria'])
ck('fda_no_nomination_evidence',retained>={'970733'} and 'final exact FDA query returned no new articles' in research and 'nomination announcement is sufficient' in a['970733']['resolution_criteria'] and 'Senate confirmation is not required' in a['970733']['resolution_criteria'])
ck('evidence_cap_and_scoped_honesty','date-capped to **2026-08-14**' in research and 'not fresh research on all 144 active questions' in research and 'All evidence **no later than August 14**' in journal and 'bounded' in led['scope'].lower())
ck('honest_parent_search_accounting',led['parent_search_calls']==17 and led['search_budget_at_open']==104 and led['final_observed_searches_remaining']==87 and led['search_budget_units_consumed_today']==led['unreconciled_accounting_units']+17 and led['unreconciled_accounting_units']==0 and '17' in journal and '87' in journal)
ck('no_delegate_research_or_clock',led['delegate_search_accounting']=={'status':'no_delegate_calls_occurred','delegate_calls':0,'planning_file_only':'memory/aug14_delegates.txt'} and led['no_delegated_api']=='No delegate calls of any kind were made August 14.' and led['clock_advanced_this_session'] is False and led['deliberate_clock_advances_this_session']==0 and led['opening_clock_executions']==1)
ck('prior_day_single_clock_and_current_lock',previous['clock_advanced_after_audit'] is True and previous['deliberate_clock_advances']==1 and state['current_simulation_date']==DAY and state['last_daily_completion_date']==PREV and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and state['opening_transition_is_complete'] is True)
ck('opening_metadata_flags_not_final_outcomes',opening['tomorrow_metadata_flags']==['113668','277746','40115','541001','764544','777991','985937'] and all(q in a for q in opening['tomorrow_metadata_flags']))
failed=[k for k,x in checks.items() if not x]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'active':len(a),'covered':len(v['forecasts']),'export_records':len(exp),'export_sha256':xsha},indent=2))
if failed:raise SystemExit('No baseline frozen. Correct objective mismatch, not evidence or immutable files.')
summary={'total':252,'active':len(a),'covered':len(v['forecasts']),'resolved':len(res),'accepted_calls':12,'unique_updates':len(latest),'targeted_review_count':19,'export_records':len(exp),'export_sha256':xsha,'searches_remaining':87,'annotated_request_total':17,'search_budget_delta':17,'unreconciled_accounting_units':0}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps({'simulation_date':DAY,'status':'passed','check_results':checks,'summary':summary,'clock_advanced':False},ensure_ascii=False,indent=2)+'\n')
bp=m/f'pre_transition_{TARGET}.json'
if bp.exists():raise RuntimeError('Do not overwrite frozen baseline')
base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August 14 close for August 15 settlement and active coverage reconciliation',
'state':summary,'source_export':{'path':f'predictions/{DAY}.json','sha256':xsha,'records':len(exp),'unique_qids':len(exmap),'accepted_api_calls':12,'same_day_refined_qids':['260735']},
'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),
'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
'forecast_overlay_audit':str(ap.relative_to(w)),'forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),
'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],
'resolved_baseline':[{'qid':str(r['qid']),'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for r in v['resolved_rows']],
'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,
'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(base['opening_records'])==144 and len(base['resolved_baseline'])==108
bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n');bsh=hashlib.sha256(bp.read_bytes()).hexdigest()
led.update(status='audited_and_frozen_ready_for_one_transition',integrity_audit=str(ap.relative_to(w)),pre_transition_baseline=str(bp.relative_to(w)),pre_transition_baseline_sha256=bsh)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
reviewed=sorted(set(latest)|retained)
state['last_review_date']=DAY
state['question_last_review'].update({q:DAY for q in reviewed})
state['days'][DAY]={'active_questions_at_start':144,'active_covered_at_start':144,'resolved_questions_at_start':108,'status':'review_audited_ready_for_transition','newly_resolved_incoming_qids':['356699'],'clock_advanced':False,'deliberate_clock_advances':0,'opening_clock_already_reconciled':True,'accepted_api_calls':12,'unique_update_qids':sorted(latest),'reviewed_unchanged':sorted(retained),'targeted_review_count':19,'accepted_export_records':len(exp),'accepted_export_sha256':xsha,'search_budget_delta':17,'searches_remaining':87,'pre_transition_baseline':str(bp.relative_to(w)),'pre_transition_baseline_sha256':bsh,'next_day_metadata_flags':[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],'metadata_flags_are_not_literal_cutoffs':True,'no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'\n## Closing audit passed\n\nAll **{len(checks)}/{len(checks)} checks passed**. Twelve accepted calls produced eleven latest unique updates; eight freshly researched targets were retained, for 19 targets. Export SHA `{xsha}`; frozen baseline `memory/pre_transition_{TARGET}.json` SHA `{bsh}`. No forecast, clock, market, or immutable export was changed by the audit. Exactly one controlled parent close advance is now authorized; no August14 close has yet occurred.\n')
print('FROZEN',bp,'SHA256',bsh)
print('No clock API called; exactly one controlled next_day remains required.')
