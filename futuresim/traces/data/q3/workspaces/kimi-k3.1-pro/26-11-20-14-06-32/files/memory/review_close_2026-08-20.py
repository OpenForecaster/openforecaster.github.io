"""August20 pre-close substantive audit; no forecast/search/clock API calls.
The next-day baseline is written only after every substantive check succeeds.
"""
from pathlib import Path
from decimal import Decimal
import json,math,sys,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-20';TARGET='2026-08-21'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());opening=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
bp0=m/f'pre_transition_{DAY}.json';b0=bp0.read_bytes();base=json.loads(b0);research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
order=['260735','372528','248237','608158','891014','408930','874244']
expected={
 '260735':{'Iga Swiatek':.25,'Elena Rybakina':.2,'Coco Gauff':.2,'Amanda Anisimova':.16,'Marta Kostyuk':.1},
 '372528':{'Taylor Fritz':.23,'Tommy Paul':.18,'Brandon Nakashima':.16,'Frances Tiafoe':.13,'Flavio Cobolli':.105},
 '248237':{'Manchester United':.56,'Tottenham Hotspur':.055,'Liverpool':.025},
 '608158':{'Aryna Sabalenka':.29,'Elena Rybakina':.2,'Iga Swiatek':.17,'Coco Gauff':.14,'Mirra Andreeva':.08},
 '891014':{'Jannik Sinner':.37,'Carlos Alcaraz':.18,'Alexander Zverev':.1,'Ben Shelton':.075,'Taylor Fritz':.075},
 '408930':{'Ben Shelton':.3,'Taylor Fritz':.29,'Brandon Nakashima':.15,'Frances Tiafoe':.105,'Tommy Paul':.095},
 '874244':{'Steve Witkoff':.52,'Marco Rubio':.055,'Jared Kushner':.04,'JD Vance':.02,'Scott Bessent':.02}}
