#!/usr/bin/env python3
"""Persist only concise final messages and submitted forecasts from agent transcripts.

Do not dump full transcripts into the model context; this filters structured entries.
"""
import json,pathlib,csv,datetime
root=pathlib.Path('/agent/workspace/memory')
taskroot=pathlib.Path('/tmp/claude-3646/-agent-workspace/734058e9-0968-42bd-875a-4105d04eec31/tasks')
agents={
'a07a5f709be032f7e':'early geopolitical research',
'aa97c53086bb69010':'early US research',
'a7eb5a4e101aa07d2':'early championship research',
'aacd93e62c808ea40':'early submissions',
'aedb1c7a067c66905':'geopolitical submissions',
'a9f948b11eecbdcdd':'indices 12-25',
'af6db7d681e844eda':'indices 27-42',
'afe7ed2723391d2c3':'indices 44-59',
'a1c39c669114c12bb':'indices 60-75',
'aa0ee7da6212cb62c':'indices 76-91',
'afc03835f02b7432d':'indices 92-107',
'ab74a8bb842ae30cc':'indices 108-123',
'a5e5b466a0dccec73':'indices 124-139',
'a52ec187c10cf6a0c':'indices 140-155',
'aa02055b6eb266d91':'indices 156-171',
'a0a82c6976886c297':'indices 172-187',
'a05aa93a346513c14':'indices 188-203',
'ae49df68391630571':'indices 204-219',
'a6204d83298608779':'indices 220-235',
'a5645420e6f3bd593':'indices 236-251',
'ae6669ec0f973cce8':'day transition June 24 to June 25',
'a3a1041b913633585':'June 25 World Cup review',
'a37147de68a18a785':'June 25 other sports review',
'a8d8d0f768a5d3954':'June 25 imminent geo and US review',
'a35fd65e29e99c79a':'June 25 weather and event review',
'a133345a26eecfc62':'day transition June 25 to June 26',
'a6b215cc28e85c69e':'June 26 World Cup review',
'a3c73ba97e42176b2':'June 26 tennis and cricket review',
'a1f7e102e8859f8f9':'June 26 mixed sports review',
'a9de9817aa1ccdb4e':'June 26 early July geo review',
'a6b7c3ca40a2ac8db':'June 26 checked Brown submission',
'a263b0a6231382aa4':'day transition June 26 to June 27',
'a6f611e2c1946048f':'June 27 World Cup review',
'ae6aaa3251abe440e':'June 27 motor-sport review',
'a9cfd95287c935b96':'June 27 tennis and cricket review',
'aa67335ca9bba1747':'June 27 early-July events review',
'a3c78b18b87ed90b7':'day transition June 27 to June 28',
'a50ad5b6bc540e3ef':'June 28 World Cup review',
'a7b69c9fbb7f57eac':'June 28 weekend motor race review',
'a05a187446081cef9':'June 28 cricket and Wimbledon review',
'ae25706082f251671':'June 28 July geopolitical review',
'a3ed3eaa15dc708bb':'day transition June 28 to June 29',
'ac03ebb62fc37b782':'June 29 World Cup review',
'a1fe8e6f6bab0282e':'June 29 motor-sport review',
'a33efd1d4dfc85738':'June 29 Wimbledon and women T20 review',
'a14222c43ccb7ed9b':'June 29 immediate political and NBA review',
'a3034ea0e4c9d5ffc':'June 29 mid-July first-pass review',
'a565da0d6640223f7':'day transition June 29 to June 30',
'a53200195c3b62f5f':'June 30 World Cup review',
'a22d43e6025b287c8':'June 30 tennis and cricket review',
'a6fb78aab2f766166':'June 30 immediate decisions review',
'a190dff051e635df8':'June 30 weather and officials rotation',
'a70e39b4b7fe1b567':'day transition June 30 to July 1',
'a49b107c61b65fddf':'July 1 World Cup review',
'a04857506bbe64683':'July 1 tennis and cricket review',
'ac5b7b9f2ccac083f':'July 1 official decisions review',
'aa815dafab0b350c7':'July 1 events rotation review',
'a3663b1c4bcbc8bd5':'day transition July 1 to July 2',
'ae31578c6b76811ba':'July 2 World Cup review',
'a5a1947de915f9020':'July 2 tennis and cricket review',
'a151344295ef85214':'July 2 official decisions review',
'adb1e1937321605f6':'day transition July 2 to July 3',
'a190dff051e635df8':'June 30 weather and officials rotation',
}
# New daily reviewers/transitions register here automatically; retain explicit
# IDs above for historical audits and failed/recovered transitions.
state_path=root/'daily_review_state.json'
if state_path.exists():
 daily_state=json.loads(state_path.read_text(encoding='utf-8'))
 for day_date,day in daily_state.get('days',{}).items():
  for agent_id,review in day.get('review_agents',{}).items():
   agents[agent_id]=f"{day_date} {review.get('label','targeted')} review"
  if day.get('transition_agent'):
   agents[day['transition_agent']]=f'{day_date} transition from previous simulation date'
