"""Build Aug17 actual-call ledger from immutable export and market; no APIs."""
from pathlib import Path
import json,hashlib,sys
from decimal import Decimal
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-17'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==131 and len(v['resolved_rows'])==121
exb=(w/f'predictions/{DAY}.json').read_bytes();exp=json.loads(exb)
exmap={str(x['question_id']):x['outcomes'] for x in exp}
order=['160265','372528','418046']
expected={
'160265':{'Al Hilal':.075,'Newcastle United':.055,'Arsenal':.035,'Fenerbahçe':.020,'Manchester United':.020},
'372528':{'Alexander Zverev':.290,'Taylor Fritz':.135,'Daniil Medvedev':.125,'Rafael Jodar':.090,'Felix Auger-Aliassime':.065},
'418046':{'Brandon Nakashima':.315,'Andrey Rublev':.135,'Taylor Fritz':.065,'Alexander Zverev':.055,'Nuno Borges':.030},
}
assert len(exp)==len(exmap)==len(order)==3 and exmap==expected
assert [str(x['question_id']) for x in exp]==order
retained=['970733','246629','984539','720221','844962','845687','260735','855662','48050']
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
'855662':"As of August 20, 2026, which tournament will Carlos Alcaraz have confirmed as his planned return from his wrist injury?",
'48050':'Which humanoid robot will win the opening-day 100-metre race at the 2026 World Humanoid Robot Games in Beijing?',
}
assert set(order+retained)==set(expected_titles) and len(order+retained)==12
for q,t in expected_titles.items():
 assert q in a and a[q]['title']==t and a[q]['is_resolved']=='False' and a[q]['ground_truth']==''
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
assert all(v['forecasts'][q]==expected[q] for q in order)
assert all(v['forecasts'][q]==expected_retained[q] for q in retained)
assert not set(order)&set(retained)
for q in order:assert v['sources'][q]==f'predictions/{DAY}.json'
for q in retained:assert v['sources'][q]!=f'predictions/{DAY}.json'
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
assert hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()=='115c045bf66f5ca7141e97330072ff6b3c9cccf0303e752706b879e24a32bc6b'
assert pre['simulation_date']=='2026-08-16' and pre['control_status'].startswith('Actual close verified after the clock')
opening={str(x['qid']):x['forecast'] for x in pre['opening_records']}
assert set(opening)==set(a)
for q in order:opening[q]=exmap[q]
assert opening==v['forecasts']
assert set(exmap).isdisjoint(pre['incoming_settlement_forecasts'])
state=json.loads((m/'daily_review_state.json').read_text())
assert state['current_simulation_date']==DAY
assert state['days'][DAY]['clock_advanced_for_today_close'] is False
assert state['days'][DAY]['deliberate_clock_advances_today']==0
assert (m/f'DAILY_{DAY}.md').exists() and (m/'local_discovery_2026-08-17.json').exists()
accepted=[{'call_index':i,'qid':q,'title_at_submission':a[q]['title'],'outcomes':exmap[q],'accepted':True,'current_export_version':True,'research_source':'parent_current_search' if q=='160265' else 'completed_read_only_delegate_final_report'} for i,q in enumerate(order,1)]
led={
 'simulation_date':DAY,'evidence_cutoff':DAY,'status':'research_completed_pending_closing_audit','parent_only_submission':True,
 'scope':'12 active qids under direct/agent research plus a supplemental local-only Nord Stream arrest discovery check; not a fresh review of all 131 active questions.',
 'opening_record':f'memory/post_transition_{DAY}.json','frozen_opening_baseline':f'memory/pre_transition_{DAY}.json',
 'incoming_settlements_excluded':['163032','292136','565579'],
 'parent_search_calls':8,'parent_search_qids':['160265','970733','984539','720221','845687','246629','844962','48050'],
 'delegate_final_reports':{'tennis':{'task_id':'aaf5b33f8058d76fa','status':'final_report_received_and_assessed','search_calls':7,'qids':['260735','372528','418046','855662'],'forecast_clock_file_calls':0,'final_partial_counter':1}},
 'search_budget_at_open':15,'final_observed_searches_remaining':0,'search_budget_units_consumed_today':15,'unreconciled_accounting_units':0,
 'search_accounting':'15 opening - 8 parent - 7 completed tennis delegate = 0. The final parent humanoid query returned 0. Interleaved partial counters never used as sequential parent counts.',
 'local_discovery':{'file':'memory/local_discovery_2026-08-17.json','records_seen':4089,'api_search_units':0,'nord_stream_verdict':'Only false-positive Admiral Kuznetsov aircraft-carrier discussion; no qualifying suspect arrest. No absence conclusion from zero hits.'},
 'accepted_call_count':3,'unique_question_count':3,'accepted_calls':accepted,'reviewed_unchanged':retained,'targeted_review_count':12,'supplemental_local_review':['903565'],
 'deferred_no_new_evidence':sorted(set(a)-set(order)-set(retained)-{'903565'}),
 'current_export':{'path':f'predictions/{DAY}.json','records':len(exp),'unique_qids':len(exmap),'sha256':hashlib.sha256(exb).hexdigest()},
 'research_notebook':f'memory/RESEARCH_{DAY}.md','closing_journal':f'memory/DAILY_{DAY}.md',
 'no_delegated_api':'Completed tennis delegate used seven searches only; no forecast, clock, file or new-agent calls.',
 'clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0,'opening_clock_executions':1,
}
assert led['status']=='research_completed_pending_closing_audit'
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'ledger_documented_not_yet_audited','active':len(a),'covered':len(v['forecasts']),'accepted_calls':3,'unique_updates':3,'retained':len(retained),'targeted_review':12,'supplemental_local_review':['903565'],'export_sha256':led['current_export']['sha256'],'searches_remaining':0,'clock_advanced_for_today_close':False},indent=2))
