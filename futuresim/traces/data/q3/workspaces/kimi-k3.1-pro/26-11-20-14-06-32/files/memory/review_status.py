"""Concise operational status without exposing agent thoughts/full transcripts."""
import json, pathlib, argparse, time
import collections
p=argparse.ArgumentParser()
p.add_argument('ids',nargs='+')
p.add_argument('--wait',type=int,default=0)
p.add_argument('--final',action='store_true')
a=p.parse_args()
root=pathlib.Path('/tmp/claude-3646/-agent-workspace/734058e9-0968-42bd-875a-4105d04eec31/tasks')
end=time.time()+a.wait
while True:
 results=[]
 for aid in a.ids:
  f=root/(aid+'.output')
  counts=collections.Counter(); final=''; calls={}; accept=[]; err=[]
  if f.exists():
   for line in f.read_text().splitlines():
    e=json.loads(line); m=e.get('message',{})
    cont=m.get('content',[]) if isinstance(m.get('content',[]),list) else []
    if e.get('type')=='assistant':
     for c in cont:
      if c.get('type')=='tool_use':
       counts[c.get('name','')]+=1
       if c.get('name','').endswith(('search_news','submit_forecasts')):calls[c['id']]=c
      if c.get('type')=='text' and m.get('stop_reason')=='end_turn': final=c.get('text','')
    elif e.get('type')=='user':
     for c in cont:
      if c.get('type')=='tool_result' and c.get('tool_use_id') in calls:
       tool=calls[c['tool_use_id']]
       if c.get('is_error'):
        err.append((tool['name'],tool['input'],str(c.get('content',''))[:300]))
       elif tool['name'].endswith('submit_forecasts'):
        accept.append(tool['input'])
  done=bool(final)
  results.append({'id':aid,'complete':done,'search_calls':sum(v for k,v in counts.items() if k.endswith('search_news')),'accepted_calls':accept,'search_or_forecast_errors':err,'final':final})
 if all(r['complete'] for r in results) or time.time()>=end:break
 time.sleep(10)
for r in results:
 print(r['id'],'COMPLETE',r['complete'],'SEARCH',r['search_calls'],'SUBMIT',len(r['accepted_calls']),'MCP_ERRORS',len(r['search_or_forecast_errors']))
 if a.final and r['final']: print('#',r['id'],'\n',r['final'])
 for c in r['accepted_calls']:print(json.dumps(c,ensure_ascii=False))
 for c in r['search_or_forecast_errors']:print('ERROR',json.dumps(c,ensure_ascii=False))
