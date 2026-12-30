"""August21 substantive pre-close audit. Zero search/forecast/clock API calls.
The next-day baseline exists only if every substantive check succeeds.
"""
from pathlib import Path
from decimal import Decimal
import json,math,sys,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-21';TARGET='2026-08-22'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());opening=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
bp0=m/f'pre_transition_{DAY}.json';b0=bp0.read_bytes();base=json.loads(b0);research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
order=['891014','372528','260735','608158','669987','461239','450664','79046']
expected={
 '891014':{'Carlos Alcaraz':.32,'Alexander Zverev':.155,'Novak Djokovic':.1,'Ben Shelton':.08,'Taylor Fritz':.075},
 '372528':{'Taylor Fritz':.24,'Frances Tiafoe':.18,'Flavio Cobolli':.17,'Arthur Fils':.17,'Brandon Nakashima':.12},
 '260735':{'Iga Swiatek':.33,'Coco Gauff':.21,'Jessica Pegula':.19,'Marta Kostyuk':.105,'Sara Bejlek':.065},
 '608158':{'Aryna Sabalenka':.3,'Iga Swiatek':.205,'Coco Gauff':.145,'Elena Rybakina':.135,'Mirra Andreeva':.08},
 '669987':{'George Russell':.28,'Kimi Antonelli':.27,'Lando Norris':.18,'Oscar Piastri':.065,'Charles Leclerc':.06},
 '461239':{'Japan':.025,'Malaysia':.085,'Oman':.015,'Singapore':.065,'United States':.62},
 '450664':{'Galatasaray':.115,'Inter Milan':.035,'Juventus':.29,'Manchester United':.185,'Al-Hilal':.015},
 '79046':{'Arsenal':.555,'Aston Villa':.215,'Draw':.23}}
