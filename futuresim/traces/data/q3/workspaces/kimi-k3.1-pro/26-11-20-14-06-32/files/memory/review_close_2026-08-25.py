"""August25 substantive close audit and August26 baseline; makes no API or clock calls."""
from pathlib import Path
from decimal import Decimal
import json, math, sys, hashlib, re
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-25';PREV='2026-08-24';TARGET='2026-08-26'
H='fd1e7fe8a7e2981978b3b82788750d18ea9c1cc3114f0e51a74575b23ac6063e'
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
new=set(opening['forecast_exclusions']);expected_new={'277370','53266','772246','874244','903529'}
order=['20480','591807','450664','875467','876325']
expected={
 '20480':{'Al Hilal':.45,'Paris Saint-Germain':.16,'Newcastle United':.12,'Atletico Madrid':.055,'Bayern Munich':.025},
 '591807':{'Carlos Queiroz':.20,'Herve Renard':.145,'Slaven Bilic':.085,'Tom Saintfiet':.065,'Kwesi Appiah':.055},
 '450664':{'Galatasaray':.115,'Inter Milan':.035,'Juventus':.29,'Manchester United':.185,'Al Hilal':.015},
 '875467':{'Morgan Rogers':.65,'Bradley Barcola':.255,'Enzo Fernandez':.045,'Elliot Anderson':.025,'Eli Junior Kroupi':.01},
 '876325':{'Manchester City':.18,'Real Madrid':.035,'Paris Saint-Germain':.02,'Bayern Munich':.005}}
