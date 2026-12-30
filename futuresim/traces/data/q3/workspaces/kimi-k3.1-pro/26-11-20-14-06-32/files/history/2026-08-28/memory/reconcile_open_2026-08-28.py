"""August28 opening reconciliation; validates one authorized August27 transition, no API or clock calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-28';PREV='2026-08-27';H='58ac4cf965420051eb341cb79b1b4e98a459c19ff20e03fd3231a6bb6bbc501c'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==86 and len(res)==166 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==88 and len(old)==164 and base['accepted_strict_pre_transition_check_count']==19 and not base['clock_advanced']
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==19 and all(aud['check_results'].values())
assert not (w/f'predictions/{DAY}.json').exists()
expected={'120116':'Haakon VIII','921981':'Recep Tayyip Erdogan'}
server={'120116':(.02,-83.40),'921981':(.66,66.27)}
new=set(res)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast'];literal=2*f.get(truth,0)-math.fsum(x*x for x in f.values());off,tw=server[q]
 assert res[q]['ground_truth']==truth and round(literal,2)==off
 settled.append({'qid':q,'title':res[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':f.get(truth,0),'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Haakon VIII was an exact .30 alternative. A last-day increase improved the close but not earlier heavy Harald exposure.' if q=='120116' else 'Recep Tayyip Erdogan was an exact .48 leading branch; meeting-topic caution was not used to erase a historically plausible candidate.'})
assert all(v['forecasts'][q]==incoming[q]['forecast'] for q in a)
per={'accuracy':.258,'brier_skill_score':.139,'tw_score':1665.59}
assert math.isclose(per['tw_score']-1682.71,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.011)
sp=m/f'settlement_reconciliation_{DAY}.json';pp=m/f'post_transition_{DAY}.json';assert not sp.exists() and not pp.exists()
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'1682.71 -83.40 +66.27 =1665.56 on displayed increments; official cumulative TW is 1665.59 due to unrounded subtotals/rounding. Keep the separate one-cent display difference explicit.'}
sp.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August27 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':86,'covered':86,'resolved':166},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{sp.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
pp.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August 28, 2026 — opening reconciliation and imminent race/transfer review

One audited August27 transition used baseline SHA-256 `{bh}` after **19/19 pre-clock checks**. Opening state is **252 total / 86 active / 86 covered / 166 resolved**, official cumulative TW **1665.59**. No August28 forecast exists yet. The complete surviving overlay matches the frozen close.

q120116 returned **Haakon VIII**, whose exact `.30` key gave literal Brier **+.02**, official +.02 and TW **−83.40**. The last-day shift from `.10` to `.30` helped the final day but did not overcome earlier heavy Harald exposure. q921981 returned **Recep Tayyip Erdogan .48**, literal Brier **+.662675**, official +.66 and TW **+66.27**. These two qids are permanently excluded from active submissions. Official cumulative TW is 1665.59; displayed individual increments sum to −17.13 while rounded cumulative subtracts 17.12. Preserve the official unrounded aggregate rather than inventing a forecast mismatch.

Tomorrow's metadata flags are **q20480 (Martinelli), q2260 (men's Sydney elite race), and q409386 (women's Sydney elite race)**. Official destination/result evidence, not only discussion or entry speculation, is needed. Also review q875467 for exact completed Barcola/Enzo fee components and the near-term Gabriel-Jesus, Aston Villa–Arsenal and Ra'am questions. Metadata dates remain research prompts rather than completed events.

**No August28 closing transition has been called.** Its own substantive audit and a fresh August29 baseline must pass before exactly one isolated clock call.
''',encoding='utf-8')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{pp.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':86,'covered':86,'resolved':166,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
