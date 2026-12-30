"""Read-only forecast/market audit for the Aug 10 -> Aug 11 transition.

Writes only memory/audit and baseline artifacts. Never edits market.csv or any
predictions export. Does NOT invoke submit_forecasts or next_day. A green result
allows a separate parent-session clock call only after this baseline is frozen.
"""
from pathlib import Path
import sys, csv, json, hashlib, math, re
from decimal import Decimal

m=Path(__file__).resolve().parent
w=m.parent
sys.path.insert(0,str(w))
from forecast_utils import validate_current_market

DAY='2026-08-10'
TARGET='2026-08-11'
v=validate_current_market(str(w),DAY)
with (w/'market.csv').open() as f:
    rows=list(csv.DictReader(f))
active={str(r['qid']):r for r in rows if r['is_resolved']=='False'}
resolved={str(r['qid']):r for r in rows if r['is_resolved']=='True'}
lp=m/'accepted_calls_2026-08-10.json'
led=json.loads(lp.read_text())
xp=w/'predictions/2026-08-10.json'
exp=json.loads(xp.read_text())
xsha=hashlib.sha256(xp.read_bytes()).hexdigest()
latest={x['qid']:x['outcomes'] for x in led['accepted_calls']}
j=(m/'DAILY_2026-08-10.md').read_text()
research=(m/'RESEARCH_2026-08-10.md').read_text()
statepath=m/'daily_review_state.json'
state=json.loads(statepath.read_text())
opening=json.loads((m/'post_transition_2026-08-10.json').read_text())
previous=json.loads((m/'accepted_calls_2026-08-09.json').read_text())

checks={}
def ck(label,value):
    checks[label]=bool(value)

ck('validator_no_errors',not v['errors'])
ck('market_dimensions_252_157_95',len(rows)==252 and len(active)==157 and len(resolved)==95)
ck('all_157_active_covered',len(v['forecasts'])==157 and set(v['forecasts'])==set(active))
ck('all_11_accepted_calls_indexed',len(led['accepted_calls'])==11 and [x['call_index'] for x in led['accepted_calls']]==list(range(1,12)))
ck('ten_distinct_accepted_qids',len(latest)==len(led['unique_accepted_qids'])==len(set(led['unique_accepted_qids']))==10)
ck('superseded_miami_call_one_recorded',led['superseded_same_day_call_indices']==[1] and [x for x in led['accepted_calls'] if x['qid']=='754377'][0]['outcomes']['Phase One']==.8)
ck('latest_miami_0985',latest['754377']['Phase One']==.985 and v['forecasts']['754377']==latest['754377'])
ck('export_ten_unique_exact_latest',len(exp)==len({str(x['question_id']) for x in exp})==10 and {str(x['question_id']):x['outcomes'] for x in exp}==latest)
ck('export_hash_matches_ledger',xsha==led['current_export']['sha256']=='71252e73def18b68dde95e6593c27377c66ae0ce4f3828590f60e267fec0101c')
ck('overlay_uses_current_export',all(v['forecasts'][str(x['question_id'])]==x['outcomes'] and v['sources'][str(x['question_id'])]==f'predictions/{DAY}.json' for x in exp))
ck('accepted_calls_only_active_questions',all(q in active for q in latest))
ck('new_settled_Colombia_excluded','112235' in resolved and resolved['112235']['ground_truth']=='Colombia' and '112235' not in latest and '112235' not in {str(x['question_id']) for x in exp})
ck('MotoGP_settled_excluded','259947' in resolved and resolved['259947']['ground_truth']=='Raul Fernandez' and '259947' not in latest)
ck('review_partition_10_22_0_32',len(led['unchanged_after_targeted_review'])==22 and len(set(latest)|set(led['unchanged_after_targeted_review']))==32 and not set(latest)&set(led['unchanged_after_targeted_review']) and set(latest)|set(led['unchanged_after_targeted_review'])<=set(active) and led['targeted_review_partition']=={'updated':10,'reviewed_unchanged':22,'deferred':0,'total':32})

forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[]; badnums=[]; badsum=[]; badnone=[]
for q,p in v['forecasts'].items():
    if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):
        badshape.append(q)
    if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):
        badnums.append(q)
    total=sum(Decimal(str(x)) for x in p.values())
    if total<=0 or total>1:
        badsum.append((q,str(total)))
    if 'None' in p and not re.search(r'[“\"]None[”\"]',active[q]['resolution_criteria'],re.I):
        badnone.append(q)
ck('all_outcomes_1_to_5_nonplaceholder',not badshape)
ck('all_probabilities_finite_nonnegative',not badnums)
ck('written_decimal_totals_positive_at_most_one',not badsum)
ck('None_only_explicitly_allowed',not badnone and all('None' in v['forecasts'][q] and 'None' in active[q]['resolution_criteria'] for q in ['903565','712131','880660','889545']))

