"""Strict Aug17 close audit. No forecast/search/clock API is called here.
Freeze Aug18 opening only if all checks pass. A clock may subsequently be issued
once, alone, only while daily_review_state explicitly authorizes that one call.
"""
from pathlib import Path
import json,math,hashlib,sys
from decimal import Decimal
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-17';TARGET='2026-08-18';PREV='2026-08-16'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text()) if (m/f'accepted_calls_{PREV}.json').exists() else None
state=json.loads((m/'daily_review_state.json').read_text())
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
exb=(w/'predictions'/f'{DAY}.json').read_bytes();exp=json.loads(exb);xsha=hashlib.sha256(exb).hexdigest()
exmap={str(x['question_id']):x['outcomes'] for x in exp};calls=led['accepted_calls']
latest={x['qid']:x['outcomes'] for x in calls};retained=set(led['reviewed_unchanged'])
order=['160265','372528','418046']
expected={
'160265':{'Al Hilal':.075,'Newcastle United':.055,'Arsenal':.035,'Fenerbahçe':.020,'Manchester United':.020},
'372528':{'Alexander Zverev':.290,'Taylor Fritz':.135,'Daniil Medvedev':.125,'Rafael Jodar':.090,'Felix Auger-Aliassime':.065},
'418046':{'Brandon Nakashima':.315,'Andrey Rublev':.135,'Taylor Fritz':.065,'Alexander Zverev':.055,'Nuno Borges':.030},
}
expected_retained={
'970733':{'Heidi Overton':.365,'Stephen Ferrara':.24,'Jeffrey Vacirca':.2,'Ned Sharpless':.04,'John Crowley':.035},
'246629':{'Bahrain':.17,'United Arab Emirates':.17,'Kuwait':.11,'Saudi Arabia':.055,'Qatar':.02},
'984539':{'Shifa International Hospital':.625,'Pakistan Institute of Medical Sciences':.165,'Al-Shifa Trust Eye Hospital':.065},
'720221':{'Ryan Elijah':.74,'Cory Mills':.215,'Sarah Ulrich':.025,'Michael Johnson':.02},
'844962':{'Dmytro Kuleba':.955,'Ruslan Stefanchuk':.01,'Volodymyr Zelenskyy':.0075,'Petro Poroshenko':.005,'Yulia Tymoshenko':.0025},
'845687':{'Alex Vindman':.77,'Angie Nixon':.23},
'260735':{'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08},
'855662':{'US Open':.77,'Cincinnati Open':.005,'Winston-Salem Open':.06,'National Bank Open (Montreal)':.005,'Laver Cup':.025},
'48050':{'Unitree H1':.37,'Tien Kung Ultra':.25,'Lightning (Robotics D1)':.16,'MirrorMe Bolt':.1,'Booster T1':.02},
}
expected_titles={
'160265':'Which club will Ollie Watkins join during the 2026 summer transfer window?',
'372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
'418046':"If Daniil Medvedev loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'970733':'Who will President Donald Trump nominate in 2026 to succeed Marty Makary as FDA commissioner?',
'246629':'Which Gulf country will announce an indefinite trade embargo against Iran by August 20, 2026?',
'984539':'To which hospital will Pakistan’s Supreme Court order Imran Khan transferred for medical care in August 2026?',
'720221':'Who will win the 2026 Republican U.S. House primary featuring Florida incumbent Cory Mills?',
'844962':'Who will be the first major Ukrainian political figure to publicly call for wartime elections following Russia’s 2022 full-scale invasion?',
'845687':"Who will win Florida's 2026 Democratic primary for the U.S. Senate special election?",
'260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
'855662':'As of August 20, 2026, which tournament will Carlos Alcaraz have confirmed as his planned return from his wrist injury?',
'48050':'Which humanoid robot will win the opening-day 100-metre race at the 2026 World Humanoid Robot Games in Beijing?',
}
checks={}
def ck(n,x): checks[n]=bool(x)
incoming=set(opening['newly_resolved']);expected_incoming={'163032','292136','565579'}
ck('current_market_dimensions_and_coverage',len(v['rows'])==252 and len(a)==len(v['forecasts'])==131 and len(resolved)==121 and not v['errors'] and set(a)==set(v['forecasts']))
ck('literal_boolean_active_and_resolved',all(r['is_resolved']=='False' for r in a.values()) and all(r['is_resolved']=='True' for r in resolved.values()))
ck('incoming_three_settlements_excluded',incoming==expected_incoming and incoming<=set(resolved) and incoming.isdisjoint(a) and incoming.isdisjoint(exmap))
ck('current_market_matches_frozen_recovery',hashlib.sha256((w/'market.csv').read_bytes()).hexdigest()=='89b53743c1868b3862e79ee11cc7b546fbe1974e08f2a6045ada964c1fc967ce' and pre['market_sha256_at_recovery']=='89b53743c1868b3862e79ee11cc7b546fbe1974e08f2a6045ada964c1fc967ce')
ck('prior_recovery_integrity_and_timing_not_falsified',hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()=='115c045bf66f5ca7141e97330072ff6b3c9cccf0303e752706b879e24a32bc6b' and pre['clock_advanced_before_recovery_audit'] is True and pre['control_status'].startswith('Actual close verified after the clock') and opening['closing_audit_timing']=='after actual clock; recovery only' and opening['premature_clock_event'] is True)
ck('immutable_aug16_export_exactly_two_updates_unchanged',hashlib.sha256((w/'predictions/2026-08-16.json').read_bytes()).hexdigest()=='aac7152c6e079704741fed6e3a4219c85c01ec34a61d0e43371d68efad2eb00b' and len(json.loads((w/'predictions/2026-08-16.json').read_text()))==2)
ck('research_completed_with_final_agent_report',led['status']=='research_completed_pending_closing_audit' and led['parent_only_submission'] is True and led['delegate_final_reports']['tennis']['status']=='final_report_received_and_assessed' and (m/f'RESEARCH_{DAY}.md').exists())
ck('exact_three_accepted_patches',len(calls)==led['accepted_call_count']==led['unique_question_count']==3 and [x['call_index'] for x in calls]==[1,2,3] and [x['qid'] for x in calls]==order and all(x['accepted'] and x['current_export_version'] for x in calls))
ck('immutable_current_export_exact_latest_unique_order',len(exp)==len(exmap)==len(latest)==3 and [str(x['question_id']) for x in exp]==order and exmap==expected==latest)
ck('immutable_export_hash_matches_journal_and_ledger',xsha=='4e57447d3b7ade7db98875a7cc53850687442d0601f679e083321ef99a6bb2b7' and xsha==led['current_export']['sha256'] and xsha in journal)
ck('all_updates_have_today_sources',all(v['sources'][q]==f'predictions/{DAY}.json' for q in order))
ck('retained_records_are_current_inherited_not_resubmitted',set(expected_retained)==retained and all(q in v['sources'] and v['sources'][q]!=f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in expected_retained.items()))
ck('exact_twelve_target_titles_active_and_unresolved',set(expected_titles)==latest.keys()|retained and len(expected_titles)==12 and all(a[q]['title']==t and a[q]['is_resolved']=='False' and a[q]['ground_truth']=='' for q,t in expected_titles.items()))
ck('no_self_comparative_retained_check',all(v['forecasts'][q]==p for q,p in expected_retained.items()) and 'expected_retained={' in (m/f'build_review_{DAY}.py').read_text() and 'v[\'forecasts\'][q]==expected.get(q,v[\'forecasts\'][q])' not in (m/f'build_review_{DAY}.py').read_text())
replay={str(x['qid']):x['forecast'] for x in pre['opening_records']}
replay.update(exmap)
ck('full_overlay_replays_actual_opening_and_only_three_updates',len(pre['opening_records'])==131 and set(replay)==set(a) and replay==v['forecasts'] and 'actual_close_records' in pre and len(pre['actual_close_records'])==134 and len(pre['resolved_baseline'])==121)
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
bad=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):bad.append(q)
 if not isinstance(p,dict) or any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if not isinstance(p,dict) or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if isinstance(p,dict) and 'None' in p and 'None' not in a[q]['resolution_criteria']:badnone.append(q)