retained_list='120116 127253 187330 22056 222955 277370 354508 388162 450664 461239 48050 53266 588637 623398 669987 720892 72132 767460 772246 834692 876325 903529 964047 97251 974146'.split()
retained=set(retained_list);scope=set(expected)|retained;old_in={str(x['qid']):x['forecast'] for x in base['opening_records']}
new=set(opening['forecast_exclusions']);expected_new={'225772','764491','846721','855662','916964'};xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(name,value):checks[name]=bool(value)
def decsum(p):return sum((Decimal(str(x)) for x in p.values()),Decimal('0'))
ck('market_116_active_116_covered_136_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==116 and len(resolved)==136 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_and_resolved_mappings_literal',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in resolved.values()))
ck('exactly_five_new_settlements_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(exmap) and {q:resolved[q]['ground_truth'] for q in new}=={'225772':'Tottenham Hotspur','764491':'Aisha Wahab','846721':'Ruben Rocha Moya','855662':'US Open','916964':'Hezbollah'})
ck('one_prior_transition_and_immutable_frozen_incoming',opening['closing_audit_timing']=='BEFORE the Aug19 closing clock call' and opening['premature_clock_event'] is False and hashlib.sha256(b0).hexdigest()=='0887b9e3c8774fb1f0b25965209cb6dc711ee45fae1637a62280a53a950ad057' and state['days']['2026-08-19']['deliberate_clock_advances_today']==1)
ck('settlement_forecasts_taken_from_frozen_close',len(settle['newly_resolved'])==5 and settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and all(x['closing_forecast']==old_in[x['qid']] for x in settle['newly_resolved']))
score_expect={'225772':(.9803,.98,96.48),'764491':(.875,.88,96.78),'846721':(-.8861,-.79,-78.61),'855662':(.942825,.94,17.71),'916964':(-.0366,-.04,-3.66)}
ck('five_literal_and_displayed_scores_preserved',all(any(x['qid']==q and math.isclose(x['literal_closing_brier'],e[0]) and math.isclose(x['server_displayed_closing_brier'],e[1]) and math.isclose(x['server_tw_contribution'],e[2]) for x in settle['newly_resolved']) for q,e in score_expect.items()))
ck('tw_reconciles',opening['performance_after_transition']['tw_score']==1491.16 and math.isclose(1362.46+96.48+96.78-78.61+17.71-3.66,1491.16))
ck('seven_accepted_calls_in_actual_export_order',len(exports)==len(exmap)==7 and [str(x['question_id']) for x in exports]==order and exmap==expected)
ck('accepted_updates_remain_active_same_day_sourced',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('exact_32_scope_and_25_retentions',len(scope)==32 and len(retained)==len(retained_list)==25 and not (set(expected)&retained) and all(q in a and v['forecasts'][q]==old_in[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**32 targeted active qids**' in research and '25 reviewed retentions' in research and 'not a fresh comprehensive review of all 116' in research)
replay=dict(old_in);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('all_116_replayed_and_all_five_newly_settled_removed',len(old_in)==121 and len(base['resolved_baseline'])==131 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay'};bad=[];bad_none=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or decsum(p)<=0 or decsum(p)>1:bad.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:bad_none.append(q)
ck('all_outcomes_real_finite_bounded_max_five',not bad)
ck('literal_none_only_explicitly_permitted_by_active_criterion',not bad_none)
ck('women_cincy_completed_upsets_and_eliminations',all(x in research for x in ['Sara Bejlek beat Sabalenka **7–6(7), 6–4**','Kostyuk beat Andreeva','Sabalenka and Andreeva are therefore eliminated **from Cincinnati**']) and 'Aryna Sabalenka' not in expected['260735'] and 'Mirra Andreeva' not in expected['260735'] and decsum(expected['260735'])==Decimal('.910'))
ck('men_cincy_eliminations_and_unfinished_nakashima_round',all(x in research for x in ['Paul over Zverev','Cobolli over Jodar','Zverev, Jodar, Auger-Aliassime and de Minaur are out','Nakashima is **not asserted to have advanced**']) and all(q not in expected['372528'] for q in ['Alexander Zverev','Rafael Jodar','Felix Auger-Aliassime','Alex de Minaur']) and decsum(expected['372528'])==Decimal('.805'))
ck('field_mass_not_mistaken_for_eliminations',all(decsum(expected[q])<1 for q in ['260735','372528','608158','891014','408930']) and 'other US players remain possible' in research and 'not declared eliminated or withdrawn' in research)
ck('baleba_bid_material_but_not_completed_signing',expected['248237']['Manchester United']==.56 and '£60m initial offer plus £5m add-ons' in research and '**not a completed official signing**' in research and decsum(expected['248237'])==Decimal('.640'))
ck('women_us_open_uses_form_not_cincy_elimination',expected['608158']['Aryna Sabalenka']==.29 and expected['608158']['Mirra Andreeva']==.08 and 'form evidence, not elimination rules for New York' in research and decsum(expected['608158'])==Decimal('.880'))
ck('men_us_open_fitness_and_uncertain_return',expected['891014']['Jannik Sinner']==.37 and expected['891014']['Carlos Alcaraz']==.18 and 'right knee injury and was "not ready to compete yet"' in research and 'long wrist layoff still matters' in research and decsum(expected['891014'])==Decimal('.800'))
ck('furthest_us_keeps_shelton_champion_form',expected['408930']['Ben Shelton']==.30 and 'second successive Canadian title over Nakashima **6–3, 7–6(4)**' in research and decsum(expected['408930'])==Decimal('.940'))
ck('cbs_plans_and_stalled_itinerary_not_actual_visit',expected['874244']['Steve Witkoff']==.52 and 'last in Moscow in January' in research and 'Planning is not actual presence' in research and decsum(expected['874244'])==Decimal('.655'))
ck('all_25_reviewed_retentions_have_specific_evidence_notes',all(f'q{q}' in research for q in retained))
ck('lincoln_no_qualifying_arrival','461239' in retained and 'do not confirm a Lincoln port arrival' in research and 'over 200 days without a port call' in research)
ck('measles_no_first_2026_state_death_established','903529' in retained and 'three deaths **since the beginning of last year**' in research and 'not proof of the nonexistence' in research)
ck('eurovision_old_boycott_not_new_2027_withdrawal','964047' in retained and '**previous** 2026 boycotts' in research and 'public-broadcaster withdrawal from **2027**' in research)
ck('monarchy_regency_is_not_accession','120116' in retained and 'Regency and hospitalization do not themselves effect accession' in research)
ck('robot_games_not_started_and_demo_not_result','48050' in retained and '**World Humanoid Robot Games on August 22–26**' in research and 'neither an official entry nor a result' in research)
ck('aipac_criticism_not_campaign_request','720892' in retained and 'General AIPAC criticism does not satisfy the request-through-allies criterion' in research)
ck('transfer_city_expectation_not_new_official','222955' in retained and 'not treated as fresh definitive transfer confirmation' in research)
ck('enzo_training_interest_no_permanent_transfer','876325' in retained and 'Maresca wants him' in research and 'No completed permanent transfer' in research)
ck('settlement_calibration_written','**−78.61**' in lessons and 'q916964 returned **Hezbollah**' in lessons and 'distinct organizations and aliases are not interchangeable' in lessons and 'do not infer universal accent normalization' in lessons)
discovery=json.loads((m/f'local_discovery_{DAY}.json').read_text());lookback=json.loads((m/f'local_lookback_{DAY}.json').read_text())
ck('cutoff_looks_and_zero_search_units',discovery['records_seen']==3124 and discovery['future_dated_records_excluded']==94 and discovery['api_search_units']==0 and discovery['evidence_cutoff']==DAY and lookback['evidence_cutoff']==DAY and lookback['search_api_units']==0 and 'Future-dated headlines were not used' in research and 'zero external search calls' in research)
ck('bounded_no_network_no_delegate',discovery['api_search_units']==0 and 'is not proof of the nonexistence of an event elsewhere' in research and 'No agent was launched; no delegate output was used' in research)
ck('closing_scoring_rules_not_bypassed','do not invent natural-language `Other`' in lessons and 'Date metadata is not the literal event cutoff' in lessons and 'fabricated `None` option is used' in research)
ck('no_aug20_clock_yet_and_no_next_export',state['current_simulation_date']==DAY and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and not (w/f'predictions/{TARGET}.json').exists())
ck('no_premature_close_authorization_preserved','No second August 20 transition is authorized at opening' in journal)
pending=set(a)-scope
ck('84_explicitly_unreviewed_inheritances_valid',len(pending)==84 and pending<=set(a) and all(q in v['forecasts'] for q in pending))
failed=[k for k,x in checks.items() if not x]
summary={'total':252,'active':116,'covered':116,'resolved':136,'accepted_calls':7,'unique_updates':7,'reviewed_unchanged':25,'targeted_review_count':32,'deferred_without_fresh_review':84,'export_records':7,'export_sha256':xsha,'successful_search_calls':0,'delegate_final_reports_used':0,'future_publication_records_excluded':94,'newly_resolved_excluded':sorted(new)}
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('Refusing baseline and clock authorization; fix substantive mismatch without editing immutable market/export sources.')
for p in [m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Refusing to overwrite: {p}')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August20 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False};ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Seven updates plus 25 reviewed retentions; not a fresh comprehensive review of all 116. The 84 other valid inherited forecasts remain covered.','accepted_call_count':7,'unique_question_count':7,'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'source':'parent_date_capped_local_evidence_review'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'deferred_no_fresh_review':sorted(pending),'current_export':{'path':f'predictions/{DAY}.json','records':7,'unique_qids':7,'sha256':xsha},'incoming_settlements_excluded':sorted(new),'search_success_count':0,'delegate_final_reports_used':0,'partial_agent_outputs_used':False,'research_notebook':f'memory/RESEARCH_{DAY}.md','closing_journal':f'memory/DAILY_{DAY}.md','integrity_audit':f'memory/{ap.name}','clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0}
nb={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August20 close for August21 opening reconciliation','state':summary,'source_export':ledger['current_export']|{'accepted_api_calls':7,'same_day_refined_qids':[]},'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(nb['opening_records'])==116 and len(nb['resolved_baseline'])==136
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(nb,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in scope})
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=7,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=32,accepted_export_records=7,accepted_export_sha256=xsha,search_budget_delta=0,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'''
## Targeted review complete, audit passed — one isolated transition authorized

Seven accepted updates were exported in call order: `260735, 372528, 248237, 608158, 891014, 408930, 874244`. The 25 reviewed retentions and seven updates constitute **32 targeted active qids**, not a comprehensive fresh review of all 116. The remaining 84 inherited forecasts remain valid and covered.

Cincinnati title forecasts now remove completed-tournament eliminations; US Open forecasts separately account for current form, Sinner's knee injury and Alcaraz's layoff without treating warm-up losses as New York eliminations. Manchester United materially strengthens on the Baleba bid, which is still not a completed signing. Moscow planning is not actual presence. No qualifying Lincoln arrival, first-2026 measles death, new Eurovision 2027 withdrawal, accession or opening-day robot-race result was established within cutoff.

All **{len(checks)}/{len(checks)} substantive checks passed before any August20 closing clock call**. The exact seven-record export SHA-256 is `{xsha}`. All 116 active forecasts are valid; all 136 resolved qids, including today's five incoming settlements, are excluded. Frozen `memory/pre_transition_{TARGET}.json`, SHA-256 `{bsha}`. The review used zero external searches and zero delegates; 94 future-publication records were excluded before discovery. **Exactly one isolated next_day call is now authorized; no second August20 transition and no cleanup transition after arrival is permitted.**
''')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is authorized after the passing pre-close audit.')
