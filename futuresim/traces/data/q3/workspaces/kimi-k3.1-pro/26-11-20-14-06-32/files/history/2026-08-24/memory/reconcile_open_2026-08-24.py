"""August24 opening reconciliation following one audited clock transition; no API calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-24';PREV='2026-08-23';H='c280a5f619db33cdded39191a61d25799a1a1504ae907c1117e663ff61b0947b'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']};state=json.loads((m/'daily_review_state.json').read_text())
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);h=hashlib.sha256(bb).hexdigest()
assert h==H and state['current_simulation_date']==PREV and state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==98 and len(resolved)==154 and not v['errors'] and set(a)==set(v['forecasts'])
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']};new=set(resolved)-old
expected={'388162':'Manchester City','461239':'Thailand','623398':'Brighton','964047':'Netherlands'}
server={'388162':(-.12,-11.81),'461239':(-.40,-17.34),'623398':(-.07,-7.33),'964047':(.19,19.46)}
assert len(incoming)==102 and len(old)==150 and new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
assert not (w/f'predictions/{DAY}.json').exists()
audit=json.loads((m/f'final_audit_{PREV}.json').read_text());assert audit['status']=='passed' and audit['timing']=='BEFORE any August23 closing clock call' and len(audit['check_results'])==28 and all(audit['check_results'].values())
assert hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()==base['forecast_overlay_audit_sha256']
settled=[]
for q,truth in expected.items():
 assert resolved[q]['ground_truth']==truth
 f=incoming[q]['forecast'];p=f.get(truth,0);literal=2*p-math.fsum(x*x for x in f.values());off,tw=server[q];assert round(literal,2)==off
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':p,'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':'Truth was a named club/country not represented in the five listed alternatives; residual mass is not an exact truth key.' if not p else 'Exact truth key present; displayed score agrees with frozen arithmetic at two decimals.'})
per={'accuracy':.242,'brier_skill_score':.133,'tw_score':1625.21}
assert math.isclose(per['tw_score']-1642.22,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.011)
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':h,'tw_reconciliation':'1642.22 -11.81 -17.34 -7.33 +19.46 =1625.20 displayed sum; official cumulative rounded TW is1625.21, a .01 rounding difference.','note':'Allan Elias, Lincoln and Hadjam outcomes were omitted real-world candidates with zero named-key mass, not unknown outcomes. Netherlands received .20. Do not treat five-outcome caps as candidate elimination or treat bounded absence as proof of the negative.'}
p=m/f'settlement_reconciliation_{DAY}.json';assert not p.exists();p.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE the Aug23 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':98,'covered':98,'resolved':154},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{p.name}','frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':h,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August24, 2026 — opening reconciliation and review

## One audited transition; four settlements

The August23 close passed **28/28 substantive checks before the clock**. One isolated authorized transition used `memory/pre_transition_{DAY}.json`, SHA-256 **{h}**. Opening state is **252 total / 98 active / 98 covered / 154 resolved**, accuracy **.242**, Brier **.133**, cumulative TW **1625.21**. No August24 forecast existed at opening.

|qid|Truth|Frozen truth-key probability|Literal Brier|Official|TW|
|---|---|---:|---:|---:|---:|
|388162|Manchester City|0 (residual .37)|−.1181|−.12|−11.81|
|461239|Thailand|0 (residual .19)|−.3967|−.40|−17.34|
|623398|Brighton|0 (residual .59)|−.0733|−.07|−7.33|
|964047|Netherlands|.200|+.1946|+.19|+19.46|

The rounded individual contributions sum **−17.02**, while rounded cumulative TW changes **−17.01**, from 1642.22 to **1625.21**. Preserve the rounding distinction. The four qids are permanently excluded from submission; residual probability is not a named `Other` answer and did not protect the true key score.

Three outcomes were omitted named clubs/countries despite ordinary real-world plausibility: **Manchester City, Thailand and Brighton**. The lesson from the earlier omitted Hezbollah candidate applies: a five-outcome cap must not be mistaken for a closed candidate set. Bounded no-hit searches are not proof of nonexistence elsewhere. These failures warrant a lookback through the full within-cutoff corpus and event-specific candidate checks, not simply favoring whichever forecast was already on file.

**The August23 close is complete. No August24 closing transition has been called.** Research will first cover the five August25 flags (`277370, 53266, 772246, 874244, 903529`) and material developments elsewhere. Another transition requires a fresh substantive close audit, frozen August25 baseline and exactly one isolated clock call.
''')
state['current_simulation_date']=DAY;state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY);state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/pre_transition_{DAY}.json','source_frozen_baseline_sha256':h,'post_transition_record':f'memory/post_transition_{DAY}.json','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':98,'covered':98,'resolved':154,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
