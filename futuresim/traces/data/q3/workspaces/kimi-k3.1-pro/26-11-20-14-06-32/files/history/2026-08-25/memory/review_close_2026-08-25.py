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
ck('next_metada
[...truncated]