retained_list='120116 127253 162316 187330 22056 222955 277370 354508 388162 48050 53266 588637 623398 720892 72132 772246 834692 875467 876325 903529 964047 97251 974146'.split()
retained=set(retained_list);scope=set(expected)|retained;old_in={str(x['qid']):x['forecast'] for x in base['opening_records']};new=set(opening['forecast_exclusions']);expected_new={'248237','767460'};xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(name,value):checks[name]=bool(value)
def decsum(p):return sum((Decimal(str(x)) for x in p.values()),Decimal('0'))
ck('market_114_active_114_covered_138_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==114 and len(resolved)==138 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_and_resolved_mappings_literal',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in resolved.values()))
ck('two_prior_settlements_permanently_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(exmap) and {q:resolved[q]['ground_truth'] for q in new}=={'248237':'Manchester United','767460':'Tottenham Hotspur'})
ck('previous_close_frozen_hash_and_one_transition',hashlib.sha256(b0).hexdigest()=='155d72aaa1f8b5f3da3de466fe35ad52e82261e3e56ef7ce338e5ba9c4dc0bb1' and opening['closing_audit_timing']=='BEFORE the Aug20 closing clock call' and opening['premature_clock_event'] is False and state['days']['2026-08-20']['deliberate_clock_advances_today']==1)
ck('settlement_forecasts_from_frozen_close_not_active_overlay',len(settle['newly_resolved'])==2 and settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and all(x['closing_forecast']==old_in[x['qid']] for x in settle['newly_resolved']))
score_expect={'248237':(.80275,.8,50.38),'767460':(-.01945,-.02,-1.45)}
ck('exact_literal_and_displayed_settlement_scores_preserved',all(any(x['qid']==q and math.isclose(x['literal_closing_brier'],e[0]) and math.isclose(x['server_displayed_brier'],e[1]) and math.isclose(x['server_tw_contribution'],e[2]) for x in settle['newly_resolved']) for q,e in score_expect.items()))
ck('official_tw_reconciles',opening['performance_after_transition']['tw_score']==1540.09 and math.isclose(1491.16+50.38-1.45,1540.09))
ck('exact_eight_latest_per_qid_export_payloads_and_order',len(exports)==len(exmap)==8 and [str(x['question_id']) for x in exports]==order and exmap==expected)
ck('accepted_updates_active_and_overlay_reconciled',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('exact_31_scope_and_23_retentions',len(scope)==31 and len(retained)==len(retained_list)==23 and not set(expected)&retained and all(q in a and v['forecasts'][q]==old_in[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**31 targeted active qids**' in research and '23 reviewed retentions' in research and 'not a fresh comprehensive review of all 114' in research)
replay=dict(old_in);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('all_114_replayed_and_two_new_settlements_removed',len(old_in)==116 and len(base['resolved_baseline'])==136 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled'};bad=[];bad_none=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or decsum(p)<=0 or decsum(p)>1:bad.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:bad_none.append(q)
ck('all_outcomes_real_finite_bounded_maximum_five',not bad)
ck('literal_none_only_when_explicit_criterion_allows',not bad_none)
ck('sinner_us_open_definitively_removed',expected['891014']['Carlos Alcaraz']==.32 and 'Jannik Sinner' not in expected['891014'] and 'explicit withdrawal from the **US Open**' in research and 'four-month wrist layoff' in research and decsum(expected['891014'])==Decimal('.730'))
ck('women_cincy_two_confirmed_semifinalists_and_eliminations',expected['260735']['Iga Swiatek']==.33 and expected['260735']['Jessica Pegula']==.19 and all(x not in expected['260735'] for x in ['Elena Rybakina','Amanda Anisimova']) and 'retired with a heel injury trailing 4-1' in research and '6-2, 4-6, 7-6(4)' in research and decsum(expected['260735'])==Decimal('.900'))
ck('men_cincy_paul_tirante_eliminated_only_from_cincy',all(x not in expected['372528'] for x in ['Tommy Paul','Thiago Tirante']) and all(x in expected['372528'] for x in ['Flavio Cobolli','Arthur Fils']) and 'Nakashima remains live rather than being declared either advanced or eliminated' in research and decsum(expected['372528'])==Decimal('.880'))
ck('cincy_loss_not_us_open_elimination',expected['608158']['Elena Rybakina']==.135 and 'injury/form evidence for New York, not a US Open elimination rule' in research and 'not a zero' in research and decsum(expected['608158'])==Decimal('.865'))
ck('main_gp_not_conflated_with_sprint_pole',expected['669987']['George Russell']==.28 and expected['669987']['Kimi Antonelli']==.27 and '**not the main-race pole or winner**' in research and 'separate Sunday Grand Prix qualifying' in research and decsum(expected['669987'])==Decimal('.855'))
ck('lincoln_country_and_arrival_control',expected['461239']['United States']==.62 and 'Guam' not in expected['461239'] and all(x in expected['461239'] for x in ['Japan','Malaysia','Oman','Singapore','United States']) and 'Departure and an intended destination are not confirmed arrival' in research and decsum(expected['461239'])==Decimal('.810'))
ck('martinez_intent_does_not_name_an_official_destination',expected['450664']['Juventus']==.29 and 'do **not** confirm a buying club or completed transfer' in research and 'bids concerned Watkins, not Martinez' in research and decsum(expected['450664'])==Decimal('.640'))
ck('villa_arsenal_exhaustive_match_distribution',expected['79046']=={'Arsenal':.555,'Aston Villa':.215,'Draw':.23} and decsum(expected['79046'])==1 and 'No August31 match result is inferred' in research)
ck('all_23_reviewed_retentions_have_specific_evidence_notes',all(f'q{q}' in research for q in retained))
ck('imminent_improbable_event_flags_not_mistaken_for_results',all(f'q{q}' in research for q in ['187330','48050','72132','97251','974146']) and 'there is no official pole yet' in research and 'not this year\'s opening-day 100m winner' in research)
ck('aipac_exact_request_and_candidate_role_control','General criticism and a request by or for a Democratic candidate do not satisfy the exact criterion' in research and 'bounded absence check does not prove future nonexistence' in research)
ck('measles_case_not_first_2026_fatality','first Allegheny County case since 2019 and no fatality' in research and 'It does not establish the first reported US measles death' in research)
ck('monarchy_continued_hospital_not_accession','Harald has repeatedly ruled out abdication' in research and 'Hospitalization is not itself a crown transition' in research and expected_new.isdisjoint({'120116'}))
ck('transfer_links_not_official_destinations','interest, not a completed signing' in research and 'asking-price report of about **€150m** is an obstacle, not a settled fee' in research and 'rather than inventing a `Stay` outcome' in research)
ck('anderson_highest_fee_evidence_116m_and_savinho_lower','Elliot Anderson\'s completed **£116m**' in research and '£75m plus £10m add-ons, still below Anderson' in research and 'Diomande moved to Real Madrid' in research)
ck('mixed_pair_no_loss_or_invalid_none','nonparticipation, withdrawal and title success remain possible' in research and 'No fabricated `None` option is used' in research and 'None' not in v['forecasts']['772246'])
ck('calibration_lessons_preserved','stale near-unit forecast' in lessons and 'omitted this obvious Lebanese candidate' in lessons and 'do not infer universal accent normalization' in lessons)
disc=json.loads((m/f'local_discovery_{DAY}.json').read_text())
ck('strict_cutoff_and_zero_external_search_units',disc['records_seen']==2803 and disc['future_dated_records_excluded']==105 and disc['api_search_units']==0 and disc['evidence_cutoff']==DAY and '105 later-publication records' in research and 'zero external search calls' in research)
ck('bounded_local_evidence_no_delegate',disc['api_search_units']==0 and 'is not proof of nonexistence of an event elsewhere' in research and 'No agent was launched' in research and '**2,803 records' in research)
ck('no_aug21_clock_yet_or_next_day_export',state['current_simulation_date']==DAY and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and opening['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('journal_opening_boundary_not_yet_closed','No August 21 closing transition has been called' in journal and 'full substantive close audit' in journal)
pending=set(a)-scope
ck('83_other_valid_inheritances_not_falsely_claimed_as_fully_reviewed',len(pending)==83 and pending<=set(a) and all(q in v['forecasts'] for q in pending) and 'remaining 83 valid inherited forecasts' in research)
failed=[k for k,x in checks.items() if not x]
summary={'total':252,'active':114,'covered':114,'resolved':138,'accepted_export_records':8,'unique_updates':8,'same_day_refined_qids':['461239'],'reviewed_unchanged':23,'targeted_review_count':31,'deferred_without_fresh_review':83,'export_sha256':xsha,'successful_search_calls':0,'delegate_final_reports_used':0,'future_publication_records_excluded':105,'newly_resolved_excluded':sorted(new)}
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('Refusing baseline/clock authorization. Fix evidence or disposition without editing immutable sources.')
for p in [m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Refusing to overwrite: {p}')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August21 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False};ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Eight unique updates and 23 reviewed retentions; 83 other valid inherited forecasts preserve coverage and were not freshly comprehensively reviewed.','accepted_export_record_count':8,'unique_question_count':8,'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'source':'parent_date_capped_local_evidence_review'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'deferred_no_fresh_review':sorted(pending),'current_export':{'path':f'predictions/{DAY}.json','records':8,'unique_qids':8,'sha256':xsha},'same_day_refinement':{'461239':'Final per-qid payload replaces a proposed US-territory branch with country-only named candidates and preserves residual arrival uncertainty.'},'incoming_settlements_excluded':sorted(new),'search_success_count':0,'delegate_final_reports_used':0,'partial_agent_outputs_used':False,'research_notebook':f'memory/RESEARCH_{DAY}.md','closing_journal':f'memory/DAILY_{DAY}.md','integrity_audit':f'memory/{ap.name}','clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0}
nb={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August21 close for August22 opening reconciliation','state':summary,'source_export':ledger['current_export']|{'accepted_api_calls':8,'same_day_refined_qids':['461239']},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(nb['opening_records'])==114 and len(nb['resolved_baseline'])==138
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(nb,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in scope})
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=8,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=31,accepted_export_records=8,accepted_export_sha256=xsha,search_budget_delta=0,same_day_refined_qids=['461239'],pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'''
## Targeted review complete — one isolated transition authorized

The actual daily export contains eight unique latest per-qid records in call order: `891014, 372528, 260735, 608158, 669987, 461239, 450664, 79046`. Together with 23 reviewed retentions, the targeted scope is **31 active qids**; the other 83 valid inherited forecasts remain covered without being claimed as a fresh complete review.

Sinner's explicit US Open withdrawal transfers leading probability to Alcaraz while retaining layoff uncertainty. Cincinnati updates reflect only completed quarterfinal eliminations and confirmed semifinalists. The Dutch sprint pole remains distinct from the main Grand Prix. Lincoln's departure supports a direct-US probability without asserting that an arrival has occurred. Martinez interest, future fixtures, asking prices and plans remain non-outcomes.

All **{len(checks)}/{len(checks)} substantive checks passed before the August21 close**. Exact eight-record latest-payload export SHA-256 `{xsha}`. All 114 active forecasts are valid; all 138 resolved qids remain excluded. Frozen `memory/pre_transition_{TARGET}.json`, SHA-256 `{bsha}`. No external search or delegate was used; 105 later-publication records were excluded. **Exactly one isolated next_day call is now authorized; no second August21 transition and no cleanup transition after arrival is permitted.**
''')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is authorized after the passing pre-close audit.')
