"""August29 pre-clock audit; freezes August30 baseline only after substantive checks pass."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,math,re,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-29';PREV='2026-08-28';TARGET='2026-08-30';H='0bc3abf9eccaf3877b2049527ea8ad4f57a54d68954b2235cd5022205ec089f0'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());post=json.loads((m/f'post_transition_{DAY}.json').read_text())
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text());notes=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);incoming={str(x['qid']):x['forecast'] for x in base['opening_records']}
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
expected={
'30434':{'Rumesh Tharanga Pathirage':.66,'Julian Weber':.12,'Anderson Peters':.11,'Arshad Nadeem':.045,'Dawid Wegner':.035},
'695205':{'Rumesh Tharanga Pathirage':.72,'Arshad Nadeem':.24,'Rohit Yadav':.02,'Yashvir Singh':.01,'Sachin Yadav':.005},
'875467':{'Bradley Barcola':.62,'Morgan Rogers':.26,'Enzo Fernandez':.1,'Elliot Anderson':.015,'Eli Junior Kroupi':.005},
'5814':{'Aston Villa':.52,'Nottingham Forest':.2,'Draw':.28},
'487575':{'Manchester City':.46,'Manchester United':.32,'Draw':.22},
'971366':{'Jofra Archer':.27,'Gus Atkinson':.24,'Ollie Robinson':.19,'Josh Tongue':.16,'Shoaib Bashir':.06},
'52657':{'DAU: Mother':.09,'Bucking Fastard':.09,'NAZA':.085,'It Will Happen Tonight':.08,'A Good Little Soldier':.07}}
order=['30434','695205','875467','5814','487575','971366','52657']
retained=set('127253 224345 335239 591807 79046 891014'.split());scope=set(expected)|retained
new=set(post['forecast_exclusions']);xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(k,yes):checks[k]=bool(yes)
def sm(p):return sum((Decimal(str(x)) for x in p.values()),Decimal(0))
ck('83_active_83_covered_169_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==83 and len(res)==169 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in res.values()))
ck('previous_close_hash_audit_and_one_transition',hashlib.sha256(b0).hexdigest()==H and len(incoming)==86 and len(base['resolved_baseline'])==166 and base['accepted_strict_pre_transition_check_count']==20 and base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest() and state['days'][PREV]['deliberate_clock_advances_today']==1 and post['closing_audit_timing']=='BEFORE any August28 closing clock call' and not base['clock_advanced'] and not post['premature_clock_event'])
ck('three_settlements_permanently_excluded',new=={'20480','2260','409386'} and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:res[q]['ground_truth'] for q in new}=={'20480':'Al-Hilal','2260':'Addisu Gobena','409386':'Peres Jepchirchir'} and set(incoming)==set(a)|new and all(x['closing_forecast']==incoming[x['qid']] for x in settle['newly_resolved']))
ck('three_scores_exact_and_displayed_tw_reconciled',{x['qid']:(x['server_displayed_brier'],x['server_tw_contribution']) for x in settle['newly_resolved']}=={'20480':(.65,-2.13),'2260':(.21,20.81),'409386':(-.05,-5.12)} and post['performance_after_transition']=={'accuracy':.262,'brier_skill_score':.143,'tw_score':1679.15} and math.isclose(math.fsum(x['server_tw_contribution'] for x in settle['newly_resolved']),13.56) and math.isclose(2*incoming['20480']['Al Hilal']-math.fsum(x*x for x in incoming['20480'].values()),.65385) and math.isclose(2*incoming['2260']['Addisu Gobena']-math.fsum(x*x for x in incoming['2260'].values()),.208125) and 'Peres Jepchirchir was omitted' in notes)
ck('seven_accepted_exports_exact_in_order',len(exports)==7 and [str(x['question_id']) for x in exports]==order and exmap==expected and all(sm(p)<=Decimal(1) for p in exmap.values()))
ck('seven_updates_are_current_accepted_versions',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in expected.items()))
replay=dict(incoming);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('83_forecast_replay_without_settled_qids',active_replay==v['forecasts'] and set(replay)==set(a)|new)
ck('thirteen_targeted_seven_revisions_six_retentions',len(scope)==13 and len(retained)==6 and all(q in a and v['forecasts'][q]==incoming[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**13 active qids: seven material revisions plus six reviewed retentions**' in notes and '**Reviewed retention list (6 unique):**' in notes)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event','no move'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or not Decimal(0)<sm(p)<=Decimal(1):bad.append(q)
ck('all_active_outcomes_finite_bounded_specific_max5',not bad)
ck('literal_none_only_if_criteria_explicitly_allow',not any('None' in p and 'none' not in a[q]['resolution_criteria'].lower() for q,p in v['forecasts'].items()))
ck('chopra_injury_removes_two_javelin_branches_not_results','Neeraj Chopra' not in exmap['30434'] and 'Neeraj Chopra' not in exmap['695205'] and 'sit out the rest of this season' in notes and '11 of 12 competitions in 2026' in notes and 'Rohit Yadav' in exmap['695205'] and exmap['30434']['Rumesh Tharanga Pathirage']==.66 and exmap['695205']['Rumesh Tharanga Pathirage']==.72 and 'No final has been played' in notes)
ck('barcola_rogers_fee_basis_not_conflated',exmap['875467']==expected['875467'] and all(x in notes for x in ['£106 million','£17 million','£123 million','£117 million','guaranteed cash']) and 'after-window completed-fee reporting is still required' in notes)
ck('forest_derby_actual_results_not_future_fixtures',exmap['5814']==expected['5814'] and exmap['487575']==expected['487575'] and 'Liverpool 2–2 Forest' in notes and '4–1 win at Crystal Palace' in notes and '2–0 loss at promoted Hull' in notes and 'September 12 fixture remains unplayed' in notes and 'September derby also remains unplayed' in notes and 'scheduled for August 30, not already a result' in notes)
ck('second_test_form_not_third_test_scorecard',exmap['971366']==expected['971366'] and all(x in notes for x in ['4–11','3–26','2–27']) and 'not the required third-Test official scorecard' in notes)
ck('naza_candidate_not_award_result',exmap['52657']==expected['52657'] and '15/18' not in exmap['52657'] and 'only documentary among **21 Golden Lion contenders**' in notes and 'award ceremony remain future events' in notes and exmap['52657']['NAZA']==.085)
ck('retentions_no_fabricated_transfer_or_fixture_completion',v['forecasts']['127253']==incoming['127253'] and v['forecasts']['79046']==incoming['79046'] and v['forecasts']['335239']==incoming['335239'] and 'Stay' not in v['forecasts']['127253'] and 'No move' not in v['forecasts']['127253'] and "Tomorrow's metadata flag is a prompt for one final review, not evidence of a transfer" in notes and "Monday's fixture and its full-time result remain future" in notes and 'no public naming of the required second position' in notes)
ck('nongovernment_shelter_and_old_coach_not_qualifying_events',v['forecasts']['224345']==incoming['224345'] and v['forecasts']['591807']==incoming['591807'] and 'not a formal government state-of-emergency declaration' in notes and 'The qualifying window is September 1–5 and has not begun' in notes and 'any qualifying appointment must be after August 1 and before the international window' in notes)
ck('alcaraz_retained_sinner_not_repriced_twice',v['forecasts']['891014']==incoming['891014'] and '891014' not in exmap and 'Sinner was already absent' in notes and 'wrist uncertainty' in notes)
ck('one_next_flag_no_current_close_or_target_export',set(q for q in a if a[q]['resolution_date']<=TARGET)=={'127253'} and state['current_simulation_date']==DAY and state['days'][DAY]['accepted_api_calls']==0 and not state['days'][DAY]['clock_advanced_for_today_close'] and post['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('scope_cutoff_and_no_external_search','publication-capped at **2026-08-29**' in notes and 'No external search request or delegate was used' in notes and 'other **70 active forecasts remain valid and covered**' in notes and len(set(a)-scope)==70 and 'No August29 closing transition has been called' in journal)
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
ck('all_15_citations_exist_and_respect_cutoff',not missing and len(urls)==15)
summary={'total':252,'active':83,'covered':83,'resolved':169,'accepted_e
[...truncated]