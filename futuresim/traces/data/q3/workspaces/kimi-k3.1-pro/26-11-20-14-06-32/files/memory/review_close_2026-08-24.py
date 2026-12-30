"""August24 substantive close audit and August25 baseline; makes no API/clock calls."""
from pathlib import Path
from decimal import Decimal
import json, math, sys, hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-24';PREV='2026-08-23';TARGET='2026-08-25'
H='c280a5f619db33cdded39191a61d25799a1a1504ae907c1117e663ff61b0947b'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0)
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
lessons=(m/'SCORING_LESSONS.md').read_text()
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb)
exmap={str(x['question_id']):x['outcomes'] for x in exports}
old_in={str(x['qid']):x['forecast'] for x in base['opening_records']}
new=set(opening['forecast_exclusions'])
expected_new={'388162','461239','623398','964047'}
order=['277370','5814','409386','772246']
expected={
 '277370':{'UEFA Champions League':0.965,'UEFA Europa League':0.035},
 '5814':{'Aston Villa':0.52,'Nottingham Forest':0.20,'Draw':0.28},
 '409386':{'Sifan Hassan':0.085,'Workenesh Edesa':0.145,'Brigid Kosgei':0.115,'Sichala Kumeshi':0.070,'Tigst Assefa':0.045},
 '772246':{'Errani and Vavassori':0.075,'Swiatek and Ruud':0.065,'Pegula and Fritz':0.060,'Eala and Auger-Aliassime':0.055,'Navarro and Paul':0.045}}
retained_list='120116 20480 2260 315568 450664 53266 588637 591807 874244 903529'.split()
retained=set(retained_list);scope=set(expected)|retained
xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(name,value):checks[name]=bool(value)
def decsum(p):return sum((Decimal(str(x)) for x in p.values()),Decimal('0'))