retained_list='127253 120116 162316 2260 335239 409386 56802 5814 588637 79046 790870 834692 921981'.split()
retained=set(retained_list);scope=set(expected)|retained
xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(name,value):checks[name]=bool(value)
def decsum(p):return sum((Decimal(str(x)) for x in p.values()),Decimal('0'))
ck('market_93_active_93_covered_159_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==93 and len(resolved)==159 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_truth_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in resolved.values()))
ck('five_new_settlements_permanently_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:resolved[q]['ground_truth'] for q in new}=={'277370':'Europa League','53266':'Bruno Fernandes','772246':'Patten and Siniakova','874244':'John Ratcliffe','903529':'Pennsylvania'})
ck('source_frozen_baseline_and_one_prior_audited_clock',hashlib.sha256(b0).hexdigest()==H and base['forecast_overlay_audit'].endswith('final_audit_2026-08-24.json') and base['accepted_strict_pre_transition_check_count']==28 and opening['closing_audit_timing']=='BEFORE any August24 closing clock call' and opening['premature_clock_event'] is False and state['days'][PREV]['deliberate_clock_advances_today']==1)
ck('five_settlements_derived_from_frozen_close',len(settle['newly_resolved'])==5 and settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and settle['frozen_baseline_sha256']==H and all(x['closing_forecast']==old_in[x['qid']] for x in settle['newly_resolved']))
score_expect={'277370':(-.86,24.18),'53266':(.91,81.08),'772246':(-.02,-.31),'874244':(-.28,-47.87),'903529':(-.10,-9.77)}
ck('frozen_arithmetic_and_official_settlement_scores',all(any(x['qid']==q and math.isclose(x['server_displayed_brier'],e[0]) and math.isclose(x['server_tw_contribution'],e[1]) for x in settle['newly_resolved']) for q,e in score_expect.items()))
ck('official_tw_reconciliation_preserved',opening['performance_after_transition']=={'accuracy':.246,'brier_skill_score':.132,'tw_score':1672.52} and math.isclose(math.fsum(x['server_tw_contribution'] for x in settle['newly_resolved']),47.31) and '1625.21 +24.18 +81.08 -.31 -47.87 -9.77 =1672.52' in settle['tw_reconciliation'])
ck('five_export_unique_latest_records',len(exports)==len(exmap)==5 and [str(x['question_id']) for x in exports]==order and exmap==expected and 'Five active-qid forecasts were accepted' in research)
ck('active_export_overlay_reconciled',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('scope_18_five_revisions_13_retentions',len(scope)==18 and len(retained)==len(retained_list)==13 and not set(expected)&retained and all(q in a and v['forecasts'][q]==old_in[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**18 active qids: five material revisions and 13 reviewed retentions**' in research and 'other **75 active forecasts remain valid and covered**' in research and '**Reviewed retention list (13 unique):**' in research)
replay=dict(old_in);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('all93_replayed_five_settled_removed',len(old_in)==98 and len(base['resolved_baseline'])==154 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or decsum(p)<=0 or decsum(p)>1:bad.append(q)
ck('all_real_finite_bounded_max5_no_placeholders',not bad)
ck('literal_none_only_permitted_by_explicit_criteria',not any('None' in p and 'None' not in a[q]['resolution_criteria'] for q,p in v['forecasts'].items()))
ck('export_probability_sums_exact',{q:str(decsum(p)) for q,p in expected.items()}=={'20480':'0.810','591807':'0.550','450664':'0.640','875467':'0.985','876325':'0.240'})
ck('martinelli_real_candidate_not_completed_transfer',expected['20480']=={'Al Hilal':.45,'Paris Saint-Germain':.16,'Newcastle United':.12,'Atletico Madrid':.055,'Bayern Munich':.025} and 'not reached a final fee agreement' in research and 'not a completed transfer' in research and '2655793/sport' in research)
ck('current_record_holder_and_correct_buyer_direction',expected['875467']['Morgan Rogers']==.65 and expected['875467']['Bradley Barcola']==.255 and 'Yan Diomande' not in expected['875467'] and 'Morgan Rogers' not in old_in['875467'] and '£117 million' in research and '£116 million' in research and 'not an incoming Premier League purchase' in research and decsum(expected['875467'])==Decimal('.985'))
ck('enzo_new_price_disagreement_not_completed_move',expected['876325']['Manchester City']==.18 and old_in['876325']['Manchester City']==.23 and 'expired bid deadline' in research and 'not a completed transfer' in research)
ck('ghana_stale_resigned_candidate_reduced',expected['591807']['Carlos Queiroz']==.20 and decsum(expected['591807'])==Decimal('.550') and 'stepped down July 5' in research and 'found no subsequent report' in research and 'resignation legally precludes reappointment' in research and 'bounded search rules out outside reporting' in research)
ck('al_hilal_observed_spelling_probability_retained',expected['450664']['Al Hilal']==.015 and 'Al-Hilal' not in expected['450664'] and all(expected['450664'][k]==v for k,v in old_in['450664'].items() if k!='Al-Hilal') and old_in['450664']['Al-Hilal']==.015 and 'All five probabilities are unchanged' in research)
ck('jackson_chelsea_player_no_completed_destination',v['forecasts']['588637']==old_in['588637'] and 'for Nicolas Jackson for Chelsea' in research and 'These do not confirm any completed permanent destination' in research)
ck('xi_future_india_white_house_not_middle_east_arrival',v['forecasts']['834692']==old_in['834692'] and 'White House on September 24' in research and 'not the Middle East' in research and 'scheduled or possible itineraries do not count' in research)
ck('harald_health_not_accession',v['forecasts']['120116']==old_in['120116']=={'Harald V':.9,'Haakon VIII':.1} and 'responded to treatment' in research and 'not a death or legal accession' in research)
ck('modi_sco_meeting_not_ukraine_topic_confirmation',v['forecasts']['921981']==old_in['921981'] and 'not a Kremlin-announced bilateral devoted to the Ukraine war' in research)
ck('other_specific_targeted_retentions',all(f'q{q}' in research for q in retained) and 'Sydney Marathon' in research and 'Iranian privately owned airline' in research and 'August 31–September 6' in research and 'not a Raam slate announcement' in research)
ck('five_settlement_lessons_preserved','John Ratcliffe' in journal and 'Patten–Siniakova' in journal and 'Pennsylvania' in journal and 'Europa League' in journal and '47.31' in journal and 'No question was submitted merely because its metadata date was near' in research)
ck('date_cutoff_no_delegates_and_search_controls','publication-capped at **2026-08-25**' in research and 'No delegates were used' in research and 'no external search call was made today' in research and '125 future-published records excluded' in research)
ck('no_aug25_clock_or_aug26_export_yet',state['current_simulation_date']==DAY and state['days'][DAY]['accepted_api_calls']==0 and state['days'][DAY]['clock_advanced_for_today_close'] is False and state['days'][DAY]['deliberate_clock_advances_today']==0 and opening['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('journal_opening_reconciled_close_not_called','No August25 closing transition has been called' in journal and '93 active / 93 covered / 159 resolved' in journal and 'One audited transition; five settlements' in journal)
ck('next_metadata_flags_only_not_event_evidence',[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]==['588637','834692'])
pending=set(a)-scope
ck('other75_valid_inheritances_not_falsely_reviewed',len(pending)==75 and all(q in v['forecasts'] for q in pending) and 'not represented as freshly comprehensively researched today' in research)
# Check every citation against locally stored, within-cutoff publications before authorization.
urls=sorted(set(re.findall(r'\]\((https?://[^)]+)\)',research)));source_dates={}
for p in (w/'articles').glob('**/articles.jsonl'):
 rest=set(urls)-set(source_dates)
 if not rest:break
 for line in p.read_text().splitlines():
  found=[u for u in rest if f'"url": "{u}"' in line or f'"url":"{u}"' in line]
  if found:
   r=json.loads(line)
   for u in found:source_dates[u]=r.get('date_publish') or ''
missing=[{'url':u,'date_publish':source_dates.get(u)} for u in urls if not source_dates.get(u) or source_dates[u]>DAY]
ck('all_research_citations_exist_and_are_within_cutoff',not missing)
for p in [m/f'local_discovery_{DAY}.json',m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Refusing existing audit, discovery, or baseline overwrite: {p}')
summary={'total':252,'active':93,'covered':93,'resolved':159,'accepted_export_records':5,'unique_updates':5,'reviewed_unchanged':13,'targeted_review_count':18,'other_valid_inheritances':75,'export_sha256':xsha,'successful_search_calls':0,'delegates_used':0,'newly_resolved_excluded':sorted(new),'verified_citation_count':len(urls)}
failed=[k for k,x in checks.items() if not x]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'missing_or_future_citations':missing,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('Refusing baseline and clock authorization. Correct substantive mismatch without modifying immutable inputs.')
# All checks precede every write.
discovery={'simulation_date':DAY,'evidence_cutoff':DAY,'local_directories':63,'all_record_occurrences':164615,'publication_capped_record_occurrences':164490,'future_published_record_occurrences_excluded':125,'current_directory_eligible_records':3071,'current_directory_future_published_excluded':95,'api_search_units':0,'successful_search_calls':0,'accepted_forecast_calls':5,'rejected_transport_attempts':0,'delegates_used':0,'immutable_inputs_modified':False,'verified_research_citations':[{'url':u,'date_publish':source_dates[u]} for u in urls]}
dp=m/f'local_discovery_{DAY}.json';dp.write_text(json.dumps(discovery,ensure_ascii=False,indent=2)+'\n')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August25 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Five material revisions plus 13 retentions;75 other active forecasts remain valid and covered.','accepted_export_record_count':5,'unique_question_count':5,'accepted_calls':[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':True,'current_export_version':True,'source':'publication_capped_local_evidence'} for i,q in enumerate(order,1)],'reviewed_unchanged':sorted(retained),'other_valid_inheritances':sorted(pending),'current_export':{'path':f'predictions/{DAY}.json','records':5,'unique_qids':5,'sha256':xsha},'successful_search_calls':0,'delegates_used':0,'research_notebook':f'memory/RESEARCH_{DAY}.md','local_discovery':f'memory/{dp.name}','closing_journal':f'memory/DAILY_{DAY}.md','integrity_audit':f'memory/{ap.name}','clock_advanced_this_session':False}
apgl=m/f'accepted_calls_{DAY}.json';apgl.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
nb={'simulation_date':DAY,'target_opening_date':TARGET,'purpose':'Frozen authoritative August25 close for August26 opening','state':summary,'source_export':ledger['current_export'],'market_sha256_before_close':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'forecast_overlay_sha256':hashlib.sha256(json.dumps(v['forecasts'],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'forecast_overlay_audit':f'memory/{ap.name}','forecast_overlay_audit_sha256':hashlib.sha256(ap.read_bytes()).hexdigest(),'local_discovery_sha256':hashlib.sha256(dp.read_bytes()).hexdigest(),'opening_records':[{'qid':q,'title':a[q]['title'],'resolution_criteria':a[q]['resolution_criteria'],'metadata_resolution_date':a[q]['resolution_date'],'forecast':v['forecasts'][q],'forecast_source':v['sources'][q]} for q in sorted(a)],'resolved_baseline':[{'qid':q,'title':r['title'],'ground_truth':r['ground_truth'],'resolution_date':r['resolution_date']} for q,r in sorted(resolved.items())],'opening_performance':opening['performance_after_transition'],'accepted_strict_pre_transition_check_count':len(checks),'clock_advanced':False,'research_evidence':f'memory/RESEARCH_{DAY}.md','closing_evidence':f'memory/DAILY_{DAY}.md'}
assert len(nb['opening_records'])==93 and len(nb['resolved_baseline'])==159
bp=m/f'pre_transition_{TARGET}.json';bp.write_text(json.dumps(nb,ensure_ascii=False,indent=2)+'\n');bsha=hashlib.sha256(bp.read_bytes()).hexdigest()
ledger.update(pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,clock_authorized_once_isolated=True);apgl.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
state['last_review_date']=DAY;state['question_last_review'].update({q:DAY for q in scope})
flags=[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]
state['days'][DAY].update(status='review_audited_ready_for_transition',accepted_api_calls=5,unique_update_qids=order,reviewed_unchanged=sorted(retained),targeted_review_count=18,accepted_export_records=5,accepted_export_sha256=xsha,successful_search_calls=0,search_budget_delta=0,pre_transition_baseline=f'memory/{bp.name}',pre_transition_baseline_sha256=bsha,next_day_metadata_flags=flags,metadata_flags_are_not_literal_cutoffs=True,clock_advanced_for_today_close=False,deliberate_clock_advances_today=0,closing_audited_before_clock=True,single_isolated_next_day_authorized=True,no_second_clock_call=True)
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{DAY}.md').open('a') as f:f.write(f'''\n## Five revisions audited — one isolated transition authorized\n\nMartinelli's reported Al Hilal interest, the confirmed Morgan Rogers £117 million record, Enzo Fernandez's City price impasse and Ghana's resigned-coach stale forecast drove five active-qid revisions. The targeted scope was **18 qids: five material revisions plus 13 retentions**; **75 other active forecasts remain covered without a claim of fresh comprehensive review**. No Jackson permanent destination or Xi Middle East visit was established. Patten–Siniakova, Ratcliffe and other resolved questions received no submission.\n\nAll **{len(checks)}/{len(checks)} substantive checks passed before any closing clock call**, including {len(urls)} within-cutoff source citations. The five-record export `predictions/{DAY}.json` has SHA-256 `{xsha}`. Frozen baseline `memory/pre_transition_{TARGET}.json` has SHA-256 `{bsha}` with {len(nb['opening_records'])} opening records. **Exactly one isolated next_day call is authorized. No second August25 close or cleanup transition after arrival is permitted.**\n''')
(m/'SCORING_LESSONS.md').write_text(lessons+'''\n## August 25 opening and candidate-direction review\n\n- Celtic returned the short `Europa League`; `UEFA Europa League .035` had exact-key Brier **−.93245**, while arithmetic crediting the standard-name key is **−.86245** and official Brier **−.86**, consistent with that key. A 3–0 first-leg advantage was not a 96.5% completed tie: retain real two-leg uncertainty. Bruno Fernandes `.73` yielded literal +.908375, official +.91 and TW +81.08.\n- Patten–Siniakova, John Ratcliffe and Pennsylvania were omitted real candidates. An entry field, envoy-only candidate class or broad state-risk discussion does not establish a closed candidate universe. Residual probability is not a named exact answer or retroactive credit. Metadata flags `588637` and `834692` are review prompts, not proof that the event has occurred.\n- Martinelli's August 25 Al Hilal report supports optimism on all three sides but expressly says the club fee and personal contract are not final. This justifies adding a material destination branch before completion, not treating it as an official signing.\n- The player/fee comparison must check the **buyer's league**, the completed fee and the relevant currency. Yan Diomande moved to Real Madrid, so his €125 million transfer is not an incoming Premier League purchase. Elliot Anderson's £116 million Manchester City move was overtaken by Morgan Rogers's completed £117 million Chelsea move. Barcola's €150 million PSG price remains a proposed fee/stumbling block, not a completed transfer.\n- Queiroz's July 5 resignation made a `.54` return-to-Ghana branch stale; it was reduced even though a bounded search cannot legally or empirically exclude an outside reappointment. Goal or friendly appearances likewise do not establish permanent transfers.\n- Two local helper scripts failed before producing results or writing state: a mismatched bracket in a read-only title printer and a stale variable in an initial transfer-context condition. These errors were corrected without affecting evidence or immutable records. Three preliminary draft citation URLs were corrected after explicit lookup. Verify canonical citations rather than reconstructing a plausible URL slug.\n''')
print('FROZEN',bp,'SHA256',bsha)
print('Exactly one isolated next_day call is now authorized.')
