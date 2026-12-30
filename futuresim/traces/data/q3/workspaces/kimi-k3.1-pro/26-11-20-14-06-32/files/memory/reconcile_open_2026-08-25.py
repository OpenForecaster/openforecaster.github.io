"""August25 opening reconciliation after exactly one authorized August24 transition; no API calls."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-25';PREV='2026-08-24';H='fd1e7fe8a7e2981978b3b82788750d18ea9c1cc3114f0e51a74575b23ac6063e'
v=validate_current_market(str(w),DAY)
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']):r for r in v['resolved_rows']}
assert len(v['rows'])==252 and len(a)==len(v['forecasts'])==93 and len(resolved)==159 and not v['errors'] and set(a)==set(v['forecasts'])
state=json.loads((m/'daily_review_state.json').read_text());assert state['current_simulation_date']==PREV
assert state['days'][PREV]['single_isolated_next_day_authorized'] and not state['days'][PREV]['clock_advanced_for_today_close']
bp=m/f'pre_transition_{DAY}.json';bb=bp.read_bytes();base=json.loads(bb);bh=hashlib.sha256(bb).hexdigest();assert bh==H
incoming={str(x['qid']):x for x in base['opening_records']};old={str(x['qid']) for x in base['resolved_baseline']}
assert len(incoming)==98 and len(old)==154 and len(base['opening_records'])==98
assert base['forecast_overlay_audit_sha256']==hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest()
aud=json.loads((m/f'final_audit_{PREV}.json').read_text());assert aud['status']=='passed' and len(aud['check_results'])==28 and all(aud['check_results'].values())
assert not (w/f'predictions/{DAY}.json').exists()
expected={'277370':'Europa League','53266':'Bruno Fernandes','772246':'Patten and Siniakova','874244':'John Ratcliffe','903529':'Pennsylvania'}
server={'277370':(-.86,24.18),'53266':(.91,81.08),'772246':(-.02,-.31),'874244':(-.28,-47.87),'903529':(-.10,-9.77)}
new=set(resolved)-old;assert new==set(expected) and set(incoming)==set(a)|new and new.isdisjoint(v['forecasts'])
settled=[]
for q,truth in expected.items():
 assert resolved[q]['ground_truth']==truth
 f=incoming[q]['forecast'];s2=math.fsum(x*x for x in f.values());literal=2*f.get(truth,0)-s2;off,tw=server[q]
 note='';alternate=None
 if q=='277370':
  alternate=2*f['UEFA Europa League']-s2
  assert round(alternate,2)==off
  note='Returned short truth Europa League differs from accepted UEFA Europa League .035. Literal exact-key arithmetic is -.93245; with credit for that accepted standard-name probability, arithmetic is -.86245. Official -.86 is consistent with credit. This is an observed short-label correspondence, not a universal alias rule.'
 else:
  assert round(literal,2)==off
  note='Exact truth key present.' if truth in f else 'True outcome was omitted as a named key; residual is not an exact answer and receives zero literal truth-key probability.'
 settled.append({'qid':q,'title':resolved[q]['title'],'truth':truth,'closing_forecast':f,'top_outcome':max(f,key=f.get),'exact_truth_key_probability':f.get(truth,0),'literal_closing_brier':literal,'standard_name_credit_brier_if_applicable':alternate,'server_displayed_brier':off,'server_tw_contribution':tw,'frozen_forecast_source':incoming[q]['forecast_source'],'label_note':note})
per={'accuracy':.246,'brier_skill_score':.132,'tw_score':1672.52}
assert math.isclose(per['tw_score']-1625.21,math.fsum(x['server_tw_contribution'] for x in settled),abs_tol=.011)
ser={'simulation_date':DAY,'newly_resolved':settled,'official_performance_after_transition':per,'frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'tw_reconciliation':'1625.21 +24.18 +81.08 -.31 -47.87 -9.77 =1672.52.','note':'Four true outcomes were not exact standard-name keys. One is an observed UEFA short-label correspondence; Patten and Siniakova, John Ratcliffe and Pennsylvania were omitted real candidates. No residual is treated as retroactive credit.'}
p=m/f'settlement_reconciliation_{DAY}.json';assert not p.exists();p.write_text(json.dumps(ser,ensure_ascii=False,indent=2)+'\n')
post={'simulation_date':DAY,'transition_source':f'memory/accepted_calls_{PREV}.json','closing_audit_timing':'BEFORE any August24 closing clock call','premature_clock_event':False,'market_after_transition':{'total':252,'active':93,'covered':93,'resolved':159},'performance_after_transition':per,'forecast_exclusions':sorted(new),'settlement_reconciliation':f'memory/{p.name}','frozen_baseline':f'memory/{bp.name}','frozen_baseline_sha256':bh,'no_current_day_forecasts_at_opening_snapshot':True,'market_sha256_at_opening':hashlib.sha256((w/'market.csv').read_bytes()).hexdigest(),'no_second_clock_call':True}
p=m/f'post_transition_{DAY}.json';assert not p.exists();p.write_text(json.dumps(post,ensure_ascii=False,indent=2)+'\n')
(m/f'DAILY_{DAY}.md').write_text(f'''# August 25, 2026 — opening reconciliation and review

## One audited transition; five settlements

The August24 close passed **28/28 substantive checks before the clock**. One isolated authorized transition used `memory/pre_transition_{DAY}.json`, SHA-256 `{bh}`. Opening state is **252 total / 93 active / 93 covered / 159 resolved**, accuracy **.246**, Brier **.132**, cumulative TW **1672.52**. No August25 forecast existed at opening. The five truth contributions sum exactly to **47.31**, reconciling 1625.21 to 1672.52.

Bruno Fernandes was exact at `.73`, literal Brier +.908375 and official +.91. Celtic returned the short label **Europa League** against standard-name `UEFA Europa League .035`; literal exact-key Brier −.93245, standard-name credit calculation −.86245 and official −.86 must be preserved separately. The shock second-leg reversal makes the late .965 first-leg extrapolation too confident despite the positive cumulative contribution. Patten–Siniakova, John Ratcliffe and Pennsylvania were genuinely absent named keys, not no-event branches covered by residual probability.

The next metadata flags are **588637 (Nicolas Jackson)** and **834692 (Xi Middle East travel)**. They are review prompts, not completed signing/travel results. The five foregoing qids are permanently excluded from forecast submissions. **No August25 closing transition has been called.** Any later transition must have its own substantive audit and frozen August26 baseline.
''')
state['current_simulation_date']=DAY
state['days'][PREV].update(status='transition_completed_opening_reconciled',clock_advanced_for_today_close=True,deliberate_clock_advances_today=1,transition_completed_to=DAY)
state['days'][DAY]={'status':'opening_reconciled_targeted_research_in_progress','accepted_api_calls':0,'unique_update_qids':[],'reviewed_unchanged':[],'clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'source_frozen_baseline':f'memory/{bp.name}','source_frozen_baseline_sha256':bh,'post_transition_record':f'memory/{p.name}','no_second_clock_call':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'opened':DAY,'active':93,'covered':93,'resolved':159,'settled':settled,'performance':per},ensure_ascii=False,indent=2))
