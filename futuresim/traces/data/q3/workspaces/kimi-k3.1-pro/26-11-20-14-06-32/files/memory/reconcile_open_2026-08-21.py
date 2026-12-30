"""Opening Aug21 reconciliation after one authorized transition; zero API calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-21';PREV='2026-08-20'
v=validate_current_market(str(w),DAY);a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
state=json.loads((m/'daily_review_state.json').read_text());bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb)
assert hashlib.sha256(bb).hexdigest()=='155d72aaa1f8b5f3da3de466fe35ad52e82261e3e56ef7ce338e5ba9c4dc0bb1'
assert state['current_simulation_date']==PREV and state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==114 and len(resolved)==138 and not v['errors'] and set(a)==set(v['forecasts'])
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']};new=set(resolved)-old
expected={'248237':'Manchester United','767460':'Tottenham Hotspur'};server={'248237':(.80,50.38),'767460':(-.02,-1.45)}
assert len(incoming)==116 and len(old)==136 and new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
assert not (w/f'predictions/{DAY}.json').exists()
settled=[]
for q,truth in expected.items():
 assert resolved[q]['ground_truth']==truth
 f=incoming[q]['forecast'];p=f[truth];literal=2*p-math.fsum(x*x for x in f.values());off,tw=server[q]
 assert round(literal,2)==off
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key':p,'literal_closing_brier':literal,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source']})
per={'accuracy':.222,'brier_skill_score':.119,'tw_score':1540.09}
assert math.isclose(per['tw_score']-1491.16,math.fsum(x['server_tw_contribution'] for x in settled))
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':hashlib.sha256(bb).hexdigest(),'tw_reconciliation':'1491.16 +50.38 -1.45 =1540.09 at displayed precision','note':'Both exact truth keys matched. Tool narrative rounded .055 to .06 and .025 to .03; immutable exact frozen probabilities drive arithmetic.'}
p=m/f'settlement_reconciliation_{DAY}.json';assert not p.exists();p.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE the Aug20 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':114,'covered':114,'resolved':138},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{p.name}','frozen_baseline':f'memory/pre_transition_{DAY}.json','frozen_baseline_sha256':hashlib.sha256(bb).hexdigest(),'no_current_day_forecasts_at_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
journal=f'''# August 21, 2026 — opening reconciliation and review

## One audited transition; two new club-transfer settlements

The August 20 close passed **37/37 substantive checks before the clock**. One isolated authorized transition used `memory/pre_transition_{DAY}.json`, SHA-256 `{hashlib.sha256(bb).hexdigest()}`. Opening state is **252 total / 114 active / 114 covered / 138 resolved**, accuracy **.222**, Brier **.119**, cumulative TW **1540.09**. No August 21 forecasts have been made at this opening snapshot.

|qid|Truth|Frozen exact truth probability|Literal closing Brier|Official|TW|
|---|---|---:|---:|---:|---:|
|248237|Manchester United|0.56|+0.8027500|+0.80|+50.38|
|767460|Tottenham Hotspur|0.02|-0.0194500|-0.02|-1.45|

The official contributions reconcile **1491.16 + 50.38 - 1.45 = 1540.09** exactly at displayed precision. The service narrative rounds the other exact probabilities, so all scoring calculations use the immutable frozen inputs. These two qids are excluded from all future submission calls.

Manchester United's credible bid, personal terms and confidence justified increasing the transfer branch from .06 to .56, rather than either freezing against negotiations or pretending the bid already completed the signing. The resulting +50.38 TW is far below an early near-certain correct prediction because the previously stale distribution covered many prior days. Material evidence warrants prompt probability movement, not just correctness on the last day. Marmoush → Tottenham was the event outcome despite squad-planning language; mass remains necessary for tails on conditional transfer questions.

All current article research will exclude publication dates later than **2026-08-21**, including future-dated headlines physically present in the new directory. Metadata resolution dates are review priorities, not evidence of events. The six August 22 flags are `187330, 48050, 720892, 72132, 97251, 974146`; Cincinnati rounds, near-term races and source-specific political/medical questions are additional priorities.

**The August 20 close is complete. No August 21 closing transition has been called.** A later transition requires a full substantive close audit, a new frozen August 22 baseline, and exactly one isolated clock call.
'''
p=m/f'DAILY_{DAY}.md';assert not p.exists();p.write_text(journal)
state['current_simulation_date']=DAY
state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/pre_transition_{DAY}.json','post_transition_record':f'memory/post_transition_{DAY}.json','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':114,'covered':114,'resolved':138,'settled':settled,'performance':per,'no_new_day_forecasts':True},ensure_ascii=False,indent=2))
