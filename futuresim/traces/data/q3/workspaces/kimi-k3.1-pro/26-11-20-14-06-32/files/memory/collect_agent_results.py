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
'a3eeaac4e719a91d9':'July 3 World Cup review',
'a066c777ce78538a2':'July 3 tennis and cricket review',
'a1cd0b8573bf44d9c':'July 3 motor-sport review',
'a85bbb134af8a636c':'July 3 Moldova succession and officials review',
'a5c875c5e1dd29b5a':'July 3 near-term rotation review',
'a0c9ac267d18ea5a5':'day transition July 3 to July 4',
'ace37406ee03e12b9':'July 4 World Cup review',
'a1e580fa8bcd7e05c':'July 4 Tennis and cricket review',
'a3e8187bdd06089ed':'July 4 Motor sport review',
'ab61790a7ce9f34f1':'July 4 Moldova and imminent officials review',
'ab5222acb75d749b7':'July 4 All-Star and near-term rotation review',
'ac5c8aebd07126498':'July 4 closed-bracket probability audit corrections',
'ab85aee478ddb57eb':'day transition July 4 to July 5',
'a7a7d4449c3bd60df':'July 5 World Cup review',
'a13de6b05d9d2951b':'July 5 Wimbledon and remaining cricket review',
'ae0153df7c59a32e5':'July 5 Championship points and MotoGP review',
'a03a6556053e171a1':'July 5 Sentencing and imminent decisions review',
'af95112decfdfdac6':'July 5 Mid-month event rotation review',
'ae7263b18c2e79d2e':'day transition July 5 to July 6',
'a40cc1f6407ca5e22':'July 6 World Cup review',
'a6cb5fda86287cbda':'July 6 Wimbledon and remaining cricket review',
'a050703eeaba5d117':'July 6 motor sport review',
'aee449c114e4779cf':'July 6 official decisions review',
'a8c549c28e3954590':'July 6 mid-month event rotation',
'aa423fd3a9ca1ce22':'day transition July 6 to July 7',
'a959111e630ea33e2':'July 7 World Cup review',
'a6d0e1a027795da6d':'July 7 Wimbledon and remaining cricket review',
'a0ad799637e94ccbf':'July 7 imminent officials review',
'a173e3264d8e6d651':'July 7 near-window event rotation',
'a48c3f11d327168fc':'July 7 first-finalist eliminated-player correction',
'a41e6b9779a2ed96a':'day transition July 7 to July 8',
'aba7d4884ea6d5ad1':'July 8 World Cup review',
'aa2f2b5665cc21efa':'July 8 Wimbledon and cricket review',
'af46a071c17c8a8a7':'July 8 official near-window reviews',
'ac9db9abeba411ccc':'July 8 motor and Tour review',
'a2d4f4faa5c003b89':'July 8 event rotation review',
'a4b5148212f80d358':'day transition July 8 to July 9',
'a005a453042e333aa':'July 9 World Cup review',
'a8dcafa921f385695':'July 9 Wimbledon and Bavi review',
'a8109e79e88442ca9':'July 9 near-window sports approvals review',
'a9482473b637c1e47':'July 9 official decisions review',
'a0138658e8b19cfdf':'day transition July 9 to July 10',
'ac229820fbb02d1b4':'July 10 World Cup review',
'ab80391f50f604f2e':'July 10 Wimbledon Bavi and NFL review',
'a6139aed1c4094cfc':'July 10 motor and Tour review',
'abd186b57df5cb245':'July 10 officials review',
'aafd1ffb4f8b4c464':'July 10 mid-July rotation review',
'af1fc23942e9318d9':'day transition July 10 to July 11',
'a285b71f36420e698':'July 11 World Cup review',
'a0730a4701ef29739':'July 11 Wimbledon motor and Tour review',
'afa24e620b7799a9f':'July 11 US near-term decisions review',
'abbbbc31efc1fda92':'July 11 international event rotation',
'a39f61b2ee5e9700c':'day transition July 11 to July 12',
'a4032dace12a25136':'July 12 World Cup review',
'a010d0340061d880f':'July 12 US decisions review',
'afe0f1e93a8ff3e81':'July 12 international review',
'abdbc9edef4943077':'July 12 other sports review',
'a9f9fdd9fad962f01':'day transition July 12 to July 13',
'aded2b675e9141ef7':'July 13 World Cup review',
'a0919da9e07b30325':'July 13 US decisions review',
'af1d58e56fd9db8e9':'July 13 international review',
'a773dddde5b6fb756':'July 13 events sports and storms review',
'a7234ce2e82f74ee7':'day transition July 13 to July 14',
'a93889006a7d7e6c5':'July 14 World Cup review',
'a4bfb13d0df0f4422':'July 14 sports review',
'aecd5a8296ab24527':'July 14 international review',
'a0af883f0c34e9cfc':'July 14 US and event rotation',
'a012f632d9e1efb0e':'July 14 replacement circuit coverage follow-up',
'ac6a115a04936992b':'day transition July 14 to July 15',
'ace2955c8356a4182':'July 15 World Cup review',
'a947bf9b8226eed16':'July 15 immediate sports review',
'a7493d95a95496b1e':'July 15 officials and market review',
'a152fe9dcf45562ef':'July 15 international and US rotation',
'a4cc5a49d25541fc1':'day transition July 15 to July 16',
'ab75886ef842080fe':'July 16 imminent three-target review',
'afb6c94240ae43502':'July 16 weekend sports review',
'a08644ac6fe1e690a':'July 16 FIFA final and awards review',
'af349740f4e6d58b0':'July 16 official events review',
'aaea42ec0f3439503':'July 16 US and event rotation',
'a8c9c582f4e8b439b':'day transition July 16 to July 17',
'a66928bfb327b0c3b':'July 17 FIFA final and awards review',
'a9e237456e9b690a7':'July 17 weekend sports review',
'a4ae910620a33edb0':'July 17 official events review',
'a2131cb5cc06b0a48':'July 17 US and event rotation',
'af7cb16499f831697':'July 17 approaching five review',
'a054d85556cc28144':'day transition July 17 to July 18; state advanced despite response-parse error',
'a07bb67d1fe0a9107':'July 18 World Cup final-eve review',
'a8fc2ea121f96a1bc':'July 18 F1 review',
'af7be0899dd13debe':'July 18 official events review',
'a4190401847d2c9df':'July 18 US decision and Noul review',
'a60d989a242cc1ba7':'July 18 approaching five review',
'a0f51614af375ced5':'successful recovery transition returns July 18 and missing metrics',
'aa9069acbd1c37cf8':'July 18 post-repair six-qid supplemental review',
'a2f09435a5e3bdf39':'day transition July 18 to July 19',
'a55b8c7dac525591b':'July 19 Section338 and Syrskii review',
'a25e11bfdefca5441':'July 19 weather review',
'a6af12a8e64265bb5':'July 19 India Vozinha and James review',
'a6d91693878249dd6':'July 19 official events review',
'a0bab42d856cd8514':'July 19 Hungarian Grand Prix review',
'a2c0d371b896deee3':'July 19 Diomande and gymnastics review',
'abdf8d1dcf4979a06':'day transition July 19 to July 20',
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
