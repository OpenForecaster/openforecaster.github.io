"""August22 substantive pre-close audit; no clock/forecast/search API calls."""
from pathlib import Path
from decimal import Decimal
import json,math,sys,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-22';TARGET='2026-08-23'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());opening=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
bp0=m/f'pre_transition_{DAY}.json';b0=bp0.read_bytes();base=json.loads(b0);research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text();exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
order=['260735','372528','669987','772246','408930']
expected={
 '260735':{'Coco Gauff':.28,'Iga Swiatek':.38,'Jessica Pegula':.19,'Sara Bejlek':.15},
 '372528':{'Arthur Fils':.225,'Brandon Nakashima':.34,'Flavio Cobolli':.18,'Frances Tiafoe':.255},
 '669987':{'Charles Leclerc':.025,'George Russell':.24,'Kimi Antonelli':.17,'Lando Norris':.51,'Oscar Piastri':.04},
 '772246':{'Andreeva and Medvedev':.005,'Errani and Vavassori':.03,'Pegula and Fritz':.02,'Swiatek and Ruud':.025,'Williams and Alcaraz':.012},
 '408930':{'Ben Shelton':.28,'Brandon Nakashima':.21,'Frances Tiafoe':.13,'Taylor Fritz':.25,'Tommy Paul':.075}}
