"""August23 substantive close audit and baseline freeze; no API or clock calls."""
from pathlib import Path
from decimal import Decimal
import json,math,sys,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-23';PREV='2026-08-22';TARGET='2026-08-24';H='c649707b220feedc883df8796ac72fca0bbde2dba2a93836ed74578024d80690'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());opening=json.loads((m/f'post_transition_{DAY}.json').read_text());settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
b0=(m/f'pre_transition_{DAY}.json').read_bytes();base=json.loads(b0);research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text();lessons=(m/'SCORING_LESSONS.md').read_text();disc=json.loads((m/f'local_discovery_{DAY}.json').read_text());exb=(w/f'predictions/{DAY}.json').read_bytes();exports=json.loads(exb);exmap={str(x['question_id']):x['outcomes'] for x in exports}
order=['120116','772246','608158','408930','668636','79046']
expected={
 '120116':{'Harald V':.9,'Haakon VIII':.1},
 '772246':{'Errani and Vavassori':.065,'Swiatek and Ruud':.055,'Pegula and Fritz':.05,'Williams and Alcaraz':.035,'Navarro and Paul':.035},
 '608158':{'Aryna Sabalenka':.27,'Coco Gauff':.235,'Iga Swiatek':.18,'Elena Rybakina':.11,'Jessica Pegula':.125},
 '408930':{'Ben Shelton':.29,'Taylor Fritz':.25,'Brandon Nakashima':.205,'Frances Tiafoe':.09,'Tommy Paul':.075},
 '668636':{'Kimi Antonelli':.275,'George Russell':.2,'Lewis Hamilton':.17,'Lando Norris':.185,'Charles Leclerc':.09},
 '79046':{'Arsenal':.6,'Aston Villa':.18,'Draw':.22}}
