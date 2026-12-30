"""Strict August27 pre-clock close audit; creates an August28 frozen baseline only after passing."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,math,re,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-27';PREV='2026-08-26';TARGET='2026-08-28'
H='f2ce58f4716ce6cdaed9303ca45de3840423f026e916160d19e175432bc256d9'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());post=json.loads((m/f'post_transition_{DAY}.json').read_text())
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text());notes=(m/f'RESEARCH_{DAY}.md').read_text()
journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);incoming={str(x['qid']):x['forecast'] for x in base['opening_records']}
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
expected={
 '120116':{'Harald V':.70,'Haakon VIII':.30},
 '875467':{'Morgan Rogers':.440,'Bradley Barcola':.360,'Enzo Fernandez':.155,'Elliot Anderson':.020,'Eli Junior Kroupi':.005}
}
retained=set('127253 20480 2260 335239 409386 591807 921981'.split());scope=set(expected)|retained
new=set(post['forecast_exclusions']);xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(k,yes):checks[k]=bool(yes)
def sm(p):return sum((Decimal(str(x)) for x in p.values()),Decimal(0))
ck('88_active_88_covered_164_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==88 and len(res)==164 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in res.values()))
ck('previous_close_hash_audit_and_exactly_one_transition',hashlib.sha256(b0).hexdigest()==H and len(incoming)==91 and len(base['resolved_baseline'])==161 and base['accepted_strict_pre_transition_check_count']==20 and base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest() and state['days'][PREV]['deliberate_clock_advances_today']==1 and post['closing_audit_timing']=='BEFORE any August26 closing clock call' and not post['premature_clock_event'])
ck('three_settlements_permanently_excluded',new=={'162316','450664','876325'} and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:res[q]['ground_truth'] for q in new}=={'162316':'Liverpool','450664':'Chelsea','876325':'Manchester City'} and set(incoming)==set(a)|new and all(x['closing_forecast']==incoming[x['qid']] for x in settle['newly_resolved']))
ck('three_scores_and_tw_reconciled',{x['qid']:(x['server_displayed_brier'],x['server_tw_contribution']) for x in settle['newly_resolved']}=={'162316':(.90,56.48),'450664':(-.13,-33.97),'876325':(.45,-6.49)} and post['performance_after_transition']=={'accuracy':.254,'brier_skill_score':.137,'tw_score':1682.71} and settle['tw_reconciliation']=='1666.69 +56.48 -33.97 -6.49 =1682.71.' and math.isclose(math.fsum(x['server_tw_contribution'] for x in settle['newly_resolved']),16.02))
ck('two_accepted_exports_exact_in_api_order',len(exports)==2 and [str(x['question_id']) for x in exports]==['120116','875467'] and exmap==expected and sm(exmap['120116'])==Decimal('1') and sm(exmap['875467'])==Decimal('.980') and len(xsha)==64)
ck('two_exports_in_current_overlay',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in expected.items()) and incoming['120116']=={'Harald V':.9,'Haakon VIII':.1} and incoming['875467']['Morgan Rogers']==.65)
replay=dict(incoming);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('88_active_replay_matches_and_no_settled_export',active_replay==v['forecasts'] and set(replay)==set(a)|new)
ck('nine_reviewed_two_revisions_seven_retentions',len(scope)==9 and len(retained)==7 and all(q in a and v['forecasts'][q]==incoming[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**9 active qids: two material revisions plus seven reviewed retentions**' in notes and '**Reviewed retention list (7 unique):**' in notes)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or not Decimal(0)<sm(p)<=Decimal(1):bad.append(q)
ck('all_active_labels_probabilities_and_outcome_caps_valid',not bad)
ck('literal_none_only_with_explicit_criteria',not any('None' in p and 'none' not in a[q]['resolution_criteria'].lower() for q,p in v['forecasts'].items()))
ck('harald_severe_risk_is_not_death_or_accession',expected['120116']=={'Harald V':.70,'Haakon VIII':.30} and '“very serious”' in notes and 'No article established a death or accession' in notes and 'A regency is not a change in reigning monarch' in notes)
ck('fee_direction_completion_and_addons_separate',expected['875467']['Bradley Barcola']==.36 and expected['875467']['Morgan Rogers']==.44 and 'only **just over €116 million guaranteed**' in notes and '“not done yet.”' in notes and 'rather than stating a completed £120 million purchase' in notes)
ck('modi_meeting_not_substituted_for_ukraine_announcement',v['forecasts']['921981']=={'Recep Tayyip Erdogan':.48,'Xi Jinping':.22,'Narendra Modi':.13,'Kassym-Jomart Tokayev':.035,'Masoud Pezeshkian':.02} and 'expected to focus on bilateral trade and economic cooperation' in notes and 'not the required Kremlin announcement' in notes)
ck('sydney_ghana_transfer_and_raam_retentions_preserved',v['forecasts']['409386']['Sifan Hassan']==.085 and v['forecasts']['20480']['Al Hilal']==.45 and v['forecasts']['127253']['Everton']==.22 and v['forecasts']['591807']['Carlos Queiroz']==.2 and v['forecasts']['335239']['Waleed Taha']==.52 and 'No race result exists yet' in notes and 'July 5 resignation' in notes and 'no new Gabriel Jesus permanent-transfer announcement' in notes)
ck('metadata_does_not_replace_sco_publication_window',[q for q in sorted(a,key=lambda q:(a[q]['resolution_date'],int(q))) if a[q]['resolution_date']<=TARGET]==['120116','921981'] and 'metadata resolution August 28 does not override the explicit August 31 source-publication window' in notes)
ck('no_current_close_or_target_export',state['current_simulation_date']==DAY and state['days'][DAY]['status']=='opening_reconciled_targeted_research_in_progress' and state['days'][DAY]['accepted_api_calls']==0 and not state['days'][DAY]['clock_advanced_for_today_close'] and post['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('cutoff_scope_and_no_external_search','publication-capped at **2026-08-27**' in notes and 'No external search request or delegate was used' in notes and 'other **79 active forecasts remain valid and covered**' in notes and len(set(a)-scope)==79 and 'No August27 closing transition has been called' in journal)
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
ck('all_citations_exist_and_respect_evidence_cutoff',not missing and len(urls)==7)
summary={'total':252,'active':88,'covered':88,'resolved':164,'accepted_export_records':2,'unique_updates':2,'reviewed_unchanged':7,'targeted_review_count':9,'other_valid_inheritances':79,'export_sha256':xsha,'successful_search_calls':0,'delegates_used':0,'newly_resolved_excluded':sorted(new),'verified_citation_count':len(urls)}
failed=[k for k,yes in checks.items() if not yes]
print(json.dumps({'status':'passed' if not failed else 'failed','checks':len(checks),'failed':failed,'missing_or_future_citations':missing,**summary,'clock_advanced_for_today_close':False},ensure_ascii=False,indent=2))
if failed:raise SystemExit('No baseline/clock authorization. Correct the substantive mismatch.')
for p in [m/f'local_discovery_{DAY}.json',m/f'accepted_calls_{DAY}.json',m/f'final_audit_{DAY}.json',m/f'pre_transition_{TARGET}.json']:
 if p.exists():raise RuntimeError(f'Already exists; refusing overwrite: {p}')
discovery={'simulation_date':DAY,'evidence_cutoff':DAY,'current_directory_eligible_record_occurrences':2814,'current_directory_future_published_excluded':68,'current_directory_counted':1,'older_and_full_corpus_review':'Publication-capped targeted entity and topic search, not an exhaustive global absence claim.','accepted_forecast_calls':2,'rejected_transport_attempts':0,'successful_search_calls':0,'delegates_used':0,'verified_research_citations':[{'url':u,'date_publish':sources[u]} for u in urls],'immutable_inputs_modified':False}
dp=m/f'local_discovery_{DAY}.json';dp.write_text(json.dumps(discovery,ensure_ascii=False,indent=2)+'\n')
audit={'simulation_date':DAY,'status':'passed','timing':'BEFORE any August27 closing clock call','check_results':checks,'summary':summary,'clock_advanced':False}
ap=m/f'final_audit_{DAY}.json';ap.write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
ledger={'simulation_date':DAY,'evidence_cutoff':DAY,'status':'audited_and_frozen_ready_for_one_transition','scope':'Two material revisions,seven reviewed retentions,79 other valid inheritances.','accepted_calls':[{'call_index':i+1,'qid':q,'title_at_submission':a[q]['title'],'outcomes':expected[q],'accepted':Tr
[...truncated]