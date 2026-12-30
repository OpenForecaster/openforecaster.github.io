"""August29 opening reconciliation; validates the one authorized August28 transition, no API or clock calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-29';PREV='2026-08-28';H='0bc3abf9eccaf3877b2049527ea8ad4f57a54d68954b2235cd5022205ec089f0'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==83 and len(res)==169 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==86 and len(old)==166 and base['accepted_strict_pre_transition_check_count']==20 and not base['clock_advanced']
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==20 and all(aud['check_results'].values())
assert not (w/f'predictions/{DAY}.json').exists()
expected={'20480':'Al-Hilal','2260':'Addisu Gobena','409386':'Peres Jepchirchir'}
server={'20480':(.65,-2.13),'2260':(.21,20.81),'409386':(-.05,-5.12)}
new=set(res)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 f=incoming[q]['forecast']
 # The official scorer normalized Al-Hilal to the forecast's Al Hilal; preserve both surface labels.
 matched_key='Al Hilal' if q=='20480' else truth
 literal=2*f.get(matched_key,0)-math.fsum(x*x for x in f.values());off,tw=server[q]
 assert res[q]['ground_truth']==truth and round(literal,2)==off
 settled.append({'qid':q,'title':res[q]['title'],'ground_truth_surface_label':truth,'forecast_matched_label':matched_key if matched_key in f else None,'closing_forecast':f,'top_outcome':max(f,key=f.get),'matched_probability':f.get(matched_key,0),'literal_brier_after_official_label_normalization':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Official scoring treated forecast Al Hilal and ground-truth Al-Hilal as the same club; retain the surfaced-label distinction in reconciliation.' if q=='20480' else 'Addisu Gobena was the exact .125 leading-alternative branch.' if q=='2260' else 'Peres Jepchirchir was omitted from the five named branches; residual probability supplied no exact-truth credit.'})
assert all(v['forecasts'][q]==incoming[q]['forecast'] for q in a)
per={'accuracy':.262,'brier_skill_score':.143,'tw_score':1679.15}
assert math.isclose(per['tw_score']-1665.59,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.001)
sp=m/f'settlement_reconciliation_{DAY}.json';pp=m/f'post_transition_{DAY}.json';assert not sp.exists() and not pp.exists()
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'1665.59 -2.13 +20.81 -5.12 =1679.15 exactly on displayed increments.'}
sp.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August28 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':83,'covered':83,'resolved':169},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{sp.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
pp.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August 29, 2026 — opening reconciliation and imminent transfer review

One audited August28 transition used baseline SHA-256 `{bh}` after **20/20 pre-clock checks**. Opening state is **252 total / 83 active / 83 covered / 169 resolved**, official cumulative TW **1679.15**. No August29 forecast exists yet. The complete surviving overlay matches the frozen close.

q20480 returned **Al-Hilal**. Official scoring normalized this to the closing forecast's **Al Hilal .45**, yielding Brier **+.65** (exact normalized-label arithmetic +.65385) but TW **−2.13**. q2260 returned **Addisu Gobena .125**, Brier **+.21** (exact +.208125) and TW **+20.81**. q409386 returned omitted **Peres Jepchirchir**, Brier **−.05** (exact −.0484) and TW **−5.12**. These three qids are permanently excluded from active submissions. Displayed increments reconcile exactly: 1665.59 −2.13 +20.81 −5.12 = 1679.15.

Tomorrow's sole metadata flag is **q127253 (Gabriel Jesus)**. Also review q79046 for the scheduled August31 Villa–Arsenal match, q335239 for a named Ra'am second candidate, q875467 for completed pound-denominated fees and any material current-event developments. Metadata dates remain research prompts rather than automatic evidence.

**No August29 closing transition has been called.** Its own substantive audit and a fresh August30 baseline must pass before exactly one isolated clock call.
''',encoding='utf-8')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{pp.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':83,'covered':83,'resolved':169,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
