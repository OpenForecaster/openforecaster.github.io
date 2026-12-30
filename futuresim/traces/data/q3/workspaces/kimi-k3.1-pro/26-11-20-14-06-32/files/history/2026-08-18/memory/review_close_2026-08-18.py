"""Strict Aug18 close audit; no search, forecast, or clock API.
Baseline is frozen only after every substantive check passes.
"""
from pathlib import Path
from decimal import Decimal
import sys,json,math,hashlib
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-18';PREV='2026-08-17';TARGET='2026-08-19'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
prior=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
state=json.loads((m/'daily_review_state.json').read_text())
journal=(m/f'DAILY_{DAY}.md').read_text();research=(m/f'RESEARCH_{DAY}.md').read_text()
exb=(w/f'predictions/{DAY}.json').read_bytes();exp=json.loads(exb)
xsha=hashlib.sha256(exb).hexdigest();exmap={str(x['question_id']):x['outcomes'] for x in exp}
order=['372528','764491']
expected={
 '372528':{'Alexander Zverev':.3,'Taylor Fritz':.145,'Brandon Nakashima':.115,'Rafael Jodar':.095,'Alex de Minaur':.095},
 '764491':{'Aisha Wahab':.75,'Melissa Hernandez':.25},
}
expected_titles={
 '372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
 '764491':"Who will win the 2026 special election for California's 14th congressional district?",
 '260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
 '48050':'Which humanoid robot will win the opening-day 100-metre race at the 2026 World Humanoid Robot Games in Beijing?',
 '608158':"Who will win the women's singles title at the 2026 US Open?",
 '770763':'Which club will sign Ezri Konsa from Aston Villa during the 2026 summer transfer window?',
 '772246':'If Novak Djokovic and Aryna Sabalenka play mixed doubles together at the 2026 US Open, which pair, if any, will eliminate them?',
 '846721':"Who will be exercising the duties of governor of Mexico's Sinaloa state on August 21, 2026?",
 '855662':'As of August 20, 2026, which tournament will Carlos Alcaraz have confirmed as his planned return from his wrist injury?',
 '891014':"Who will win the men's singles title at the 2026 US Open?",
 '903565':"Which Ukrainian suspect, if any, will be arrested in August 2026 in connection with Germany's investigation into the Nord Stream pipeline bombings?",
 '916964':'Which armed group will the United States explicitly identify as an Iranian proxy in an August 2026 designation update?',
}
retained={
 '260735':{'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08},
 '48050':{'Unitree H1':.37,'Tien Kung Ultra':.25,'Lightning (Robotics D1)':.16,'MirrorMe Bolt':.1,'Booster T1':.02},
 '608158':{'Aryna Sabalenka':.34,'Elena Rybakina':.18,'Mirra Andreeva':.14,'Coco Gauff':.12,'Iga Swiatek':.1},
 '770763':{'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075},
 '772246':{'Errani and Vavassori':.025,'Swiatek and Ruud':.025,'Rybakina and Fritz':.015,'Andreeva and Medvedev':.005,'Navarro and Sinner':.005},
 '846721':{'Yeraldine Bonilla Valverde':.94,'Rubén Rocha Moya':.05},
 '855662':{'US Open':.77,'Cincinnati Open':.005,'Winston-Salem Open':.06,'National Bank Open (Montreal)':.005,'Laver Cup':.025},
 '891014':{'Jannik Sinner':.43,'Carlos Alcaraz':.21,'Alexander Zverev':.12,'Ben Shelton':.07,'Novak Djokovic':.06},
 '903565':{'None':.98},
 '916964':{'Kata’ib Hezbollah':.12,'Asa’ib Ahl al-Haq':.1,'Harakat al-Nujaba':.08,'Kata’ib Sayyid al-Shuhada':.07,'Ansar Allah (Houthis)':.03},
}
new=set(opening['forecast_exclusions']);expected_new={'160265','246629','418046','720221','844962','845687','970733','984539'}
checks={}
def ck(n,x):checks[n]=bool(x)
ck('current_market_dimensions_coverage_and_no_errors',len(v['rows'])==252 and len(a)==len(v['forecasts'])==123 and len(resolved)==129 and not v['errors'] and set(a)==set(v['forecasts']))
ck('literal_market_boolean_mapping',all(r['is_resolved']=='False' and r['ground_truth']=='' for r in a.values()) and all(r['is_resolved']=='True' for r in resolved.values()))
ck('eight_new_settlements_exact_excluded',new==expected_new and new<=set(resolved) and new.isdisjoint(a) and new.isdisjoint(exmap))
ck('authorized_previous_close_and_baseline_integrity',opening['closing_audit_timing']=='BEFORE the Aug17 closing clock call' and opening['premature_clock_event'] is False and hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()=='73c8e4c0730a5f5e8996f313c849d610f35154f39ac2c6bd532dccf09e1b880f')
prior_audit=json.loads((m/f'final_audit_{PREV}.json').read_text())
ck('aug17_prior_forecast_overlay_immutable',pre['forecast_overlay_audit_sha256']==hashlib.sha256((m/'final_audit_2026-08-17.json').read_bytes()).hexdigest() and prior_audit['status']=='passed' and prior_audit['clock_advanced'] is False)
ck('current_export_exact_two_unique_call_order',len(exp)==len(exmap)==2 and [str(x['question_id']) for x in exp]==order and exmap==expected)
ck('every_export_record_active_title_now',all(q in a and a[q]['is_resolved']=='False' for q in exmap) and all(a[q]['title']==expected_titles[q] for q in exmap))
ck('twelve_review_scope_titles_active',set(expected_titles)==set(expected)|set(retained) and len(expected_titles)==12 and all(a[q]['title']==t for q,t in expected_titles.items()))
ck('updates_from_today_and_retained_not_refetched',all(v['sources'][q]==f'predictions/{DAY}.json' for q in expected) and all(v['sources'][q]!=f'predictions/{DAY}.json' for q in retained))
ck('retained_distributions_not_self_comparing',all(v['forecasts'][q]==p for q,p in retained.items()))
replay={str(x['qid']):x['forecast'] for x in pre['opening_records']};replay.update(exmap)
replayed_active={q:p for q,p in replay.items() if q in a}
ck('all_123_replayed_from_frozen_close_two_patches_and_eight_settlement_exclusions',len(pre['opening_records'])==131 and set(replay)==set(a)|new and replayed_active==v['forecasts'] and len(pre['resolved_baseline'])==121)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'};badshape=[];badnum=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if not isinstance(p,dict) or any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnum.append(q)
 if not isinstance(p,dict) or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:badnone.append(q)
ck('all_123_outcome_shapes_nums_and_sums_valid',not badshape and not badnum and not badsum)
ck('none_is_explicit_and_no_fake_stay',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'] and all(k.lower()!='stay' for p in v['forecasts'].values() for k in p))
settle=json.loads((m/f'settlement_reconciliation_{DAY}.json').read_text())
ck('mens_actual_medvedev_elimination_removed','Daniil Medvedev' not in expected['372528'] and expected['372528']['Brandon Nakashima']==.115 and resolved['418046']['ground_truth']=='Brandon Nakashima' and any(x['qid']=='418046' and x['truth']=='Brandon Nakashima' for x in settle['newly_resolved']) and 'brandon nakashima as medvedev' in research.lower())
ck('men_key_r16_results_and_field_preserved',all(s in research for s in ['7–6(4), 7–6(6)','7–5, 7–6(3)','6–2, 6–1']) and 'Cobolli, Musetti and Auger-Aliassime' in research and 'No R3 Fritz result is asserted' in research and sum(Decimal(str(x)) for x in expected['372528'].values())==Decimal('.750'))
ck('future_aug19_article_explicitly_excluded','date_publish `2026-08-19`' in research and 'explicitly excluded' in research and 'No R3 Fritz result is asserted' in research)
ck('womens_not_assigned_future_results',retained['260735']['Aryna Sabalenka']==.33 and 'no valid new completed R3 result for Sabalenka, Gauff or Andreeva' in research)
ck('california_open_race_not_premature_result',expected['764491']['Aisha Wahab']==.75 and 'Neither source announces or projects a winner' in research and '$3.7m' in research and 'just under $400,000' in research)
ck('humanoid_claim_not_race_winner','manufacturer claim' in research and 'not official race finishes' in journal and retained['48050']['Unitree H1']==.37)
ck('transfers_not_official_signatures','Konsa links/rejected bid and Savinho verbal/club-level reports are not official transfers' in journal and retained['770763']=={'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075} and v['forecasts']['225772']=={'Tottenham Hotspur':.86,'Arsenal':.01})
ck('bounded_local_check_not_absence_proof','no current corpus finding establishes a new governor of sinaloa, an alcaraz personal return confirmation' in journal.lower() and 'This is not proof of nonexistence' in research and 'Explicit `None` in the criteria remains permitted' in research)
ck('date_cap_and_no_web',research.startswith('# August 18, 2026') and 'Official evidence cutoff: 2026-08-18' in research and 'Native web access is disabled' in research)
ck('no_completed_delegate_used_or_partial_research_overclaim','No partial transcript' in research and 'No completed delegate final report was used' in research and 'No partial execution output was used as evidence' in journal)
ck('search_exhaustion_correctly_recorded',all(s in research for s in ['global 3,000-search quota','Parent successful searches today: **0**','Failed searches do not count as positive evidence']))
ck('targeted_scope_not_complete_market_overclaim','12 targeted active qids' in research and 'not a fresh comprehensive review of all 123' in research and 'This is not a fresh researc
[...truncated]