(resultdir:=root/'agent_results').mkdir(exist_ok=True)
calls={}
for aid,desc in agents.items():
 p=taskroot/(aid+'.output')
 if not p.exists():
  print(aid,desc,'NO OUTPUT');continue
 entries=[json.loads(s) for s in p.open(encoding='utf-8') if s.strip()]
 final=''; send=[]; errors={}; results={}
 for e in entries:
  if 'tool_use_id' in e or e.get('type')=='user':
   m=e.get('message',{})
   if m.get('role')=='user':
    contents=m.get('content',[])
    if isinstance(contents,dict):contents=[contents]
    if isinstance(contents,str):contents=[]
    for c in contents:
     if c.get('type')=='tool_result':
      results[c.get('tool_use_id')]=str(c.get('content',''))
      results[c.get('tool_use_id')]=str(c.get('content',''))
      # Some MCP calls omit is_error even when the JSON result is an explicit
      # rejection. Exclude those rejected prefixed/non-active IDs from the
      # accepted-call baseline; never rewrite an immutable prediction export.
      rejected=False
      try:
       parsed=json.loads(c.get('content','')) if isinstance(c.get('content'),str) else c.get('content')
       rejected=isinstance(parsed,dict) and str(parsed.get('result','')).startswith('Error:')
      except (json.JSONDecodeError,TypeError): pass
      if c.get('is_error') or rejected:
       errors[c.get('tool_use_id')]=str(c.get('content',''))
  if e.get('type')!='assistant':continue
  m=e.get('message',{})
  texts=[]
  for c in m.get('content',[]):
   if c.get('type')=='text':texts.append(c.get('text',''))
   if c.get('type')=='tool_use' and c.get('name','').endswith('mcp__forecast__submit_forecasts'):
    send.append(c)
  if texts and m.get('stop_reason')=='end_turn':final='\n'.join(texts)
 if final:(resultdir/(aid+'.md')).write_text(f'# {desc}\n\n{final}\n',encoding='utf-8')
 for c in send:
  inp=c.get('input',{})
  q=str(inp.get('question_id',''))
  if q and c.get('id') not in errors:
   calls[q]={'question_id':q,'outcomes':inp.get('outcomes'),'agent':aid,'agent_label':desc,'tool_result':results.get(c.get('id'),'')}
 print(aid,desc,'submissions',len(send),'errors',len(errors),'final message',bool(final))
# Do not claim a blank or malformed record as submitted.
known={}
for q,v in calls.items():
 if isinstance(v['outcomes'],dict) and v['outcomes'] and sum(v['outcomes'].values())<=1.000001:
  known[q]=v
(root/'submitted_from_agent_logs.json').write_text(json.dumps(known,ensure_ascii=False,indent=2),encoding='utf-8')
rows=list(csv.DictReader(open('/agent/workspace/market.csv',encoding='utf-8')))
missing=[r['qid'] for r in rows if r['is_resolved']=='False' and r['qid'] not in known]
print('VALID LOGGED FORECAST CALLS',len(known),'QUESTIONS MISSING CALL',len(missing))
print('MISSING',missing)
# Index all final messages for convenient next-day reading.
(root/'agent_results'/'INDEX.md').write_text('\n\n'.join(f'# {aid}: {desc}\n'+(resultdir/(aid+'.md')).read_text(encoding='utf-8') if (resultdir/(aid+'.md')).exists() else f'# {aid}: {desc}\nStill running or no final message.' for aid,desc in agents.items()),encoding='utf-8')