ck('all_outcome_names_probabilities_and_sums_valid',not bad and not badnums and not badsum)
ck('literal_none_only_explicit_criterion',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'])
ck('watkins_terms_not_completed_transfer',sum(Decimal(str(x)) for x in latest['160265'].values())==Decimal('.205') and latest['160265']['Al Hilal']==.075 and 'personal terms agreed' in research and 'Villa has not accepted a deal' in research and 'stay' not in {k.lower() for k in latest['160265']})
ck('court_request_is_not_hospital_order',retained>={'984539'} and 'party request ≠ court order' in research and 'Tuesday hearing' in research and v['forecasts']['984539']['Shifa International Hospital']==.625)
ck('one_poll_repetition_not_new_result',retained>={'720221'} and 'same** Aug14–15, n=929 poll' in research and 'Tuesday primary not completed' in research and v['forecasts']['720221']['Ryan Elijah']==.74)
ck('kuleba_real_wartime_call_and_residual_mass',retained>={'844962'} and v['forecasts']['844962']==expected_retained['844962'] and sum(Decimal(str(x)) for x in expected_retained['844962'].values())==Decimal('.980') and 'should not wait' in journal and 'postwar-only call' in (m/f'DAILY_{PREV}.md').read_text())
ck('embargo_not_blockade_or_condemnation',retained>={'246629'} and 'indefinite general
[...truncated]