retained_list='127253 162316 277370 335239 388162 450664 461239 53266 588637 623398 673971 834692 874244 875467 876325 891014 903529 964047'.split();retained=set(retained_list);scope=set(expected)|retained
old_in={str(x['qid']):x['forecast'] for x in base['opening_records']};new=set(opening['forecast_exclusions']);expected_new={'22056','222955','260735','354508','372528','669987'};xsha=hashlib.sha256(exb).hexdigest();checks={}
def ck(name,value):checks[name]=bool(value)
def decsum(p):return sum((Decimal(str(x)) for x in p.values()),Decimal('0'))
ck('market_102_active_102_covered_150_resolved',len(v['rows'])==252 and len(a)==len(v['forecasts'])==102 and len(resolved)==150 and not v['errors'] and set(a)==set(v['forecasts']))
ck('active_and_resolved_ground_truth_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' and r['ground_truth'] for r in resolved.values()))
ck('six_settlements_permanently_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(exmap) and {q:resolved[q]['ground_truth'] for q in new}=={'22056':'Alison Dos Santos','222955':'Manchester City','260735':'Coco Gauff','354508':'Melissa Jefferson-Wooden','372528':'Arthur Fils','669987':'Lando Norris'})
ck('frozen_source_hash_and_prior_one_audited_clock',hashlib.sha256(b0).hexdigest()==H and base['forecast_overlay_audit'].endswith('final_audit_2026-08-22.json') and base['accepted_strict_pre_transition_check_count']==31 and opening['closing_audit_timing']=='BEFORE the Aug22 closing clock call' and opening['premature_clock_event'] is False and state['days'][PREV]['deliberate_clock_advances_today']==1)
ck('six_settlements_recovered_from_frozen_close',len(settle['newly_resolved'])==6 and settle['frozen_baseline']==f'memory/pre_transition_{DAY}.json' and settle['frozen_baseline_sha256']==H and all(x['closing_forecast']==old_in[x['qid']] for x in settle['newly_resolved']))
score_expect={'22056':(-.409025,.45,18.65),'222955':(.96951875,.97,16.86),'260735':(.2786,.28,-9.3),'354508':(.5209,.52,62.66),'372528':(.18635,.19,-22.48),'669987':(.671175,.67,-14.04)}
ck('frozen_literal_and_displayed_six_scores_preserved',all(any(x['qid']==q and math.isclose(x['literal_closing_brier'],e[0]) and math.isclose(x['server_displayed_brier'],e[1]) and math.isclose(x['server_tw_contribution'],e[2]) for x in settle['newly_resolved']) for q,e in score_expect.items()))
ck('tw_and_display_rounding_reconciled',opening['performance_after_transition']=={'accuracy':.242,'brier_skill_score':.135,'tw_score':1642.22} and math.isclose(sum(x['server_tw_contribution'] for x in settle['newly_resolved']),52.35) and math.isclose(52.35-52.34,.01) and 'official unrounded change +52.34 =1642.22' in settle['tw_reconciliation'])
ck('exact_six_export_unique_latest_records',len(exports)==len(exmap)==6 and [str(x['question_id']) for x in exports]==order and exmap==expected)
ck('active_export_overlay_reconciled',all(q in a and v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected.items()))
ck('scope_24_six_updates_18_retained',len(scope)==24 and len(retained)==len(retained_list)==18 and not set(expected)&retained and all(q in a and v['forecasts'][q]==old_in[q] and v['sources'][q]!=f'predictions/{DAY}.json' for q in retained) and '**24 active qids: six material revisions and 18 reviewed retentions**' in research and '**18 unique**' in research and '**78 active forecasts remain valid and covered**' in research)
replay=dict(old_in);replay.update(exmap);active_replay={q:p for q,p in replay.items() if q in a}
ck('all102_replayed_six_settled_removed',len(old_in)==108 and len(base['resolved_baseline'])==144 and set(replay)==set(a)|new and active_replay==v['forecasts'])
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above','stay','cancelled'};bad=[];bad_none=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p) or any(type(x) not in (float,int) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()) or decsum(p)<=0 or decsum(p)>1:bad.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:bad_none.append(q)
ck('all_outcomes_real_finite_bounded_max5_no_placeholders',not bad)
ck('literal_none_only_permitted_by_criteria',not bad_none)
ck('harald_health_calibrated_without_announced_accession',decsum(expected['120116'])==1 and expected['120116']=={'Harald V':.9,'Haakon VIII':.1} and 'deteriorated over the weekend' in research and 'bacterial blood infection' in research and 'has responded to this treatment' in research and 'not justify a Haakon majority' in research)
ck('mixed_updates_actual_entry_pairs_not_eliminations','Andreeva and Medvedev' not in expected['772246'] and expected['772246']['Navarro and Paul']==.035 and decsum(expected['772246'])==Decimal('.24') and 'Medvedev withdrew' in research and 'Andreeva and **Rublev**, not Medvedev, are in the qualifying field' in research and 'No draw matchup or completed elimination is asserted' in research and 'withdrawal without a completed loss' in research and 'None' not in expected['772246'])
ck('women_us_open_form_not_cincy_elimination',decsum(expected['608158'])==Decimal('.92') and expected['608158']['Coco Gauff']==.235 and expected['608158']['Jessica Pegula']==.125 and 'Mirra Andreeva' not in expected['608158'] and 'not eliminated from New York' in research and 'not evidence of a singles withdrawal' in research)
ck('american_tiafoe_still_live_with_treatment_risk',expected['408930']['Frances Tiafoe']==.09 and decsum(expected['408930'])==Decimal('.91') and 'upper-left leg and lower back' in research and 'reducing, but not eliminating' in research and 'not Cincinnati eliminations' in research)
ck('monza_current_form_without_fictional_grid',expected['668636']['Lando Norris']==.185 and expected['668636']['Kimi Antonelli']==.275 and 'Monza\'s grid does not yet exist' in research and 'does not carry an automatic winning probability to Italy' in research)
ck('arsenal_villa_all_match_outcomes_future_events',set(expected['79046'])=={'Arsenal','Aston Villa','Draw'} and decsum(expected['79046'])==1 and 'conceded four before halftime' in research and 'do not settle the scheduled future match' in research)
ck('all_18_retentions_specific_evidence',all(f'q{q}' in research for q in retained))
ck('nearest_deadline_no_fake_completed_events','No public-broadcaster boycott announcement' in research and 'not a completed second leg' in research and 'neither a Navy announcement nor AP reporting of arrival at a port' in research and 'No exact PFA-award result or named winner' in research and 'No fresh qualifying Raam second-slate-candidate announcement' in research)
ck('transfers_stay_explicitly_noncompletion_residuals','no `Stay` or `Other` label is invented' in research and 'not name a completed permanent destination' in research and 'Other players\' completed transfers do not resolve these questions' in research and '**£116m** for Elliot Anderson' in research)
ck('nonevents_moscow_measles_only_bounded_absence','not a CBS report naming a qualifying senior Trump official actually visiting Moscow' in research and 'bounded non-discovery, not proof of absence elsewhere' in research and 'not a completed first Middle East visit' in research)
ck('official_settlement_lessons_preserved','literal-key Brier is **−.409025**' in lessons and 'do not infer a general case normalization rule' in lessons and 'literal **+.96951875**' not in lessons and 'literal Brier **+.96951875**' in lessons and 'display-rounding difference, not missing settlement probability' in lessons and 'Sprint and main qualifying must be distinguished promptly' in lessons)
ck('strict_cutoff_zero_search_and_agents',disc['evidence_cutoff']==DAY and disc['api_search_units']==0 and disc['external_quota_attempts']==0 and disc['delegates_used']==0 and disc['directories']['2026-08-23']['records']==2112 and disc['directories']['2026-08-23']['before_today']==374 and disc['directories']['2026-08-23']['published_today']==1632 and disc['directories']['2026-08-23']['future_excluded']==106 
[...truncated]