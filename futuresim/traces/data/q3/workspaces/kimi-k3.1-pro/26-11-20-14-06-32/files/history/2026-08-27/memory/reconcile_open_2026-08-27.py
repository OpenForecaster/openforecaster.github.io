"""August27 opening reconciliation, after the single audited August26 clock call; no API or clock calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-27';PREV='2026-08-26';H='f2ce58f4716ce6cdaed9303ca45de3840423f026e916160d19e175432bc256d9'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==88 and len(res)==164 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==91 and len(old)==161 and base['accepted_strict_pre_transition_check_count']==20
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==20 and all(aud['check_results'].values())
assert not (w/f'predictions/{DAY}.json').exists()
expected={'162316':'Liverpool','450664':'Chelsea','876325':'Manchester City'}
server={'162316':(.90,56.48),'450664':(-.13,-33.97),'876325':(.45,-6.49)}
new=set(res)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast'];s2=math.fsum(x*x for x in f.values());literal=2*f.get(truth,0)-s2;off,tw=server[q]
 assert res[q]['ground_truth']==truth and round(literal,2)==off
 settled.append({'qid':q,'title':res[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':f.get(truth,0),'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Liverpool is an exact key with .695; the rounded display omits full precision.' if q=='162316' else 'Chelsea is an omitted real candidate; residual probability was not exact truth-key credit.' if q=='450664' else 'Manchester City is an exact key with .26; the final-day bid-based update does not erase earlier lower probabilities.'})
assert all(v['forecasts'][q]==incoming[q]['forecast'] for q in a)
per={'accuracy':.254,'brier_skill_score':.137,'tw_score':1682.71}
assert math.isclose(per['tw_score']-1666.69,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.011)
sp=m/f'settlement_reconciliation_{DAY}.json';pp=m/f'post_transition_{DAY}.json';assert not sp.exists() and not pp.exists()
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'1666.69 +56.48 -33.97 -6.49 =1682.71.'}
sp.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August26 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':88,'covered':88,'resolved':164},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{sp.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
pp.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
dp=m/f'DAILY_{DAY}.md';dp.write_text(f'''# August 27, 2026 — opening reconciliation and imminent-event review

The single authorized August26 transition used SHA-256 `{bh}` after **20/20 pre-clock checks**. Opening state is **252 total / 88 active / 88 covered / 164 resolved**, cumulative TW **1682.71**. No August27 forecast exists yet. All surviving forecasts exactly match the frozen close.

Barcola returned **Liverpool .695**, literal Brier +.90169 and TW +56.48. Martínez returned the omitted **Chelsea**, literal Brier −.133 and TW −33.97. Enzo returned **Manchester City .26**, literal Brier +.45075 and TW −6.49, demonstrating that the final bid-based improvement did not undo weaker earlier probabilities. The displayed contributions reconcile 1666.69 to **1682.71**. These three qids are permanently excluded from active submissions; their settlement does not modify immutable predictions.

Tomorrow's metadata flags are **q120116 (Norway's monarch on August29)** and **q921981 (announced Kremlin SCO Ukraine-war bilateral counterpart)**. Both require up-to-date evidence and precise announcement semantics. Current resolved-transfer reporting must also be checked against q875467's completed-fee criterion because Barcola's €140 million headline may affect the prior Morgan Rogers record branch. A proposed transfer or future summit agenda is not treated as the actual resolution without the required event.

**No August27 closing transition has been called.** A later transition needs its own substantive audit, fresh August28 baseline, and exactly one isolated clock call.
''',encoding='utf-8')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{pp.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':88,'covered':88,'resolved':164,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