retained_list='120116 127253 162316 22056 222955 277370 354508 388162 461239 53266 588637 608158 623398 834692 874244 875467 876325 891014 903529 964047'.split();retained=set(retained_list);scope=set(expected)|retained;old_in={str(x['qid']):x['forecast'] for x in base['opening_records']};new=set(opening['forecast_exclusions']);expected_new={'187330','48050','720892','72132','97251','974146'};xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(name,value):checks[name]=bool(value)
def decsum(p):return sum((Decimal(str(x)) for x in p.values()),Decimal('0'))
ck('market_108_active_108_covered_144_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==108 and len(resolved)==144 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_and_resolved_ground_truth_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in resolved.values()))
ck('six_settlements_permanently_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(exmap) and {q:resolved[q]['ground_truth'] for q in new}=={'187330':'Alex Palou','48050':'Tiangong Ultra','720892':'Mike Rogers','72132':'Leeds United','97251':'Hull City','974146':'Trabzonspor'})
ck('previous_frozen_hash_and_one_authorized_transition',hashlib.sha256(b0).hexdigest()=='16b483acf47e4fe623865803e3c7ce41bca3998c07e6020302365e62395f1d55' and opening['closing_audit_timing']=='BEFORE the Aug21 closing clock call' and opening['premature_clock_event'] is False and state['days']['2026-08-21']['deliberate_clock_advances_today']==1)
ck('all_settlements_recovered_from_frozen_close',len(settle['newly_resolved'])==6 and settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and all(x['closing_forecast']==old_in[x['qid']] for x in settle['newly_resolved']))
score_expect={'187330':(.734,.73,73.40),'48050':(-.2354,-.24,-23.54),'720892':(-.0098375,-.01,-1.63),'72132':(.2774,.28,31.49),'97251':(-.2866,-.29,-28.66),'974146':(.37915,.38,-1.27)}
ck('literal_and_displayed_six_scores_preserved',all(any(x['qid']==q and math.isclose(x['literal_closing_brier'],e[0]) and math.isclose(x['server_displayed_brier'],e[1]) and math.isclose(x['server_tw_contribution'],e[2]) for x in settle['newly_resolved']) for q,e in score_expect.items()))
ck('official_performance_reconciles_49_79',opening['performance_after_transition']=={'accuracy':.23,'brier_skill_score':.123,'tw_score':1589.88} and math.isclose(sum(x['server_tw_contribution'] for x in settle['newly_resolved']),49.79))
ck('actual_export_exactly_five_unique_latest_records',len(exports)==len(exmap)==5 and [str(x['question_id']) for x in exports]==order and exmap==expected)
ck('updates_active_export_overlay_reconciled',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('exact_25_scope_and_20_retentions',len(scope)==25 and len(retained)==len(retained_list)==20 and not set(expected)&retained and all(q in a and v['forecasts'][q]==old_in[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**25 active qids: five unique material revisions and 20 reviewed retentions**' in research and 'not a fresh comprehensive review of all 108' in research)
replay=dict(old_in);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('all108_replayed_six_settled_removed',len(old_in)==114 and len(base['resolved_baseline'])==138 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','bejlek_not_used'};bad=[];bad_none=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or decsum(p)<=0 or decsum(p)>1:bad.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:bad_none.append(q)
ck('all_outcomes_real_finite_bounded_max5_no_placeholders',not bad)
ck('literal_none_only_explicitly_permitted',not bad_none)
ck('women_cincy_exact_four_normalized_and_eliminations',decsum(expected['260735'])==1 and set(expected['260735'])=={'Iga Swiatek','Jessica Pegula','Coco Gauff','Sara Bejlek'} and all(q not in expected['260735'] for q in ['Madison Keys','Marta Kostyuk','Elena Rybakina','Amanda Anisimova']) and 'Bejlek beat Keys **3-6, 6-4, 7-6(5)**' in research and 'Gauff beat Kostyuk **6-2, 6-2**' in research)
ck('men_cincy_exact_four_normalized_and_eliminations',decsum(expected['372528'])==1 and set(expected['372528'])=={'Brandon Nakashima','Frances Tiafoe','Arthur Fils','Flavio Cobolli'} and 'Nakashima beat Fritz **7-6(9), 4-6, 6-3**' in research and 'Tiafoe beat Musetti **7-6(2), 7-5**' in research)
ck('dutch_actual_main_qualifying_not_sprint_only',expected['669987']['Lando Norris']==.51 and 'actual **main Grand Prix qualifying grid**' in research and 'Norris pole, Russell second, Antonelli third, Piastri fourth, Hamilton fifth and Leclerc sixth' in research and "Russell's completed sprint win remains distinct" in research and decsum(expected['669987'])==Decimal('.985'))
ck('mixed_pair_confirmed_partners_without_claimed_loss',expected['772246']['Williams and Alcaraz']==.012 and expected['772246']['Pegula and Fritz']==.02 and all(x not in expected['772246'] for x in ['Rybakina and Fritz','Navarro and Sinner']) and 'does **not** establish the draw' in research and 'None' not in expected['772246'])
ck('us_open_hardcourt_form_not_cincy_elimination',expected['408930']['Brandon Nakashima']==.21 and 'Taylor Fritz' in expected['408930'] and '**separate New York forecasts**, not Cincinnati eliminations' in research and 'Shelton retains the lead' in research)
ck('all_20_retentions_have_specific_evidence',all(f'q{q}' in research for q in retained))
ck('imminent_athletics_not_yet_resolved','not a completed men\'s400m hurdles or women\'s100m result' in research and 'metadata dates are not results' in research)
ck('bouaddi_expectation_not_completion','expected to make a move** for Bouaddi' in research and 'without confirming a completed permanent transfer' in research and 'do not turn it into certainty' in research)
ck('future_dates_do_not_fabricate_accession_moscow_or_xi','Hospitalization/regency do not change the legal crown holder' in research and 'planning does not satisfy actual presence' in research and 'not show Xi completed an in-person Middle East visit' in research)
ck('eurovision_measles_bounded_absence_not_proof','Older contest-eligibility and boycott stories are distinct' in research and 'local absence cannot prove none exists elsewhere' in research)
ck('conditional_transfer_no_invented_stay','Existing conditional destinations and noncompletion/other residual probabilities remain' in research and 'no `Stay` or `Other` label is invented' in research)
ck('label_lesson_tiangong_and_not_universal','**Tiangong Ultra**' in lessons and 'Do not assume that semantic similarity' in lessons and 'not convert this one nonmatch into a universal theory' in lessons)
ck('transfer_and_candidate_lessons_preserved','**Mike Rogers**' in lessons and 'per-candidate qualification checks' in lessons and 'q974146 returned exact **Trabzonspor .26**' in lessons and 'Act on credible transfer developments before the official signing' in lessons)
disc=json.loads((m/f'local_discovery_{DAY}.json').read_text())
ck('strict_cutoff_zero_successful_searches',disc['records_seen']==1995 and disc['future_dated_records_excluded']==83 and disc['api_search_units']==0 and disc['evidence_cutoff']==DAY and 'attempt does not supply evidence' in research and '**1,995 records' in research and '**83 later-publication records**' in research)
ck('bounded_local_no_agent','Bounded local nonmatches are not proof of nonexistence elsewhere' in research and 'No agents were launched or used' in research and 'qid0 was rejected' in research)
ck('no_aug22_clock_yet_or_next_export',state['current_simulation_date']==DAY and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and opening['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('journal_no_close_yet','No August22 closing transition has been called' in journal and 'full substantive close audit' in journal and '108 active / 108 covered / 144 resolved' in journal)
pending=set(a)-scope
ck('83_other_inheritances_valid_not_falsely_reviewed',len(pending)==83 and all(q in v['forecasts'] for q in pending) and 'other 83 active forecasts remain valid and covered' in research)
failed=[k for k,x in checks.items() if not x]
summary={'total':252,'active':108,'covered':108,'resolved':144,'accepted_export_records':5,'unique_updates':5,'reviewed_unchanged':20,'targeted_review_count':25,'deferred_without_fresh_review':83,'export_sha256':xsha,'successful_search_calls':0,'exhausted_quota_attempts':3,'delegate_final_reports_used':0,'future_publication_records_excluded':83,'newly_resolved_excluded':sorted(new)}
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('Refusing baseline and clock authorization. Fix substantive mismatch without rewriting immutable sources.')
for p in [m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Refusing existing audit/baseline overwrite: {p}')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August22 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False};ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Five material updates plus20 retentions;83 other active inheritances valid and covered.','accepted_export_record_count':5,'unique_question_count':5,'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'source':'parent_publication_capped_local_evidence'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'deferred_no_fresh_review':sorted(pending),'current_export':{'path':f'predictions/{DAY}.json','records':5,'unique_qids':5,'sha256':xsha},'rejected_malformed_qid0_affected_no_active_forecasts':True,'search_success_count':0,'exhausted_quota_attempts':3,'delegate_final_reports_used':0,'research_notebook':f'memory/RESEARCH_{DAY}.md','closing_journal':f'memory/DAILY_{DAY}.md','integrity_audit':f'memory/{ap.name}','clock_advanced_this_session':False}
nb={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August22 close for August23 opening','state':summary,'source_export':ledger['current_export'],'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(nb['opening_records'])==108 and len(nb['resolved_baseline'])==144
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(nb,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest();ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True)
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in scope});state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=5,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=25,accepted_export_records=5,accepted_export_sha256=xsha,search_budget_delta=0,exhausted_quota_attempts=3,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET],metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'''
## Targeted review complete — one isolated transition authorized

Five material revisions were exported: `260735, 372528, 669987, 772246, 408930`. Cincinnati forecasts now cover only the completed confirmed semifinal fields; the Dutch GP forecast uses actual main-race qualifying rather than Friday's sprint pole. Mixed-doubles pair participation is not a completed elimination. Current hardcourt form informs, but does not settle, the later US Open American question.

The targeted scope is **25 qids = five revisions +20 retentions**, leaving **83 valid inherited active forecasts** without claiming a fresh comprehensive review. All108 active questions remain covered; all144 resolved are excluded. Today's six settlement contributions reconcile TW to **1589.88**. The incorrect Tiangong romanization, low Mike Rogers branch and Trabzonspor's negative TW despite positive close are retained in `SCORING_LESSONS.md`.

All **{len(checks)}/{len(checks)} substantive checks passed before the clock**. Five-record export SHA-256 `{xsha}`. Frozen `memory/pre_transition_{TARGET}.json`, SHA-256 `{bsha}`. Three external attempts only reproduced exhausted quota and supplied no evidence; no agent was used. **Exactly one isolated next_day call is now authorized; no second August22 transition or cleanup transition after arrival is permitted.**
''')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is authorized after passing pre-close audit.')
