"""Build Aug15 research/accepted-call ledger from immutable actual export; no API calls."""
from pathlib import Path
import json,hashlib,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-15'
v=validate_current_market(str(w),DAY)
assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']}
assert len(v['rows'])==252 and len(a)==137 and len(v['resolved_rows'])==115 and len(v['forecasts'])==137
expath=w/'predictions'/f'{DAY}.json';xb=expath.read_bytes();exp=json.loads(xb)
exmap={str(x['question_id']):x['outcomes'] for x in exp}
order=['720221','163032','969395','372528','418046','225772','876325','222955']
assert len(exp)==len(exmap)==len(order)==8
expected={
'720221':{'Ryan Elijah':.740,'Cory Mills':.215,'Sarah Ulrich':.025,'Michael Johnson':.020},
'163032':{'Patrick Vieira':.860,'Habib Beye':.070,'Omar Daf':.045,'Aliou Cissé':.015,'Souleymane Diallo':.005},
'969395':{'Scottie Scheffler':.560,'Sungjae Im':.160,'Sam Burns':.145,'Jake Knapp':.050,'Tommy Fleetwood':.045},
'372528':{'Alexander Zverev':.245,'Ben Shelton':.140,'Taylor Fritz':.120,'Rafael Jodar':.085,'Felix Auger-Aliassime':.055},
'418046':{'Marco Trungelliti':.185,'Taylor Fritz':.130,'Ben Shelton':.125,'Rafael Jodar':.075,'Alexander Zverev':.075},
'225772':{'Tottenham Hotspur':.860,'Arsenal':.010},
'876325':{'Manchester City':.230,'Real Madrid':.030,'Paris Saint-Germain':.020,'Bayern Munich':.005},
'222955':{'Manchester City':.780,'Arsenal':.040,'Liverpool':.025,'Real Madrid':.020,'Paris Saint-Germain':.010},
}
assert exmap==expected,(exmap,expected)
assert [str(x['question_id']) for x in exp]==order
accepted=[{'call_index':n,'qid':q,'title_at_submission':a[q]['title'],'outcomes':exmap[q],
           'accepted':True,'current_export_version':True,
           'research_source':'parent_current_search' if n<=2 else 'completed_read_only_delegate_final_report'}
          for n,q in enumerate(order,1)]
retained=['845687','970733','565579','984539','279786','616886','260735','770763']
assert not set(retained)&set(exmap)
pre=json.loads((m/'pre_transition_2026-08-15.json').read_text())
incoming=set(json.loads((m/f'post_transition_{DAY}.json').read_text())['newly_resolved'])
opening={x['qid']:x['forecast'] for x in pre['opening_records'] if x['qid'] not in incoming}
assert incoming=={'113668','277746','40115','541001','764544','777991','985937'}
assert set(opening)==set(a)
for q,p in opening.items():
    if q in exmap: opening[q]=exmap[q]
assert opening==v['forecasts'] and set(opening)==set(v['forecasts'])
assert all(v['sources'][q]==f'predictions/{DAY}.json' for q in exmap)
assert all(v['sources'][q]!=f'predictions/{DAY}.json' for q in retained)
assert all(q in a and str(a[q]['is_resolved']).lower()=='false' for q in order+retained)
state=json.loads((m/'daily_review_state.json').read_text())
assert state['current_simulation_date']==DAY
assert state['days'][DAY]['clock_advanced_for_today_close'] is False
assert state['days'][DAY]['deliberate_clock_advances_today']==0
research=m/f'RESEARCH_{DAY}.md'
assert research.exists()
led={
 'simulation_date':DAY,'evidence_cutoff':DAY,'status':'research_completed_pending_closing_audit',
 'parent_only_submission':True,
 'scope':'Bounded fresh review of 16 active qids; not fresh research on all 137 active questions.',
 'opening_record':f'memory/post_transition_{DAY}.json',
 'frozen_opening_baseline':f'memory/pre_transition_{DAY}.json',
 'incoming_settlements_excluded':sorted(incoming),
 'parent_search_calls':6,
 'delegate_final_reports':{
   'sports':{'task_id':'acf8c29ed8921f38b','status':'final_report_received','search_calls':18,'qids':['969395','279786','616886'],'forecast_clock_file_calls':0},
   'tennis_transfers':{'task_id':'a2702eb39b122b03e','status':'final_report_received','search_calls':20,'qids':['260735','372528','418046','225772','770763','876325','222955'],'forecast_clock_file_calls':0}},
 'closed_event_checks':{
   '969395':'Completed R3 only; no R4/final result.',
   '279786':'Future Sunday 15:00 UK Arsenal/City; penalties count.',
   '616886':'Future Sunday 20:00 Morocco/19:00 GMT Malawi/Cameroon.',
   '260735':'All five quoted women scheduled Sunday R2; none eliminated in reviewed evidence.',
   '372528':'Djokovic lost R2 to Tirante and is eliminated; Zverev/FAA/Medvedev pending.',
   '418046':'Trungelliti scheduled R2 opponent after beating Hamad; no Medvedev loss yet and walkover not a loss.',
   '876325':'No City bid before Chelsea internal £120m deadline; later permanent deal remains logically possible.',
   '770763':'Prepared raise/near-done reports not official completion; Romano tempers near-done claims.'},
 'search_budget_at_open':87,'final_observed_searches_remaining':43,
 'search_budget_units_consumed_today':44,'unreconciled_accounting_units':0,
 'search_accounting':'87 - 6 parent - 18 sports - 20 tennis/transfers = 43. Interleaving explicitly resolved using final delegate counts.',
 'accepted_call_count':8,'unique_question_count':8,'accepted_calls':accepted,
 'reviewed_unchanged':retained,'targeted_review_count':16,
 'deferred_no_new_evidence':sorted(set(a)-set(order)-set(retained)),
 'current_export':{'path':f'predictions/{DAY}.json','records':len(exp),'unique_qids':len(exmap),'sha256':hashlib.sha256(xb).hexdigest()},
 'research_notebook':f'memory/RESEARCH_{DAY}.md',
 'no_delegated_api':'Both delegates reported research only, no clock, forecast, agent, or file calls.',
 'clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0,'opening_clock_executions':1,
}
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'ledger_documented_not_yet_audited','active':len(a),'covered':len(v['forecasts']),'accepted_calls':len(accepted),'unique_updates':len(exmap),'retained':len(retained),'targeted_review':led['targeted_review_count'],'export_sha256':led['current_export']['sha256'],'searches_remaining':43,'search_delta':44,'clock_advanced_for_today_close':False},indent=2))
