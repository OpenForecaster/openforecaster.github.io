"""Finalize August 11 memory ledger after verified API acceptances; no clock API."""
from pathlib import Path
import csv,json,hashlib
m=Path('/agent/workspace/memory'); w=m.parent; day='2026-08-11'
with (w/'market.csv').open() as f: rows=list(csv.DictReader(f))
a={r['qid']:r for r in rows if r['is_resolved']=='False'}
pth=w/'predictions'/f'{day}.json'; raw=pth.read_bytes(); ex=json.loads(raw)
latest={str(x['question_id']):x['outcomes'] for x in ex}
assert len(ex)==len(latest)==14
assert latest['767460']['Newcastle United']==.135 and 'Newcastle' not in latest['767460']
assert latest['229258']['Coco Gauff']==.23
assert 'Ariarne Titmus' not in latest['985937']
assert latest['764544']['Central Sulawesi']==.86
path=m/f'accepted_calls_{day}.json'; led=json.loads(path.read_text())
assert len(led['accepted_calls'])==3 and led['clock_advanced_this_session'] is False
calls=[]
for order,q in [(1,'229258'),(2,'459381'),(3,'162316')]:
 calls.append({'call_index':order,'qid':q,'outcomes':latest[q].copy(),'title_at_submission':a[q]['title'],'accepted':True})
calls[0]['outcomes']['Coco Gauff']=.20
def add(q,number,p=None):
 calls.append({'call_index':number,'qid':q,'outcomes':(p or latest[q]).copy(),'title_at_submission':a[q]['title'],'accepted':True})
for number,q in enumerate(['277746','418046','260735','969395','720221','974146'],4): add(q,number)
alias=latest['767460'].copy(); alias['Newcastle']=alias.pop('Newcastle United'); add('767460',10,alias)
add('160265',11)
add('229258',12)
for number,q in enumerate(['985937','777991','764544','767460'],13): add(q,number)
assert len(calls)==16
assert latest=={x['qid']:x['outcomes'] for x in calls}
unchanged=['422179','604201','628038','754377','882554','616886','225772','372528','113668','40115','356699','541001','845687','846721','970733','984539','163032','311120','770763','248237','903565','246629']
assert len(unchanged)==22 and not set(unchanged)&set(latest)
assert len(set(unchanged)|set(latest))==36
sha=hashlib.sha256(raw).hexdigest()
sports='Read-only sports/event agent final report: 24 targeted search_news calls, all capped at 2026-08-11. Complete sourced findings are recorded in memory/RESEARCH_2026-08-11.md. No forecast, clock, or file-changing action.'
pol='Read-only political/appointment/transfer agent final report: 28 targeted search_news calls, all capped at 2026-08-11. No qualifying completed event. Complete sourced findings are recorded in memory/RESEARCH_2026-08-11.md. No forecast, clock, or file-changing action.'
led.update(status='research_completed_auditing',accepted_calls=calls,accepted_call_count=16,unique_question_count=14,unique_accepted_qids=sorted(latest),superseded_same_day_call_indices=[1,10],rejected_attempts=[{'attempted_call':'q229258 late revision between calls 4 and 11','outcomes':{'Elena Rybakina':.22,'Coco Gauff':.25,'Iga Świątek':.31,'Elina Svitolina':.15,'Naomi Osaka':.09},'sum':1.02,'accepted':False,'error':'probabilities sum to 1.0200 which exceeds 1.0','corrected_at_call_index':12}],reviewed_unchanged=unchanged,deferred_no_new_evidence=[],targeted_review_partition={'updated':14,'reviewed_unchanged':22,'deferred':0,'total':36},targeted_review_count=36,parent_search_calls=16,parent_search_requests_to_date=16,last_parent_observed_searches_remaining=330,final_observed_searches_remaining=330,delegate_search_accounting={'status':'completed','delegates':2,'sports_calls':24,'political_transfer_calls':28,'total_delegate_calls':52,'sports_evidence_review':sports,'political_transfer_evidence_review':pol},annotated_request_total=68,search_budget_units_consumed_today=68,unreconciled_accounting_units=0,current_export={'path':f'predictions/{day}.json','records':len(ex),'unique_qids':len(latest),'sha256':sha},no_delegated_api='Both read-only agents explicitly reported no forecast submission, clock advance, or workspace-file modification. Only the parent issued accepted forecasts; the rejected malformed payload did not alter the forecast.',clock_advanced_this_session=False,deliberate_clock_advances_this_session=0)
path.write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'accepted_calls':16,'unique_updates':14,'reviewed_unchanged':22,'reviewed_total':36,'export_records':len(ex),'export_sha256':sha,'searches':{'parent':16,'sports':24,'political_transfers':28,'total':68,'remaining':330,'gap':0},'clock_advanced':False},indent=2))
