"""August31 opening reconciliation; no forecast or clock calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-31';PREV='2026-08-30';H='6f3283d577bb0bef8c769e1e5ec9ac147f533c8ce1dab6a4b106c3fd77f9fae6'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==80 and len(res)==172 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV and state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==82 and len(old)==170 and base['accepted_strict_pre_transition_check_count']==24 and not base['clock_advanced']
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==24 and all(aud['check_results'].values())
ledger=json.loads((m/f'accepted_calls_{PREV}.json').read_text());assert ledger['pre_transition_baseline_sha256']==bh and ledger['clock_authorized_once_isolated'] and not ledger['clock_advanced_this_session'] and len(ledger['accepted_calls'])==6
assert base['source_export']['sha256']==hashlib.sha256((w/f'predictions/{PREV}.json').read_bytes()).hexdigest() and not (w/f'predictions/{DAY}.json').exists()
expected={'335239':'Yoav Segalovich','79046':'Arsenal'};server={'335239':(-.29,-28.70),'79046':(.88,59.14)}
new=set(res)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast'];literal=2*f.get(truth,0)-math.fsum(x*x for x in f.values());off,tw=server[q]
 assert res[q]['ground_truth']==truth and round(literal,2)==off
 settled.append({'qid':q,'title':res[q]['title'],'ground_truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'matched_probability':f.get(truth,0),'literal_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Yoav Segalovich was omitted from all five explicit slate branches; unallocated residual probability supplied no credit.' if q=='335239' else 'Exact Arsenal branch earned the strong closing score; time-weighting also includes earlier days.'})
assert math.isclose(next(x['literal_brier'] for x in settled if x['qid']=='335239'),-.28695) and math.isclose(next(x['literal_brier'] for x in settled if x['qid']=='79046'),.8792)
assert all(v['forecasts'][q]==incoming[q]['forecast'] for q in a)
per={'accuracy':.266,'brier_skill_score':.145,'tw_score':1703.96}
assert math.isclose(1673.51+math.fsum(x['server_tw_contribution'] for x in settled),1703.95,abs_tol=.001)
sp=m/f'settlement_reconciliation_{DAY}.json';pp=m/f'post_transition_{DAY}.json';assert not sp.exists() and not pp.exists()
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'Displayed increments 1673.51 -28.70 +59.14 =1703.95; official cumulative is 1703.96 due to unrounded scoring/rounding.'}
sp.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August30 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':80,'covered':80,'resolved':172},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{sp.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
pp.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August 31, 2026 — two settlements and final fee-window review

One audited August30 transition used baseline SHA-256 `{bh}` after **24/24 pre-clock checks**. Opening state is **252 total / 80 active / 80 covered / 172 resolved**, official cumulative TW **1703.96**. No August31 forecast exists at opening. All surviving forecasts exactly match the frozen close.

q335239 returned omitted **Yoav Segalovich**; exact Brier **−.28695**, official **−.29**, TW **−28.70**. q79046 returned **Arsenal**, with closing `.72`; exact Brier **+.8792**, official **+.88**, TW **+59.14**. Both qids are permanently excluded. Displayed contributions reconcile to 1703.95; the official **1703.96** cumulative reflects unrounded subtotals/rounding, not a reason to rewrite forecasts.

Tomorrow's sole metadata flag is **q875467 — highest completed Premier League incoming fee**. Today's priority is a final candidate-and-fee scan across the closing transfer window. Also review q591807 Ghana coach, q712131 first-week Gaza plan, q224345 wildfire emergency window, q790870 bank sanctions, and other material active developments. Dates and scheduled windows are not automatic results.

**No August31 closing transition has been called.** Its own audited evidence review and fresh September1 baseline must pass before exactly one isolated clock call.
''',encoding='utf-8')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{pp.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':80,'covered':80,'resolved':172,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