ck('WAFCON_champion_exact_survivors',v['forecasts']['616886']=={'Morocco':.41,'Algeria':.33,'Cameroon':.17,'Malawi':.09})
ck('WAFCON_only_four_cross_side_pairs',v['forecasts']['628038']=={'Algeria, Morocco':.45,'Malawi, Morocco':.20,'Algeria, Cameroon':.24,'Cameroon, Malawi':.11} and all(x==', '.join(sorted(x.split(', '))) for x in v['forecasts']['628038']))
ck('WAFCON_semis_still_future_in_notes','Both semifinals are future Aug 12' in research and 'quarterfinal results' in research)
ck('Miami_no_return_leg_and_nonzero_knockouts','not an aggregate first leg' in research and all(v['forecasts']['754377'][x] > 0 for x in ['Quarterfinals','Semifinals','Final']))
ck('MLS_exact_two_valid_candidates_and_total_one',v['forecasts']['541001']=={'Nashville SC':.73,'Inter Miami CF':.27})
ck('MLS_verified_complete_table_arithmetic','maximum of 36' in research and 'maximum of 35' in research and 'after all matches dated August 19, 2026' in active['541001']['resolution_criteria'])
ck('MLS_no_false_draw_clinch','draw would not alone clinch' in j.lower())
ck('Oman_mainland_probable_not_claimed_complete',v['forecasts']['604201']['Oman']==.91 and 'Main landfall is NOT yet confirmed' in j and 'mainland' in active['604201']['title'] and 'August 13' in active['604201']['title'])
ck('Ferran_only_material_named_field',v['forecasts']['918938']['Paris Saint-Germain']==.84 and 'Ferran Torres' in active['918938']['title'] and 'confirmed as completed' in active['918938']['resolution_criteria'])
ck('correct_transfer_player_identities',all(x in active[q]['title'] for q,x in [('770763','Konsa'),('767460','Marmoush'),('974146','Fabinho'),('459381','Spence'),('248237','Baleba')]))
ck('Fabinho_includes_new_Trabzonspor',v['forecasts']['974146']['Trabzonspor']==.075 and 'Palmeiras' not in v['forecasts']['974146'])
ck('Baleba_injury_not_treated_final_elimination',v['forecasts']['248237']['Manchester United']==.06)
ck('Cincinnati_not_mislabelled_Toronto',all(x in active[q]['title'] for q,x in [('260735','Cincinnati'),('277746','Cincinnati'),('418046','Cincinnati'),('372528','Cincinnati')]) and 'Canadian Open' in active['229258']['title'])
ck('withdrawn_Cincinnati_players_absent',not {'Jannik Sinner','Carlos Alcaraz','Jasmine Paolini','Karolina Muchova'} & (set(v['forecasts']['260735'])|set(v['forecasts']['372528'])))
ck('Alcaraz_US_event_not_self_contradictory',v['forecasts']['855662']['US Open']==.56)
ck('withdrawn_swimmers_absent',not {'Summer McIntosh','Claire Weinstein'} & set(v['forecasts']['985937']))
ck('shield_and_host_fields_match',v['forecasts']['279786']=={'Arsenal':.435,'Manchester City':.565} and v['forecasts']['311120']['United States']==.5 and v['forecasts']['311120']['Turkey']==.31)
ck('Shakhtar_Gtech_remaining_first_agreement',v['forecasts']['517488']['Gtech Community Stadium']==.6 and 'first such agreement announced by August 31, 2026' in active['517488']['resolution_criteria'])

ck('Alabama_runoff_advance_not_resolution',all(x in active['49405']['resolution_criteria'].lower() for x in ['august 11, 2026','secured the nomination','runoff does not count']))
ck('nuclear_literal_Aug13_and_whole_fleet',all(x in active['772343']['title'] for x in ['between August 1 and August 13','complete drought-related shutdown']) and 'entire operating nuclear fleet' in active['772343']['resolution_criteria'])
ck('nuclear_announcement_not_assumed',v['forecasts']['772343']['Romania']==.28 and v['forecasts']['772343']['Hungary']==.08 and 'no qualifying whole-operating-fleet shutdown announcement' in j)
ck('Shakhtar_date_exceeds_metadata','August 31, 2026' in active['517488']['resolution_criteria'] and active['517488']['resolution_date']=='2026-08-11')
ck('Ferran_summer_window_not_Aug11','2026 summer transfer window' in active['918938']['title'] and active['918938']['resolution_date']=='2026-08-11')
ck('MLS_date_exceeds_metadata','August 19, 2026' in active['541001']['title'] and active['541001']['resolution_date']=='2026-08-15')
ck('literal_cutoffs_recorded',led['literal_cutoff_corrections']['541001'].endswith('not metadata Aug 15.') and 'Metadata dates are also not literal resolution dates' in j)

deleg=led['subagent_search_accounting']
ck('delegate_report_sum_70',sum(value for key,value in deleg.items() if key!='total_delegates')==deleg['total_delegates']==70)
ck('main_transcript_requests_recorded_3',led['main_search_calls']==3)
ck('direct_budget_counter_delta_74',led['search_budget_at_open']==472 and led['final_searches_remaining_to_date']==398 and led['search_budget_at_open']-led['final_searches_remaining_to_date']==led['search_budget_units_consumed_today']==74)
ck('one_budget_gap_explicitly_disclosed',led['annotated_request_total']==73 and led['unreconciled_accounting_units']==1 and led['search_budget_units_consumed_today']-led['annotated_request_total']==1 and 'unreconciled accounting unit' in j)
ck('no_delegated_forecast_clock_or_file_API',led['no_delegated_api'].startswith('All three agents were read-only') and led['clock_advanced_this_session'] is False and led['deliberate_clock_advances_this_session']==0)
ck('opening_flags_historical_not_current_zero','opening-only' in opening['snapshot_scope'] and opening['no_forecast_calls_since_transition'] is True and opening['no_second_clock_call'] is True)
ck('one_prior_deliberate_clock_call_only',previou
[...truncated]