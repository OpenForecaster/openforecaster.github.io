"""August26 opening reconciliation after exactly one authorized August25 transition; no calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-26';PREV='2026-08-25';H='e017c82f24f6d3a3a18ef2cff529ca01496d145716abb928246ee3dac78dbf8a'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==91 and len(resolved)==161 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==93 and len(old)==159
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==31 and all(aud['check_results'].values())
assert not (w/f'predictions/{DAY}.json').exists()
expected={'588637':'Aston Villa','834692':'Egypt'};server={'588637':(-.08,-7.87),'834692':(.02,2.04)}
new=set(resolved)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast'];s2=math.fsum(x*x for x in f.values());literal=2*f.get(truth,0)-s2;off,tw=server[q]
 assert resolved[q]['ground_truth']==truth and round(literal,2)==off
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':f.get(truth,0),'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Aston Villa was an omitted real receiving-club candidate; residual was not a named remedy.' if q=='588637' else 'Egypt was an exact named key and its .025 probability yields the official positive close; a small correct alternative is preferable to omitting it.'})
per={'accuracy':.246,'brier_skill_score':.132,'tw_score':1666.69}
assert math.isclose(per['tw_score']-1672.52,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.011)
p=m/f'settlement_reconciliation_{DAY}.json';assert not p.exists()
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'1672.52 -7.87 +2.04 =1666.69.'}
p.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August25 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':91,'covered':91,'resolved':161},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{p.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August 26, 2026 — opening reconciliation and imminent-event review

A single authorized August25 transition used the August26 baseline SHA-256 `{bh}` after **31/31 pre-clock checks**. Opening state is **252 total / 91 active / 91 covered / 161 resolved**, cumulative TW **1666.69**. No August26 forecast exists yet.

Jackson's returned truth was the omitted **Aston Villa**, with exact-key Brier −.07865 and official −.08/TW −7.87. Xi returned exact **Egypt**, whose `.025` gives literal +.02035 and official +.02/TW +2.04. The contributions reconcile 1672.52 to **1666.69**. Residual probability is not a named alternative. These two qids are permanently excluded; the same result must never be used to rewrite the immutable August25 export.

Tomorrow's metadata flags are **q162316 (Barcola), q450664 (Martinez), and q876325 (Enzo Fernandez)**. They are review prompts, not proof of a completed transfer. The q450 naming update, q875 Morgan-Rogers record correction, and q876 City reduction remain in the 91-qid active overlay and will be checked against the latest within-cutoff sources.

**No August26 closing transition has been called.** A later transition needs its own substantive audit, fresh August27 baseline, and exactly one isolated clock call.
''')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{p.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':91,'covered':91,'resolved':161,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
