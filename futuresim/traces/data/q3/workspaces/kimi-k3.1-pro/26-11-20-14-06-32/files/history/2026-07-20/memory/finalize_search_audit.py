#!/usr/bin/env python3
"""Own-memory-only search accounting for completed current-day review agents.

The forecast export must already have passed verify_day.py. This separate audit
checks the real search input bounds, explicit result counters and report paths.
It does not read article bodies into model context or modify immutable data.
"""
import argparse, json, pathlib, re
ROOT=pathlib.Path('/agent/workspace'); MEM=ROOT/'memory'
TASK=pathlib.Path('/tmp/claude-3646/-agent-workspace/734058e9-0968-42bd-875a-4105d04eec31/tasks')
p=argparse.ArgumentParser();p.add_argument('--date');args=p.parse_args()
state=json.loads((MEM/'daily_review_state.json').read_text())
date=args.date or state['current_simulation_date']
assert date==state['current_simulation_date']
day=state['days'][date]
assert day.get('ready_to_advance') is True,'Forecast/export audit must pass first'
assert day.get('review_agents')
allcounters=[]; clusters={}; total=errors=caps=0
for aid,rec in day['review_agents'].items():
 report=MEM/rec['report'];assert report.exists()
 assert len(report.read_text(encoding='utf-8').splitlines())<=150
 ids={};counter=[];capped=0;err=[]
 for line in (TASK/(aid+'.output')).open(encoding='utf-8'):
  entry=json.loads(line)
  if entry.get('type')=='assistant':
   for c in entry.get('message',{}).get('content',[]):
    if c.get('type')=='tool_use' and c.get('name','').endswith('mcp__forecast__search_news'):
     inp=c.get('input',{})
     assert inp.get('to_date')==date and inp.get('from_date','')<=date
     assert inp.get('max_results',10)==10
     ids[c['id']]=inp
  m=entry.get('message',{})
  if entry.get('type')=='user' and m.get('role')=='user':
   cs=m.get('content',[])
   if isinstance(cs,(str,dict)):cs=[] if isinstance(cs,str) else [cs]
   for c in cs:
    if c.get('type')=='tool_result' and c.get('tool_use_id') in ids:
     text=str(c.get('content',''))
     if c.get('is_error'):err.append(c.get('tool_use_id'))
     found=re.findall(r'Searches remaining:\s*([\d,]+)\s*of\s*3,000',text,re.I)
     assert len(found)==1,(aid,len(found))
     counter.append(int(found[0].replace(',','')))
     if 'maximum allowed search date' in text.lower() or 'capped to 2026-07-1' in text.lower():capped+=1
 assert not err and len(counter)==len(ids) and capped==0,(aid,err,len(counter),capped)
 rec.update({'status':'complete_and_export_verified','search_calls':len(ids),'search_errors':len(err),'actual_cap_warning_count':capped,'final_report_verified':True})
 clusters[aid]={'label':rec['label'],'calls':len(ids),'counters':counter,'errors':0,'cap_warnings':0}
 allcounters+=counter;total+=len(ids);errors+=len(err);caps+=capped
assert allcounters
assert min(allcounters)==day['search_budget_at_open']-total, 'Counter delta/call-count disagreement; investigate shared use before advancing'
reviewed=set().union(*(set(r['qids']) for r in day['review_agents'].values()))
assert reviewed==set(day['updated_qids'])|set(day['unchanged_after_targeted_review'])
assert not set(day['updated_qids'])&set(day['unchanged_after_targeted_review'])
usage={'simulation_date':date,'successful_search_calls':total,'search_errors':errors,'actual_date_cap_warnings':caps,'opening_searches_remaining':day['search_budget_at_open'],'final_searches_remaining':min(allcounters),'reviewed_qids':len(reviewed),'updated_qids':len(day['updated_qids']),'unchanged_qids':len(day['unchanged_after_targeted_review']),'clusters':clusters,'note':'Only bounded tool inputs and explicit counter/flag sentences extracted from completed assigned agents; no full transcript or article dumps. Concurrent counter ordering is not attributed across clusters.'}
(MEM/f'search_usage_{date}.json').write_text(json.dumps(usage,ensure_ascii=False,indent=2),encoding='utf-8')
day.update({'audit_mode':'current_date_export_verified','total_successful_search_calls':total,'final_searches_remaining':min(allcounters),'search_usage_file':f'search_usage_{date}.json','post_review_status':'All final reports, accepted calls and proper-date immutable records verified','ready_to_advance':True})
(MEM/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'{date} SEARCH AUDIT: {total} calls / {errors} errors / {caps} cap warnings / {min(allcounters)} remaining')
print(f'{len(reviewed)} targets: {len(day["updated_qids"])} updates, {len(day["unchanged_after_targeted_review"])} unchanged; export/coverage already verified')
