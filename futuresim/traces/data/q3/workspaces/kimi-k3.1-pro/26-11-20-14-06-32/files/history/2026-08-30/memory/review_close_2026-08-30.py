"""August30 pre-clock audit; freezes August31 baseline only after all checks pass."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,math,re,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-30';PREV='2026-08-29';TARGET='2026-08-31';H='3baf0ebe6ad4f557ee2950ec65a9614c3738c126d073f1a240a7b709ad277b95'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());post=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
notes=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);incoming={str(x['qid']):x['forecast'] for x in base['opening_records']}
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
expected={
'79046':{'Arsenal':.72,'Aston Villa':.1,'Draw':.18},
'487575':{'Manchester City':.44,'Manchester United':.34,'Draw':.22},
'5814':{'Aston Villa':.49,'Nottingham Forest':.22,'Draw':.29},
'971366':{'Jofra Archer':.23,'Gus Atkinson':.18,'Ollie Robinson':.34,'Josh Tongue':.16,'Shoaib Bashir':.05},
'284913':{'Real Madrid':.45,'Barcelona':.45,'Atletico Madrid':.065,'Villarreal':.025},
'568969':{'Kylian Mbappe':.34,'Vinicius Junior':.14,'Jude Bellingham':.11,'Cucho Hernandez':.11,'Antony':.075}}
order=['79046','487575','5814','971366','284913','568969']
retained=set('224345 335239 52657 591807 668636 875467 891014'.split());scope=set(expected)|retained
new=set(post['forecast_exclusions']);xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(k,yes):checks[k]=bool(yes)
def sm(p):return sum((Decimal(str(x)) for x in p.values()),Decimal(0))
ck('82_active_82_covered_170_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==82 and len(res)==170 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in res.values()))
ck('previous_close_hash_audit_and_one_transition',hashlib.sha256(b0).hexdigest()==H and len(incoming)==83 and len(base['resolved_baseline'])==169 and base['accepted_strict_pre_transition_check_count']==22 and base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest() and state['days'][PREV]['deliberate_clock_advances_today']==1 and post['closing_audit_timing']=='BEFORE any August29 closing clock call' and not base['clock_advanced'] and not post['premature_clock_event'])
ledger=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
ck('prior_seven_export_and_close_hashes_verified',ledger['pre_transition_baseline_sha256']==H and len(ledger['accepted_calls'])==7 and ledger['clock_authorized_once_isolated'] and not ledger['clock_advanced_this_session'] and base['source_export']['sha256']==hashlib.sha256((w/f'predictions/{PREV}.json').read_bytes()).hexdigest())
ck('barcelona_settlement_exact_and_excluded',new=={'127253'} and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and res['127253']['ground_truth']=='Barcelona' and set(incoming)==set(a)|new and 'Barcelona' not in incoming['127253'] and math.isclose(-math.fsum(x*x for x in incoming['127253'].values()),-.056375) and {x['qid']:(x['server_displayed_brier'],x['server_tw_contribution']) for x in settle['newly_resolved']}=={'127253':(-.06,-5.64)} and post['performance_after_transition']=={'accuracy':.262,'brier_skill_score':.142,'tw_score':1673.51})
ck('six_accepted_exports_exact_in_order',len(exports)==6 and [str(x['question_id']) for x in exports]==order and exmap==expected and all(sm(p)<=Decimal(1) for p in exmap.values()))
ck('six_updates_current_accepted_versions',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in expected.items()))
replay=dict(incoming);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('82_forecast_replay_without_settled_qid',active_replay==v['forecasts'] and set(replay)==set(a)|new)
ck('thirteen_targeted_six_revisions_seven_retentions',len(scope)==13 and len(retained)==7 and all(q in a and v['forecasts'][q]==incoming[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**13 active qids: six material revisions plus seven reviewed retentions**' in notes and '**Reviewed retention list (7 unique):**' in notes)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event','no move'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or not Decimal(0)<sm(p)<=Decimal(1):bad.append(q)
ck('all_active_outcomes_finite_bounded_specific_max5',not bad)
ck('literal_none_only_if_criteria_explicitly_allow',not any('None' in p and 'none' not in a[q]['resolution_criteria'].lower() for q,p in v['forecasts'].items()))
ck('villa_arsenal_result_and_exits_not_future_result',exmap['79046']==expected['79046'] and exmap['79046']['Arsenal']>.7 and all(x in notes for x in ['£50 million','£7.5m','4–0 defeat to Brighton','3–0 opening win over Coventry','unplayed future fixture']) and 'officially announced' in notes and 'Monday' in notes)
ck('united_actual_result_tempers_derby_not_overreacts',exmap['487575']==expected['487575'] and 'Manchester United 5–2 Ipswich Town' in notes and 'Fernandes scored a hat-trick' in notes and 'defensive vulnerabilities' in notes and 'September derby is unplayed' in notes)
ck('villa_forest_future_not_double_counted',exmap['5814']==expected['5814'] and 'September 12 Villa–Forest match itself is unplayed' in notes and "Villa's future Arsenal result is not counted a second time" in notes)
ck('robinson_form_not_third_test_scorecard',exmap['971366']==expected['971366'] and exmap['971366']['Ollie Robinson']==max(exmap['971366'].values()) and all(x in notes for x in ['194-run second-Test victory','4–24 in the second innings after 4–11 in the first','16 wickets across the two Tests']) and 'not a third-Test scorecard' in notes and 'September 9' in notes)
ck('real_perfect_start_and_bellingham_candidate',exmap['284913']==expected['284913'] and exmap['568969']==expected['568969'] and exmap['284913']['Real Madrid']==exmap['284913']['Barcelona'] and exmap['568969']['Jude Bellingham']==.11 and 'Abde Ezzalzouli' not in exmap['568969'] and 'nine points from three matches' in notes and 'game in hand' in notes and "Bellingham's solo opening goal" in notes and 'not already played' in notes)
ck('raam_retained_no_fabricated_announcement',v['forecasts']['335239']==incoming['335239'] and 'Other' not in v['forecasts']['335239'] and 'no new named Ra' in notes and 'Tomorrow' in notes and 'criterion still permits announcement of a planned candidacy' in notes)
ck('ghana_and_fees_no_unsupported_override',v['forecasts']['591807']==incoming['591807'] and v['forecasts']['875467']==incoming['875467'] and 'no qualifying fresh appointment today' in notes and 'prior resignation' in notes and 'base and maximum reported package conventions are still not conflated' in notes)
ck('haze_window_not_declared_early',v['forecasts']['224345']==incoming['224345'] and 'not a formal government declaration' in notes and 'window starts September 1' in notes)
ck('venice_candidate_not_winner',v['forecasts']['52657']==incoming['52657'] and 'no award result' in notes and 'award event remains future' in notes)
ck('usopen_scheduled_matches_and_withdrawal_not_results',v['forecasts']['891014']==incoming['891014'] and v['forecasts']['668636']==incoming['668636'] and 'Casper Ruud withdrew with a back injury' in notes and 'scheduled night-session match' in notes and 'not a new Italian GP result or qualifying order' in notes)
ck('two_next_flags_no_current_close_or_target_export',set(q for q in a if a[q]['resolution_date']<=TARGET)=={'335239','79046'} and state['current_simulation_date']==DAY and state['days'][DAY]['accepted_api_calls']==0 and not state['days'][DAY]['clock_advanced_for_today_close'] and post['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('scope_cutoff_and_no_external_search','publication-capped at **2026-08-30**' in notes and 'No external search request or delegate was used' in notes and 'other **69 active forecasts remain valid and covered**' in notes and len(set(a)-scope)==69 and 'No August30 closing transition has been called' in journal)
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
ck('all_12_citations_exist_and_respect_cutoff',not missing and len(urls)==12)
summary={'total':252,'active':82,'covered':82,'resolved':170,'accepted_export_records':6,'unique_updates':6,'reviewed_unchanged':7,'targeted_review_count':13,'other_valid_inheritances':69,'export_sha256':xsha,'successful_search_calls':0,'delegates_used':0,'newly_resolved_excluded':sorted(new),'verified_citation_count':len(urls)}
failed=[k for k,yes in checks.items() if not yes]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'missing_or_future_citations':missing,**summary,'clock_advanced_for_today_close':Fal
[...truncated]