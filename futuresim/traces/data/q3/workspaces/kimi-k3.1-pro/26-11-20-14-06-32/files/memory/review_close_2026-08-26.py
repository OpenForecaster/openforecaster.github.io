"""August26 evidence, coverage and transport audit; freezes August27 close without API or clock calls."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,math,re,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-26';PREV='2026-08-25';TARGET='2026-08-27'
H='e017c82f24f6d3a3a18ef2cff529ca01496d145716abb928246ee3dac78dbf8a'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());post=json.loads((m/f'post_transition_{DAY}.json').read_text())
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text());notes=(m/f'RESEARCH_{DAY}.md').read_text()
journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);incoming={str(x['qid']):x['forecast'] for x in base['opening_records']}
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
expected={'876325':{'Manchester City':.26,'Real Madrid':.035,'Paris Saint-Germain':.02,'Bayern Munich':.005}}
retained=set('120116 162316 20480 450664 5814 79046 875467 921981'.split());scope=set(expected)|retained
new=set(post['forecast_exclusions']);xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(k,v):checks[k]=bool(v)
def sm(p):return sum((Decimal(str(x)) for x in p.values()),Decimal(0))
ck('91_active_91_covered_161_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==91 and len(res)==161 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in res.values()))
ck('prior_single_transition_and_frozen_hash',hashlib.sha256(b0).hexdigest()==H and len(incoming)==93 and len(base['resolved_baseline'])==159 and base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest() and state['days'][PREV]['deliberate_clock_advances_today']==1 and post['closing_audit_timing']=='BEFORE any August25 closing clock call' and not post['premature_clock_event'])
ck('two_settlements_excluded_exact_truths',new=={'588637','834692'} and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:res[q]['ground_truth'] for q in new}=={'588637':'Aston Villa','834692':'Egypt'} and set(incoming)==set(a)|new and all(x['closing_forecast']==incoming[x['qid']] for x in settle['newly_resolved']))
ck('frozen_scores_and_tw_reconciliation',{x['qid']:(x['server_displayed_brier'],x['server_tw_contribution']) for x in settle['newly_resolved']}=={'588637':(-.08,-7.87),'834692':(.02,2.04)} and post['performance_after_transition']=={'accuracy':.246,'brier_skill_score':.132,'tw_score':1666.69} and settle['tw_reconciliation']=='1672.52 -7.87 +2.04 =1666.69.' and math.isclose(math.fsum(x['server_tw_contribution'] for x in settle['newly_resolved']),-5.83))
ck('one_accepted_export_exact',len(exports)==len(exmap)==1 and exports[0]['question_id']=='876325' and exmap==expected and sm(exmap['876325'])==Decimal('.320') and hashlib.sha256(exb).hexdigest()==xsha)
ck('one_accepted_export_overlay',v['forecasts']['876325']==expected['876325'] and v['sources']['876325']==f'predictions/{DAY}.json' and incoming['876325']['Manchester City']==.18)
replay=dict(incoming);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('91_forecasts_replay_without_settled_qids',active_replay==v['forecasts'] and set(replay)==set(a)|new)
ck('nine_targeted_one_revision_eight_retentions',len(scope)==9 and len(retained)==8 and all(q in a and v['forecasts'][q]==incoming[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**9 active qids: one material revision plus eight reviewed retentions**' in notes and '**Reviewed retention list (8 unique):**' in notes)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or sm(p)<=0 or sm(p)>1:bad.append(q)
ck('all_active_probabilities_finite_bounded_max5_and_specific',not bad)
ck('literal_none_only_if_expressly_permitted',not any('None' in p and 'None' not in a[q]['resolution_criteria'] for q,p in v['forecasts'].items()))
ck('enzo_expected_bid_not_completed_transfer',expected['876325']['Manchester City']==.26 and 'expected to firm up their interest' in notes and 'no qualifying deal exists yet' in notes and 'nears Spurs' in notes)
ck('record_holder_and_completed_fee_direction_preserved',v['forecasts']['875467']=={'Morgan Rogers':.65,'Bradley Barcola':.255,'Enzo Fernandez':.045,'Elliot Anderson':.025,'Eli Junior Kroupi':.01} and 'below Rogers' in notes and 'bgaWspnne' not in notes)
ck('imminent_candidate_checks_no_fabricated_stay',v['forecasts']['162316']['Liverpool']==.695 and v['forecasts']['450664']==incoming['450664'] and v['forecasts']['450664']['Al Hilal']==.015 and 'not authorize a `Stay` or `Other` answer' in notes and 'No new destination evidence' in notes)
ck('health_sco_and_scheduled_matches_not_misread',v['forecasts']['120116']=={'Harald V':.9,'Haakon VIII':.1} and v['forecasts']['921981']==incoming['921981'] and 'completed death or accession' in notes and 'zero matching reports' in notes and 'Neither scheduled match has been played' in notes)
ck('metadata_flags_review_not_completion', [q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]==['162316','450664','876325'] and 'No new Martinelli report' in notes)
ck('date_cutoff_no_delegate_or_external_search', 'publication-capped at **2026-08-26**' in notes and 'No external search request or delegate was used' in notes and 'no external search quota was consumed today' in notes)
ck('no_current_close_or_target_export',state['current_simulation_date']==DAY and state['days'][DAY]['accepted_api_calls']==0 and state['days'][DAY]['clock_advanced_for_today_close'] is False and post['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('journal_and_scope_count_separate_other82','No August26 closing transition has been called' in journal and 'other **82 active forecasts remain valid and covered**' in notes and 'not comprehensively researched today' in notes and len(set(a)-scope)==82)
urls=sorted(set(re.findall(r'\]\((https?://[^)]+)\)',notes)));sources={}
for p in (w/'articles').glob('**/articles.jsonl'):
 missing_urls=set(urls)-set(sources)
 if not missing_urls:break
 for line in p.read_text().splitlines():
  hits=[u for u in missing_urls if f'"url": "{u}"' in line or f'"url":"{u}"' in line]
  if hits:
   r=json.loads(line)
   for u in hits:sources[u]=r.get('date_publish') or ''
missing=[(u,sources.get(u)) for u in urls if not sources.get(u) or sources[u]>DAY]
ck('every_citation_exists_and_is_within_cutoff',not missing)
summary={'total':252,'active':91,'covered':91,'resolved':161,'accepted_export_records':1,'unique_updates':1,'reviewed_unchanged':8,'targeted_review_count':9,'other_valid_inheritances':82,'export_sha256':xsha,'successful_search_calls':0,'delegates_used':0,'newly_resolved_excluded':sorted(new),'verified_citation_count':len(urls)}
failed=[k for k,yes in checks.items() if not yes]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'missing_or_future_citations':missing,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('No baseline/clock authorization. Correct the substantive mismatch.')
for p in [m/f'local_discovery_{DAY}.json',m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Already exists; refusing overwrite: {p}')
# Authorization writes start only after every substantive check passes.
discovery={'simulation_date':DAY,'evidence_cutoff':DAY,'current_directory_eligible_record_occurrences':3090,'current_directory_future_published_excluded':59,'current_directory_counted':1,'prior_full_corpus_cutoff':PREV,'accepted_forecast_calls':1,'rejected_transport_attempts':0,'successful_search_calls':0,'delegates_used':0,'verified_research_citations':[{'url':u,'date_publish':sources[u]} for u in urls],'immutable_inputs_modified':False}
dp=m/f'local_discovery_{DAY}.json';dp.write_text(json.dumps(discovery,ensure_ascii=False,indent=2)+'\n')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August26 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'One material revision,eight retentions,82 valid active inheritances.','accepted_calls':[{'call_index':1,'qid':'876325','title_at_submission':a['876325']['title'],'outcomes':expected['876325'],'accepted':True,'current_export_version':True,'source':'publication_capped_local_evidence'}],'current_export':{'path':f'predictions/{DAY}.json','records':1,'unique_qids':1,'sha256':xsha},'reviewed_unchanged':sorted(retained),'other_valid_inheritances':sorted(set(a)-scope),'successful_search_calls':0,'delegates_used':0,'integrity_audit':f'memory/{ap.name}','local_discovery':f'memory/{dp.name}','research_notebook':f'memory/RESEARCH_{DAY}.md','clock_advanced_this_session':False}
apgl=m/f'accepted_calls_{DAY}.json';apgl.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
nb={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Exact frozen authoritative August26 close for August27 opening','state':summary,'source_export':ledger['current_export'],'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'local_discovery_sha256':hashlib.sha256(dp.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(res.items())],'opening_performance':post['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(nb['opening_records'])==91 and len(nb['resolved_baseline'])==161
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(nb,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True);apgl.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in scope})
flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=1,unique_update_qids=['876325'],reviewed_unchanged=sorted(retained),targeted_review_count=9,accepted_export_records=1,accepted_export_sha256=xsha,successful_search_calls=0,search_budget_delta=0,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=flags,metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'''\n## Enzo bid update; audited close\n\nOne evidence-based revision moved Enzo Fernandez to Manchester City from `.18` to `.26` after the Guardian reported an expected bid. It is not a completed-transfer claim. Eight qids were specifically reviewed and retained; 82 other active forecasts remain valid and covered. The late SCO, Harald, transfer and match checks did not establish the required completed outcomes.\n\n**{len(checks)}/{len(checks)} substantive checks passed before any clock call**, including eligible citations and exact single-record export SHA-256 `{xsha}`. `memory/pre_transition_{TARGET}.json` is frozen at SHA-256 `{bsha}` with 91 opening active records and 161 resolved baseline records. **Exactly one isolated next_day call is authorized; no second August26 close or cleanup clock call is permitted after arrival.**\n''')
(m/'SCORING_LESSONS.md').write_text(lessons+'''\n## August 26 opening — long-window transfer candidates and small correct alternatives\n\n- Nicolas Jackson's returned **Aston Villa** was omitted from a five-club forecast inherited from June 24. Long-window transfer forecasts need recurring receiving-club recalibration, not only repeated searches for already favored destinations. `Juventus .24` was not evidence that all other credible clubs could be discarded.\n- Xi Jinping's returned **Egypt** was an exact `.025` key. It gives literal Brier **+.02035**, official +.02 and TW +2.04. Small correct alternatives can yield a positive close even if the top branch is wrong. Jackson's literal absent-key Brier was −.07865; official contributions −7.87 +2.04 = **−5.83**, reconciling cumulative TW to **1666.69**.\n- The August 26 Guardian reports City **expected to firm up their Enzo interest by making a bid**. This justified a modest `.18` to `.26` probability update, not an assertion that a bid or completed transfer had happened. The separate AFP article still reports a passed bid deadline without a deal.\n- Completed Bouaddi's €95 million plus potential €5 million is below Morgan Rogers's £117 million Chelsea fee. Price direction, currency and whether a transfer has actually been completed are separate inputs; a headline about an incoming medical or neared move is not a completed Premier League-record transaction.\n''')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is authorized.')