ck('market_98_active_98_covered_154_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==98 and len(resolved)==154 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_truth_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in resolved.values()))
ck('four_new_settlements_permanently_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:resolved[q]['ground_truth'] for q in new}=={'388162':'Manchester City','461239':'Thailand','623398':'Brighton','964047':'Netherlands'})
ck('source_frozen_baseline_and_one_prior_audited_clock',hashlib.sha256(b0).hexdigest()==H and base['forecast_overlay_audit'].endswith('final_audit_2026-08-23.json') and base['accepted_strict_pre_transition_check_count']==28 and opening['closing_audit_timing']=='BEFORE the Aug23 closing clock call' and opening['premature_clock_event'] is False and state['days'][PREV]['deliberate_clock_advances_today']==1)
ck('four_settlements_derived_from_frozen_close',len(settle['newly_resolved'])==4 and settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and settle['frozen_baseline_sha256']==H and all(x['closing_forecast']==old_in[x['qid']] for x in settle['newly_resolved']))
score_expect={'388162':(-.1181,-.12,-11.81),'461239':(-.3967,-.40,-17.34),'623398':(-.0733,-.07,-7.33),'964047':(.1946,.19,19.46)}
ck('frozen_literal_and_official_four_scores',all(any(x['qid']==q and math.isclose(x['literal_closing_brier'],e[0]) and math.isclose(x['server_displayed_brier'],e[1]) and math.isclose(x['server_tw_contribution'],e[2]) for x in settle['newly_resolved']) for q,e in score_expect.items()))
ck('settlement_display_rounding_reconciled',opening['performance_after_transition']=={'accuracy':.242,'brier_skill_score':.133,'tw_score':1625.21} and math.isclose(sum(x['server_tw_contribution'] for x in settle['newly_resolved']),-17.02) and math.isclose(-17.02+17.01,-.01) and 'official cumulative rounded TW is1625.21' in settle['tw_reconciliation'])
ck('four_export_unique_latest_records',len(exports)==len(exmap)==4 and [str(x['question_id']) for x in exports]==order and exmap==expected and 'Four active-qid forecasts were accepted' in research)
ck('active_export_overlay_reconciled',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('scope_14_four_revisions_ten_retentions',len(scope)==14 and len(retained)==len(retained_list)==10 and not set(expected)&retained and all(q in a and v['forecasts'][q]==old_in[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**14 active qids: four material revisions and ten reviewed retentions**' in research and '**10 unique**' in research and 'other **84 active forecasts remain valid and covered**' in research)
replay=dict(old_in);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('all98_replayed_four_settled_removed',len(old_in)==102 and len(base['resolved_baseline'])==150 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event'};bad=[];bad_none=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or decsum(p)<=0 or decsum(p)>1:bad.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:bad_none.append(q)
ck('all_real_finite_bounded_max5_no_placeholders',not bad and not bad_none)
ck('literal_none_only_permitted_by_explicit_criteria',not bad_none)
ck('celtic_firstleg_evidence_not_completed_tie',decsum(expected['277370'])==Decimal('1') and expected['277370']=={'UEFA Champions League':.965,'UEFA Europa League':.035} and 'Celtic 3, LASK 0' in research and 'Nygren 26' in research and 'not yet completed' in research and 'is not certainty' in research)
ck('villa_future_match_all_three_outcomes',expected['5814']=={'Aston Villa':.52,'Nottingham Forest':.2,'Draw':.28} and decsum(expected['5814'])==Decimal('1') and '4–0 defeat' in research and 'does not assert the Forest match result' in research and 'Watkins' in research)
ck('hassan_nonzero_without_explicit_withdrawal',expected['409386']['Sifan Hassan']==.085 and decsum(expected['409386'])==Decimal('.460') and 'does **not explicitly announce a Sydney withdrawal**' in research and 'not confirmed 2026 starters' in research and 'No Sydney result exists yet' in research)
ck('mixed_actual_entry_pairs_no_completed_elimination',decsum(expected['772246'])==Decimal('.300') and expected['772246']['Eala and Auger-Aliassime']==.055 and 'Williams and Alcaraz' not in expected['772246'] and 'Andreeva and Medvedev' not in expected['772246'] and '13-team main-draw list' in research and 'No completed defeat or draw matchup is asserted' in research and 'None' not in expected['772246'])
ck('all_ten_retentions_specific_evidence',all(f'**q{q}:**' in research for q in retained))
ck('no_unestablished_pfa_measles_moscow_or_accession', 'No official/reliable winner announcement' in research and 'not** CBS reporting of a qualifying senior official actually being in Moscow' in research and 'no state announcement matching the first-resident-2026-fatality criterion' in research and 'not an official death/accession' in research)
ck('transfers_stay_no_fabricated_stay_other', 'set to leave' in research and 'does not confirm any permanent destination' in research and 'No qualifying completed permanent Chelsea-sell/Jackson destination notice' in research and '`Stay`, `No move` and `Other` are not invented' in research)
ck('ghana_resignation_before_qualifying_appointment_window', 'stepped down July5' in research and 'before the post-August1 appointment window' in research and 'does not disqualify a later reappointment' in research and 'neither is it an appointment' in research)
ck('sydney_and_f1_events_not_misread', "last year's champions" in research and 'no official Aston Martin 2027 full-lineup' in research and 'August30' in research and 'Hassan' in lessons and 'no explicit Sydney withdrawal appears' in lessons)
ck('omitted_candidates_and_residual_lessons_preserved', 'Residual probability is not retroactive credit for an omitted truth' in lessons and 'five-outcome cap must not define the real-world candidate universe' in lessons and 'An external candidate need not appear in a bounded news search' in lessons and 'Manchester City, Thailand and Brighton' in lessons)
ck('quota_and_transport_attempts_not_mislabeled', 'One unsuccessful quota attempt' in research and 'produced no evidence' in research and 'One earlier malformed transport attempt' in research and 'does not enter the accepted-export reconciliation' in research and 'One external-search quota failure produced no evidence' in lessons)
ck('strict_cutoff_and_no_delegates', 'publication-capped at **2026-08-24**' in research and '161,312 record occurrences' in research and '62 article directories' in research and 'external Exa search tool returned' in research and 'No delegates were used' in research)
ck('no_aug24_clock_or_aug25_export_yet',state['current_simulation_date']==DAY and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and opening['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('journal_opening_reconciled_close_not_called','No August24 closing transition has been called' in journal and '98 active / 98 covered / 154 resolved' in journal and 'One audited transition; four settlements' in journal)
pending=set(a)-scope
ck('other84_valid_inheritances_not_falsely_reviewed',len(pending)==84 and all(q in v['forecasts'] for q in pending) and 'not labeled as comprehensively researched today' in research)
failed=[k for k,x in checks.items() if not x]
summary={'total':252,'active':98,'covered':98,'resolved':154,'accepted_export_records':4,'unique_updates':4,'reviewed_unchanged':10,'targeted_review_count':14,'other_valid_inheritances':84,'export_sha256':xsha,'successful_search_calls':0,'external_quota_attempts':1,'delegates_used':0,'newly_resolved_excluded':sorted(new)}
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('Refusing baseline/clock authorization. Correct substantive mismatch without modifying immutable inputs.')
for p in [m/f'local_discovery_{DAY}.json',m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Refusing existing audit, discovery or baseline overwrite: {p}')
discovery={'simulation_date':DAY,'evidence_cutoff':DAY,'local_directories':62,'publication_capped_occurrences_from_may1':161312,'current_directory_records':2885,'current_directory_publication_capped':2778,'current_directory_future_excluded':107,'api_search_units':0,'successful_search_calls':0,'external_quota_attempts':1,'external_quota_result':'exhausted global quota; no evidence returned','accepted_forecast_calls':4,'rejected_transport_attempts':1,'delegates_used':0,'immutable_inputs_modified':False}
dp=m/f'local_discovery_{DAY}.json';dp.write_text(json.dumps(discovery,ensure_ascii=False,indent=2)+'\n')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August24 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Four material revisions plus ten retentions;84 other active forecasts remain valid and covered.','accepted_export_record_count':4,'unique_question_count':4,'rejected_transport_attempts':[{'qid':'277370','reason':'outcomes supplied as string rather than dictionary; rejected by validation and never accepted','included_in_export':False}],'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'source':'publication_capped_local_evidence'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'other_valid_inheritances':sorted(pending),'current_export':{'path':f'predictions/{DAY}.json','records':4,'unique_qids':4,'sha256':xsha},'successful_search_calls':0,'external_quota_attempts':1,'delegates_used':0,'research_notebook':f'memory/RESEARCH_{DAY}.md','local_discovery':f'memory/{dp.name}','closing_journal':f'memory/DAILY_{DAY}.md','integrity_audit':f'memory/{ap.name}','clock_advanced_this_session':False}
apgl=m/f'accepted_calls_{DAY}.json';apgl.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
nb={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August24 close for August25 opening','state':summary,'source_export':ledger['current_export'],'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'local_discovery_sha256':hashlib.sha256(dp.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(nb['opening_records'])==98 and len(nb['resolved_baseline'])==154
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(nb,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True)
apgl.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in scope})
flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]
assert flags==['53266','277370','772246','874244','903529'] and set(flags)=={'277370','53266','772246','874244','903529'}
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=4,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=14,accepted_export_records=4,accepted_export_sha256=xsha,search_budget_delta=0,successful_search_calls=0,external_quota_attempts=1,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=flags,metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'''
## Four revisions audited — one isolated transition authorized

A full eligible-corpus review recovered Celtic's August19 **3–0** first-leg win. Celtic is now Champions League `.965`/Europa League `.035`, preserving the undecided second leg. Villa–Forest was modestly reduced after Villa's 4–0 loss and personnel difficulties; Sydney women were adjusted cautiously because Hassan's recovery/New York focus does not explicitly demonstrate a Sydney withdrawal; mixed doubles was redistributed over actual main-draw pairs with `.700` residual for other pairs and no-qualifying-pair cases.

The targeted scope was **14 qids: four revisions plus ten retentions**. The other **84** active forecasts remain covered and valid without claiming fresh comprehensive review. The four-record export `predictions/{DAY}.json` has SHA-256 `{xsha}`. One rejected transport-style attempt was not an accepted forecast. One external-search request returned the exhausted global quota and produced no evidence; the local corpus was publication-capped at {DAY}. No delegates were used.

All **{len(checks)}/{len(checks)} substantive checks passed before any closing clock call**. The market is **{len(a)} active / {len(v['forecasts'])} covered / {len(resolved)} resolved**. Frozen baseline `memory/pre_transition_{TARGET}.json` has SHA-256 `{bsha}` and {len(nb['opening_records'])} opening records. **Exactly one isolated next_day call is authorized. No second August24 close or cleanup transition after arrival is permitted.**
''')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is now authorized.')
