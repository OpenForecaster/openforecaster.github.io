"""August31 pre-clock audit; freezes September1 baseline only after all checks pass."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,math,re,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-31';PREV='2026-08-30';TARGET='2026-09-01';H='6f3283d577bb0bef8c769e1e5ec9ac147f533c8ce1dab6a4b106c3fd77f9fae6'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());post=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
notes=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text()
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);incoming={str(x['qid']):x['forecast'] for x in base['opening_records']}
exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
expected={
'875467':{'Bradley Barcola':.7,'Morgan Rogers':.2,'Enzo Fernandez':.08,'Elliot Anderson':.015,'Eli Junior Kroupi':.005},
'790870':{'Banque Misr':.3,'Bank of China':.04,'Emirates NBD':.04,'Bank Muscat':.035,'China CITIC Bank':.03},
'891014':{'Carlos Alcaraz':.39,'Alexander Zverev':.21,'Ben Shelton':.1,'Taylor Fritz':.085,'Stefanos Tsitsipas':.04},
'608158':{'Aryna Sabalenka':.28,'Coco Gauff':.235,'Iga Swiatek':.18,'Elena Rybakina':.11,'Jessica Pegula':.135},
'5814':{'Aston Villa':.47,'Nottingham Forest':.23,'Draw':.3}}
order=['875467','790870','891014','608158','5814'];retained=set('224345 284913 408930 591807 712131 971366'.split());scope=set(expected)|retained
new=set(post['forecast_exclusions']);xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(k,yes):checks[k]=bool(yes)
def sm(p):return sum((Decimal(str(x)) for x in p.values()),Decimal(0))
ck('80_active_80_covered_172_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==80 and len(res)==172 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_resolved_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in res.values()))
ck('previous_close_hash_audit_and_one_transition',hashlib.sha256(b0).hexdigest()==H and len(incoming)==82 and len(base['resolved_baseline'])==170 and base['accepted_strict_pre_transition_check_count']==24 and base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest() and state['days'][PREV]['deliberate_clock_advances_today']==1 and post['closing_audit_timing']=='BEFORE any August30 closing clock call' and not base['clock_advanced'] and not post['premature_clock_event'])
ledger=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
ck('prior_six_export_and_close_hashes_verified',ledger['pre_transition_baseline_sha256']==H and len(ledger['accepted_calls'])==6 and ledger['clock_authorized_once_isolated'] and not ledger['clock_advanced_this_session'] and base['source_export']['sha256']==hashlib.sha256((w/f'predictions/{PREV}.json').read_bytes()).hexdigest())
ck('two_settlements_exact_and_excluded',new=={'335239','79046'} and new.isdisjoint(exmap) and new.isdisjoint(v['forecasts']) and {q:res[q]['ground_truth'] for q in new}=={'335239':'Yoav Segalovich','79046':'Arsenal'} and set(incoming)==set(a)|new and {x['qid']:(x['server_displayed_brier'],x['server_tw_contribution']) for x in settle['newly_resolved']}=={'335239':(-.29,-28.7),'79046':(.88,59.14)} and math.isclose(-math.fsum(x*x for x in incoming['335239'].values()),-.28695) and math.isclose(2*incoming['79046']['Arsenal']-math.fsum(x*x for x in incoming['79046'].values()),.8792) and post['performance_after_transition']=={'accuracy':.266,'brier_skill_score':.145,'tw_score':1703.96} and '1703.95' in settle['tw_reconciliation'])
ck('five_accepted_exports_exact_in_order',len(exports)==5 and [str(x['question_id']) for x in exports]==order and exmap==expected and all(sm(p)<=Decimal(1) for p in exmap.values()))
ck('five_updates_current_accepted_versions',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in expected.items()))
replay=dict(incoming);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('80_forecast_replay_without_settled_qids',active_replay==v['forecasts'] and set(replay)==set(a)|new)
ck('eleven_targeted_five_revisions_six_retentions',len(scope)==11 and len(retained)==6 and all(q in a and v['forecasts'][q]==incoming[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**11 active qids: five material revisions plus six reviewed retentions**' in notes and '**Reviewed retention list (6 unique):**' in notes)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled','no event','no move'};bad=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or not Decimal(0)<sm(p)<=Decimal(1):bad.append(q)
ck('all_active_outcomes_finite_bounded_specific_max5',not bad)
ck('literal_none_only_if_criteria_explicitly_allow',not any('None' in p and 'none' not in a[q]['resolution_criteria'].lower() for q,p in v['forecasts'].items()))
ck('barcola_package_and_uncompleted_alvarez_not_conflated',exmap['875467']==expected['875467'] and 'package worth about £120 million' in notes and "Rogers's £117 million" in notes and "record's publication-date field is August 20" in notes and 'proposed, uncompleted transfer' in notes and 'about **$47 million**' in notes and 'rather than near-certainty' in notes)
ck('banque_candidate_not_premature_sanction_result',exmap['790870']==expected['790870'] and 'Mashreq' not in exmap['790870'] and 'proposed rulemaking' in notes and 'stopped short of imposing sanctions' in notes and 'another bank this week' in notes and 'predates the window' in notes and 'without pretending the qualifying event has occurred' in notes)
ck('djokovic_and_fils_eliminated_alcaraz_result_precise',exmap['891014']==expected['891014'] and all(x not in exmap['891014'] for x in ['Novak Djokovic','Arthur Fils']) and exmap['891014']['Stefanos Tsitsipas']==.04 and 'Novak Djokovic first-round loss to Mariano Navone' in notes and '7–6(5), 5–7, 4–6, 6–2, 6–1' in notes and '6–4, 6–4, 6–4 win over Roman Safiullin' in notes and '139 days' in notes and 'first-round loss to Stefanos Tsitsipas' in notes and 'Fils therefore does not become the replacement branch' in notes)
ck('women_opening_wins_modest_not_elimination_claim',exmap['608158']==expected['608158'] and exmap['608158']['Aryna Sabalenka']==.28 and exmap['608158']['Jessica Pegula']==.135 and '6–2, 6–4 win over Camila Osorio' in notes and '6–3, 6–2 win over Elena-Gabriela Ruse' in notes and 'only small increases' in notes and 'No current completed result was located for Gauff, Swiatek or Rybakina' in notes)
ck('villa_completed_loss_has_counterevidence',exmap['5814']==expected['5814'] and '0–1 loss to Arsenal' in notes and 'two defeats and no goals' in notes and 'marked improvement' in notes and 'Suzuki and Jackson impressed' in notes and 'two-point home reduction' in notes and 'September 12 Forest match is still unplayed' in notes)
ck('ghana_no_old_appointment_promoted',v['forecasts']['591807']==incoming['591807'] and 'no qualifying appointment' in notes and 'prior resignation, not a new appointment' in notes and 'No newly reported coach may be invented' in notes)
ck('gaza_and_haze_windows_not_yet_resolved',v['forecasts']['712131']==incoming['712131'] and v['forecasts']['224345']==incoming['224345'] and 'September 1–7 and begins tomorrow' in notes and '`None` is expressly allowed' in notes and 'September 1–5' in notes and 'without a declaration remain nonqualifying' in notes)
ck('american_progress_and_laliga_schedule_not_assumed',v['forecasts']['408930']==incoming['408930'] and v['forecasts']['284913']==incoming['284913'] and 'their eliminations alone do not establish an American' in notes and 'No Rayo result was located' in notes and 'scheduled third match is not an outcome' in notes)
ck('cricket_same_results_not_double_counted',v['forecasts']['971366']==incoming['971366'] and 'adds no third-Test bowling result or decisive selection change' in notes and 'repeating the same information does not justify' in notes)
ck('one_next_flag_no_current_close_or_target_export',set(q for q in a if a[q]['resolution_date']<=TARGET)=={'875467'} and state['current_simulation_date']==DAY and state['days'][DAY]['accepted_api_calls']==0 and not state['days'][DAY]['clock_advanced_for_today_close'] and post['no_second_clock_call'] is True and not (w/f'predictions/{TARGET}.json').exists())
ck('scope_cutoff_and_no_external_search','publication-capped at **2026-08-31**' in notes and 'No external search request or delegate was used' in notes and 'other **69 active forecasts remain valid and covered**' in notes and len(set(a)-scope)==69 and 'No August31 closing transition has been called' in journal)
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
ck('all_13_citations_exist_and_respect_cutoff',not missing and len(urls)==13)
summary={'total':252,'active':80,'covered':80,'resolved':172,'accepted_export_records':5,'unique_updates':5,'reviewed_unchan
[...truncated]