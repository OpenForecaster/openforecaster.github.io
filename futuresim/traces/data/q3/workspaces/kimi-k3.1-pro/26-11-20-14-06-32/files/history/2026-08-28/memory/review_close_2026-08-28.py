"""August28 pre-clock audit; freezes August29 baseline only after all substantive checks pass."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,math,re,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-28';PREV='2026-08-27';TARGET='2026-08-29';H='58ac4cf965420051eb341cb79b1b4e98a459c19ff20e03fd3231a6bb6bbc501c'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());post=json.loads((m/f'post_transition_{DAY}.json').read_text())
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text());notes=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);incoming={str(x['qid']):x['forecast'] for x in base['opening_records']}
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
expected={'5814':{'Aston Villa':.56,'Nottingham Forest':.17,'Draw':.27}}
retained=set('127253 20480 2260 335239 409386 591807 875467'.split());scope=set(expected)|retained
new=set(post['forecast_exclusions']);xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(k,yes):checks[k]=bool(yes)
def sm(p):return sum((Decimal(str(x)) for x in p.values()),Decimal(0))
ck('86_active_86_covered_166_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==86 and len(res)==166 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in res.values()))
ck('previous_close_hash_audit_and_one_transition',hashlib.sha256(b0).hexdigest()==H and len(incoming)==88 and len(base['resolved_baseline'])==164 and base['accepted_strict_pre_transition_check_count']==19 and base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest() and state['days'][PREV]['deliberate_clock_advances_today']==1 and post['closing_audit_timing']=='BEFORE any August27 closing clock call' and not base['clock_advanced'] and not post['premature_clock_event'])
ck('two_settlements_permanently_excluded',new=={'120116','921981'} and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:res[q]['ground_truth'] for q in new}=={'120116':'Haakon VIII','921981':'Recep Tayyip Erdogan'} and set(incoming)==set(a)|new and all(x['closing_forecast']==incoming[x['qid']] for x in settle['newly_resolved']))
ck('two_scores_exact_and_rounding_preserved',{x['qid']:(x['server_displayed_brier'],x['server_tw_contribution']) for x in settle['newly_resolved']}=={'120116':(.02,-83.40),'921981':(.66,66.27)} and post['performance_after_transition']=={'accuracy':.258,'brier_skill_score':.139,'tw_score':1665.59} and 'official cumulative TW is 1665.59 due to unrounded subtotals/rounding' in settle['tw_reconciliation'] and math.isclose(math.fsum(x['server_tw_contribution'] for x in settle['newly_resolved']),-17.13))
ck('one_accepted_export_exact',len(exports)==1 and exports[0]['question_id']=='5814' and exmap==expected and sm(exmap['5814'])==Decimal('1'))
ck('one_update_is_current_accepted_version',v['forecasts']['5814']==expected['5814'] and v['sources']['5814']==f'predictions/{DAY}.json' and incoming['5814']=={'Aston Villa':.52,'Nottingham Forest':.2,'Draw':.28})
replay=dict(incoming);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('86_forecast_replay_without_settled_qids',active_replay==v['forecasts'] and set(replay)==set(a)|new)
ck('eight_targeted_one_revision_seven_retentions',len(scope)==8 and len(retained)==7 and all(q in a and v['forecasts'][q]==incoming[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**8 active qids: one material revision plus seven reviewed retentions**' in notes and '**Reviewed retention list (7 unique):**' in notes)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or not Decimal(0)<sm(p)<=Decimal(1):bad.append(q)
ck('all_active_outcomes_finite_bounded_specific_max5',not bad)
ck('literal_none_only_if_criteria_explicitly_allow',not any('None' in p and 'none' not in a[q]['resolution_criteria'].lower() for q,p in v['forecasts'].items()))
ck('forest_losses_not_scheduled_match_result',expected['5814']=={'Aston Villa':.56,'Nottingham Forest':.17,'Draw':.27} and 'lost at home to Leeds **1–0' in notes and '**2–0 in the midweek League Cup**' in notes and 'September 12 match against Villa has not been played' in notes and 'reported £45 million Liam Delap signing could help' in notes)
ck('race_scheduling_not_elite_result',v['forecasts']['2260']==incoming['2260'] and v['forecasts']['409386']==incoming['409386'] and 'explicitly places the 2026 Sydney Marathon on **August 30**' in notes and 'not an elite race result' in notes and 'Neither scheduled event is promoted to a result' in notes)
ck('martinelli_not_done_and_no_fabricated_void_label',v['forecasts']['20480']['Al Hilal']==.45 and 'fee and personal contract not finalized' in notes and 'Metadata resolution on August 29 is not a completed permanent transfer' in notes and 'question is void' in notes and 'Stay' not in exmap['5814'])
ck('no_gabriel_jesus_alias_confusion',v['forecasts']['127253']==incoming['127253'] and 'unrelated word **Jesus** in Nottingham Forest' in notes and 'No new official receiving-club announcement' in notes)
ck('barcola_enzo_fee_components_and_completion_uncertain',v['forecasts']['875467']=={'Morgan Rogers':.44,'Bradley Barcola':.36,'Enzo Fernandez':.155,'Elliot Anderson':.02,'Eli Junior Kroupi':.005} and 'I hope we have good news soon but we are still not there' in notes and 'passed without a deal being done' in notes and 'does not establish what pound amount' in notes)
ck('raam_and_ghana_not_overread',v['forecasts']['335239']['Waleed Taha']==.52 and v['forecasts']['591807']['Carlos Queiroz']==.2 and 'does not announce Ra'+"'"+'am'+"'"+'s second-ranked candidate' in notes and "Nigeria's football-federation chief story is a different federation, not Ghana" in notes and 'after August 1' in notes)
ck('three_flags_and_no_current_close_or_target_export',set(q for q in a if a[q]['resolution_date']<=TARGET)=={'20480','2260','409386'} and state['current_simulation_date']==DAY and state['days'][DAY]['accepted_api_calls']==0 and not state['days'][DAY]['clock_advanced_for_today_close'] and post['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('scope_cutoff_and_no_external_search','publication-capped at **2026-08-28**' in notes and 'No external search request or delegate was used' in notes and 'other **78 active forecasts remain valid and covered**' in notes and len(set(a)-scope)==78 and 'No August28 closing transition has been called' in journal)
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
ck('all_citations_exist_and_respect_cutoff',not missing and len(urls)==8)
summary={'total':252,'active':86,'covered':86,'resolved':166,'accepted_export_records':1,'unique_updates':1,'reviewed_unchanged':7,'targeted_review_count':8,'other_valid_inheritances':78,'export_sha256':xsha,'successful_search_calls':0,'delegates_used':0,'newly_resolved_excluded':sorted(new),'verified_citation_count':len(urls)}
failed=[k for k,yes in checks.items() if not yes]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'missing_or_future_citations':missing,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('No baseline/clock authorization. Correct the substantive mismatch.')
for p in [m/f'local_discovery_{DAY}.json',m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Already exists; refusing overwrite: {p}')
discovery={'simulation_date':DAY,'evidence_cutoff':DAY,'current_directory_eligible_record_occurrences':2656,'current_directory_future_published_excluded':42,'current_directory_counted':1,'older_and_wider_search':'Bounded, publication-capped entity/topic searches; no global absence claim.','accepted_forecast_calls':1,'rejected_transport_attempts':0,'successful_search_calls':0,'delegates_used':0,'verified_research_citations':[{'url':u,'date_publish':sources[u]} for u in urls],'immutable_inputs_modified':False}
dp=m/f'local_discovery_{DAY}.json';dp.write_text(json.dumps(discovery,ensure_ascii=False,indent=2)+'\n')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August28 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'One material revision,seven reviewed retentions,78 other valid inheritances.','accepted_calls':[{'call_index':1,'qid':'5814','title_at_su
[...truncated]