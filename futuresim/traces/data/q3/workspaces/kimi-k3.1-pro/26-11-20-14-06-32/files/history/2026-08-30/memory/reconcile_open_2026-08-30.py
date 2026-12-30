"""August30 opening reconciliation; validates the one authorized August29 transition, no API or clock calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-30';PREV='2026-08-29';H='3baf0ebe6ad4f557ee2950ec65a9614c3738c126d073f1a240a7b709ad277b95'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==82 and len(res)==170 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==83 and len(old)==169 and base['accepted_strict_pre_transition_check_count']==22 and not base['clock_advanced']
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==22 and all(aud['check_results'].values())
ledger=json.loads((m/f'accepted_calls_{PREV}.json').read_text());assert ledger['pre_transition_baseline_sha256']==bh and ledger['clock_authorized_once_isolated'] and not ledger['clock_advanced_this_session'] and len(ledger['accepted_calls'])==7
assert base['source_export']['sha256']==hashlib.sha256((w/f'predictions/{PREV}.json').read_bytes()).hexdigest()
assert not (w/f'predictions/{DAY}.json').exists()
expected={'127253':'Barcelona'};server={'127253':(-.06,-5.64)}
new=set(res)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast']
 literal=2*f.get(truth,0)-math.fsum(x*x for x in f.values());off,tw=server[q]
 assert res[q]['ground_truth']==truth and round(literal,2)==off and truth not in f and round(f['Everton'],3)==.22
 settled.append({'qid':q,'title':res[q]['title'],'ground_truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'matched_probability':f.get(truth,0),'literal_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Barcelona was omitted; residual probability supplied no exact-truth credit.'})
assert math.isclose(settled[0]['literal_brier'],-.056375)
assert all(v['forecasts'][q]==incoming[q]['forecast'] for q in a)
per={'accuracy':.262,'brier_skill_score':.142,'tw_score':1673.51}
assert math.isclose(per['tw_score']-1679.15,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.001)
sp=m/f'settlement_reconciliation_{DAY}.json';pp=m/f'post_transition_{DAY}.json';assert not sp.exists() and not pp.exists()
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'1679.15 -5.64 =1673.51 exactly on displayed increments.'}
sp.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August29 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':82,'covered':82,'resolved':170},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{sp.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
pp.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August 30, 2026 — settlement reconciliation and imminent slate/fixture review

One audited August29 transition used baseline SHA-256 `{bh}` after **22/22 pre-clock checks**. Opening state is **252 total / 82 active / 82 covered / 170 resolved**, official cumulative TW **1673.51**. No August30 forecast exists yet. The complete surviving overlay matches the frozen close with seven accepted August29 revisions.

q127253 returned **Barcelona**, omitted from the five named branches. Exact literal Brier is **−.056375**, official **−.06**, TW **−5.64**. This follows other candidate-universe misses and reinforces that a residual is not a scored answer. q127253 is permanently excluded. Displayed increments reconcile exactly: 1679.15 −5.64 = 1673.51.

Tomorrow's exactly two metadata flags are **q335239 (Ra'am second-ranked candidate)** and **q79046 (Aston Villa v Arsenal)**. Current research will also check recent Man United/Ipswich evidence for q487575, transfer-fee developments for q875467, and other material active events. Metadata resolution dates remain prompts rather than automatic event evidence.

**No August30 closing transition has been called.** Its own substantive audit and a fresh August31 baseline must pass before exactly one isolated clock call.
''',encoding='utf-8')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{pp.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':82,'covered':82,'resolved':170,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
