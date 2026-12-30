"""August 13 corrected closing audit. No forecast or clock API. Freeze only after every check."""
from pathlib import Path
import json,hashlib,math,re,sys
from decimal import Decimal
m=Path(__file__).resolve().parent;w=m.parent;sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-13';TARGET='2026-08-14';PREV='2026-08-12'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']) for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
state=json.loads((m/'daily_review_state.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
expath=w/'predictions'/f'{DAY}.json';xb=expath.read_bytes();exp=json.loads(xb)
xsha=hashlib.sha256(xb).hexdigest();latest={str(x['qid']):x['outcomes'] for x in led['accepted_calls']};exmap={str(x['question_id']):x['outcomes'] for x in exp}
checks={}
def ck(k,value):checks[k]=bool(value)
ck('market_dimensions_full_coverage',len(v['rows'])==252 and len(a)==145 and len(res)==107 and len(v['forecasts'])==145 and set(a)==set(v['forecasts']) and not v['errors'])
ck('ledger_research_complete',led['status']=='research_completed_auditing' and led['delegate_search_accounting']['status']=='completed')
ck('ledger_all_fifteen_accepted',len(led['accepted_calls'])==led['accepted_call_count']==15 and [x['call_index'] for x in led['accepted_calls']]==list(range(1,16)) and all(x['accepted'] is True for x in led['accepted_calls']))
ck('accepted_calls_match_actual_titles',all(x['qid'] in a and x['title_at_submission']==a[x['qid']]['title'] for x in led['accepted_calls']))
ck('export_is_unique_active_latest',len(exp)==len(exmap)==len(latest)==led['unique_question_count']==15 and exmap==latest and set(exmap)<=set(a))
ck('overlay_current_and_carry_sources',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in exmap.items()) and all(v['forecasts'][q] and v['sources'][q].startswith('predictions/') for q in a) and any(q not in exmap for q in a))
ck('export_hash_in_ledger_and_journal',xsha==led['current_export']['sha256'] and xsha in journal)
settled=set(opening['newly_resolved'])
ck('incoming_settlements_excluded',settled=={'229258','311120'} and settled<=res and not settled&set(latest))
unchanged=set(led['reviewed_unchanged'])
ck('review_targets_disjoint_and_valid',not set(latest)&unchanged and (set(latest)|unchanged)<=set(a) and not (set(latest)|unchanged)&res and not set(latest)&set(led['deferred_no_new_evidence']))
ck('target_count_and_honest_scope',len(set(latest)|unchanged)==led['targeted_review_count']==27 and len(unchanged)==12 and 'not fresh research on all 145 active questions' in journal)
expected_titles={
'356699':"Who will score Bangladesh's first men's Test century on Australian soil?",
'277746':"If Novak Djokovic loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'418046':"If Daniil Medvedev loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
'260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
'985937':"Who will win the women's 800m freestyle at the 2026 Pan Pacific Swimming Championships?",
'777991':"Who will win the women's 50m freestyle at the 2026 Pan Pacific Swimming Championships?",
'616886':"Which country will win the 2026 Women’s Africa Cup of Nations?",
'969395':"Who will win the 2026 St Jude Championship on the PGA Tour?",
'113668':"Who will leave UFC 330 as the UFC women's strawweight champion?",
'40115':"Who will win the welterweight championship main event at UFC 330?",
'541001':"Which club will lead Major League Soccer's Eastern Conference at the end of play on August 19, 2026?",
'279786':"Which club will win the 2026 FA Community Shield?",
'292136':"Which country will finish top of Pool D at the 2026 men's Hockey World Cup?",
'565579':"Which broad demand component will contribute most to Japan's quarter-on-quarter GDP growth in April–June 2026?",
'720221':"Who will win the 2026 Republican U.S. House primary featuring Florida incumbent Cory Mills?",
'845687':"Who will win Florida's 2026 Democratic primary for the U.S. Senate special election?",
'970733':"Who will President Donald Trump nominate in 2026 to succeed Marty Makary as FDA commissioner?",
'984539':"To which hospital will Pakistan’s Supreme Court order Imran Khan transferred for medical care in August 2026?",
'163032':"Who will be appointed to succeed Pape Thiaw as head coach of Senegal's men's national football team by August 31, 2026?",
'246629':"Which Gulf country will announce an indefinite trade embargo against Iran by August 20, 2026?",
'903565':"Which Ukrainian suspect, if any, will be arrested in August 2026 in connection with Germany's investigation into the Nord Stream pipeline bombings?",
'876325':"If Enzo Fernandez leaves Chelsea permanently during the 2026 summer transfer window, which club will sign him?",
'225772':"Which club will sign Savinho from Manchester City during the summer 2026 transfer window?",
'770763':"Which club will sign Ezri Konsa from Aston Villa during the 2026 summer transfer window?",
'222955':"Which club will sign Ayyoub Bouaddi from Lille during the 2026 summer transfer window?",
'160265':"Which club will Ollie Watkins join during the 2026 summer transfer window?"}
ck('every_target_exact_title',set(expected_titles)==set(latest)|unchanged and all(a[q]['title']==t for q,t in expected_titles.items()))
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if 'None' in p and not re.search(r'[“\"]None[”\"]',a[q]['resolution_criteria'],re.I):badnone.append(q)
ck('outcome_shape_probability_validity',not badshape and not badnums and not badsum)
ck('none_only_explicit_qualifying',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'])
ck('test_no_hundred_and_overnight_weighting','96/1 at first-day stumps' in research and 'no bangladesh test century yet' in journal.lower() and latest['356699']=={'Mominul Haque':.34,'Tanzid Hasan':.275,'Najmul Hossain Shanto':.11,'Mushfiqur Rahim':.065,'Litton Das':.05})
ck('djokovic_defeat_path_and_walkover','Jack Draper' not in latest['277746'] and latest['277746']['Martin Landaluce']==.05 and '6–3, 7–5' in research and 'withdraws without losing' in a['277746']['resolution_criteria'])
ck('pan_pacs_result_and_target_distinctions',latest['985937']['Katie Ledecky']==.65 and latest['985937']['Lani Pallister']==.29 and '2.53 seconds' in research and latest['777991']['Gretchen Walsh']==.46 and '**not target 50 free**' in research)
ck('sport_incomplete_results_not_final',latest['969395']['Scottie Scheffler']==.11 and 'five co-leaders' in research and 'not final' in research and latest['616886']=={'Cameroon':.635,'Malawi':.365} and 'no final has been played' in research)
ck('cincinnati_tomorrow_champion_correct_qid','Iga Swiatek' in latest['260735'] and 'Iga Świątek' not in latest['260735'] and 'Cincinnati women' in research)
ck('partial_gdp_ranking_not_official_release',latest['565579']=={'Private demand':.47,'Net exports of goods and services':.37,'Public demand':.16} and 'private demand +0.1pp, public demand −0.2pp, external demand +0.4pp' in research and 'Official Cabinet Office release remains Aug17' in research)
ck('florida_polling_uncertainties',latest['720221']['Cory Mills']==.5 and latest['720221']['Ryan Elijah']==.445 and '41.5' in research and '41.3' in research and latest['845687']=={'Alex Vindman':.77,'Angie Nixon':.23} and 'methodological retraction' in research and 'No vote result has occurred' in research)
ck('fda_three_finalists_not_nomination',latest['970733']=={'Heidi Overton':.365,'Stephen Ferrara':.24,'Jeffrey Vacirca':.2,'Ned Sharpless':.04,'John Crowley':.035} and 'No new August official nomination' in research)
ck('pakistan_petition_not_order',latest['984539']=={'Shifa International Hospital':.625,'Pakistan Institute of Medical Sciences':.165,'Al-Shifa Trust Eye Hospital':.065} and 'Requested petition ≠ court order' in research and 'fixed Aug18' in research)
ck('senegal_negotiation_not_appointment',unchanged>={'163032'} and 'no official appointment' in research and 'retain vieira .56' in research.lower())
ck('gulf_narrow_measures_not_literal_embargo',sum(Decimal(str(x)) for x in v['forecasts']['246629'].values())==Decimal('.525') and 'indefinite all-trades' in research and 'indefinite **US naval blockade**' in research)
ck('all_three_transfer_bids_uncompleted',latest['876325']['Manchester City']==.405 and latest['225772']['Tottenham Hotspur']==.905 and latest['770763']['Arsenal']==.25 and research.count('not yet accepted')>=2 and 'bid ≠ official completed transfer' in research)
ck('evidence_date_caps','all no later than August 13' in journal and 'date-capped to **2026-08-13**' in research and led['date_capability'].startswith('All evidence no later than August 13'))
d=led['delegate_search_accounting'];keys=['sports_calls','political_calls','senegal_gulf_arrest_calls','florida_primary_calls','japan_fda_court_calls']
ck('search_accounting_all_components',sum(d[k] for k in keys)==d['total_delegate_calls']==62 and led['parent_search_calls']+d['total_delegate_calls']==led['annotated_request_total']==64 and led['search_budget_at_open']-led['final_observed_searches_remaining']==led['search_budget_units_consumed_today']==64==led['annotated_request_total']+led['unreconciled_accounting_units'] and led['final_observed_searches_remaining']==104 and led['unreconciled_accounting_units']==0)
ck('bad_mapping_explicitly_rejected','mis-mapped questions' in research and 'Three separate replacement reports' in research and 'rejected after exact qid/title/forecast validation' in research and 'mapping error' in journal)
ck('no_delegate_forecast_or_clock',led['no_delegated_api'].startswith('Original and replacement agents were read-only') and led['clock_advanced_this_session'] is False and led['deliberate_clock_advances_this_session']==0 and led['opening_clock_executions']==1)
ck('prior_day_exactly_one_clock',previous['clock_advanced_after_audit'] is True and previous['deliberate_clock_advances']==1)
ck('current_day_not_closed',state['current_simulation_date']==DAY and state['last_daily_completion_date']==PREV and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['opening_record']=='memory/post_transition_2026-08-13.json')
failed=[k for k,x in checks.items() if not x]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'active':len(a),'covered':len(v['forecasts']),'export_records':len(exp),'export_sha256':xsha},indent=2))
if failed:raise SystemExit('No baseline frozen; fix actual research or only objectively incorrect audit expectations. Never edit exports/market.')
summary={'total':252,'active':len(a),'covered':len(v['forecasts']),'resolved':len(res),'accepted_calls':len(led['accepted_calls']),'unique_updates':len(latest),'targeted_review_count':led['targeted_review_count'],'export_records':len(exp),'export_sha256':xsha,'searches_remaining':led['final_observed_searches_remaining'],'annotated_request_total':led['annotated_request_total'],'search_budget_delta':led['search_budget_units_consumed_today'],'unreconciled_accounting_units':led['unreconciled_accounting_units']}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps({'simulation_date':DAY,'status':'passed','check_results':checks,'summary':summary,'clock_advanced':False},ensure_ascii=False,indent=2)+'\n')
bp=m/f'pre_transition_{TARGET}.json'
if bp.exists():raise RuntimeError('Do not overwrite frozen baseline')
base={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August 13 close for August 14 incoming settlement and active coverage audit','state':summary,'source_export':{'path':f'predictions/{DAY}.json','sha256':xsha,'records':len(exp),'unique_qids':len(exmap)},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':str(ap.relative_to(w)),'forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':str(r['qid']),'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for r in v['resolved_rows']],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
if len(base['resolved_baseline'])!=107 or len(base['opening_records'])!=145:raise RuntimeError('Baseline count mismatch')
bp.write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n');bsh=hashlib.sha256(bp.read_bytes()).hexdigest()
led.update(status='audited_and_frozen_ready_for_one_transition',integrity_audit=str(ap.relative_to(w)),pre_transition_baseline=str(bp.relative_to(w)),pre_transition_baseline_sha256=bsh)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY
flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]
state['days'][DAY]={'active_questions_at_start':145,'active_covered_at_start':145,'resolved_questions_at_start':107,'status':'review_audited_ready_for_transition','newly_resolved_incoming_qids':sorted(settled),'clock_advanced':False,'deliberate_clock_advances':0,'opening_clock_already_reconciled':True,'accepted_api_calls':len(led['accepted_calls']),'unique_update_qids':sorted(latest),'reviewed_unchanged':sorted(unchanged),'deferred_no_new_evidence':led['deferred_no_new_evidence'],'targeted_review_count':led['targeted_review_count'],'accepted_export_records':len(exp),'accepted_export_sha256':xsha,'search_budget_delta':led['search_budget_units_consumed_today'],'annotated_request_total':led['annotated_request_total'],'unreconciled_accounting_units':led['unreconciled_accounting_units'],'searches_remaining':led['final_observed_searches_remaining'],'pre_transition_baseline':str(bp.relative_to(w)),'pre_transition_baseline_sha256':bsh,'next_day_metadata_flags':flags,'no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'\n## Corrected closing audit passed\n\nAll **{len(checks)}/{len(checks)} checks passed**, including every-target title matching and probability/coverage checks. Fifteen updates/12 unchanged =27 targets. Export SHA `{xsha}`; baseline `memory/pre_transition_{TARGET}.json` SHA `{bsh}`. No files edited in market or predictions. Exactly one separate controlled parent close advance is now authorized; August13 opening reconciliation was not a closing advance.\n')
print('FROZEN',bp,'SHA256',bsh)
print('No clock API called; exactly one controlled next_day remains required.')
