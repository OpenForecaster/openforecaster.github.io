"""Reconcile the single authorized Aug15 close; no forecast or clock API."""
from pathlib import Path
import json,hashlib,math,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-16';PREV='2026-08-15'
pre=json.loads((m/f'pre_transition_{DAY}.json').read_text())
assert pre['target_opening_date']==DAY and pre['state']['active']==137 and pre['state']['resolved']==115
assert hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()=='6487b52d77a420020cff4681f404a86e49674642a452f4ba0222ce3259863fe5'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']):r for r in v['resolved_rows']}
opening={r['qid']:r for r in pre['opening_records']};new=set(opening)-set(a)
expected={'279786','616886','969395'}
assert new==expected and len(v['rows'])==252 and len(a)==len(v['forecasts'])==134 and len(res)==118
assert set(a)==set(v['forecasts']) and not new&set(v['forecasts'])
truth={'279786':'Arsenal','616886':'Cameroon','969395':'Scottie Scheffler'}
display_brier={'279786':.54,'616886':.46,'969395':.76}
tw={'279786':46.17,'616886':-10.67,'969395':36.66}
settled={}
for q in sorted(new):
 r=res[q];assert r['ground_truth']==truth[q]
 p=opening[q]['forecast'];assert truth[q] in p
 pt=p[truth[q]];b=2*pt-math.fsum(x*x for x in p.values())
 assert abs(b-display_brier[q])<=.005
 settled[q]={'title':r['title'],'truth':truth[q],'incoming_forecast':p,'forecast_source':opening[q]['forecast_source'],'scoring_key':truth[q],'exact_ground_truth_key_match':True,'literal_key_brier':b,'server_displayed_brier':display_brier[q],'server_tw_contribution':tw[q],'scoring_note':'Server sports distributions may display probabilities rounded for presentation; arithmetic here uses the frozen exact accepted outcomes.'}
led=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
assert led['status']=='audited_and_frozen_ready_for_one_transition'
assert led['pre_transition_baseline_sha256']==hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest()
led.update(clock_advanced_after_audit=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=134,post_resolved=118,post_score=1336.61,post_qids_resolved=sorted(new),clock_accounting='Exactly one August 15 close advanced to August 16 after 40 passing checks. No August 16 closing clock or new-day forecast call has occurred during this opening reconciliation.')
(m/f'accepted_calls_{PREV}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
with (m/f'DAILY_{PREV}.md').open('a') as f:f.write('\n## One controlled transition reconciled\n\nExactly one close advanced to August16: **134 active / 118 resolved**, TW-score **1336.61**. Newly settled qids: `279786` **Arsenal**, `616886` **Cameroon**, `969395` **Scottie Scheffler**. Literal frozen-baseline Brier calculations are **+.5392**, **+.4592**, and **+.75525**, consistent with displayed +.54, +.46 and +.76. Official TW contributions are +46.17, −10.67 and +36.66, totaling +72.16 to the previous 1264.45 baseline. The golf display rounds Burns/Fleetwood, but scoring validation uses the accepted exact .145/.045 values. All three are excluded from subsequent submissions. No second August16 transition is authorized.\n')
out={'simulation_date':DAY,'transition_verified':True,'official_result':'Day advanced to 2026-08-16.','counts':{'total':252,'active':134,'covered':134,'resolved':118},'frozen_pre_transition':f'memory/pre_transition_{DAY}.json','frozen_pre_transition_sha256':hashlib.sha256((m/f'pre_transition_{DAY}.json').read_bytes()).hexdigest(),'closing_audit':f'memory/final_audit_{PREV}.json','closing_audit_sha256':hashlib.sha256((m/f'final_audit_{PREV}.json').read_bytes()).hexdigest(),'newly_resolved':settled,'forecast_exclusions':sorted(new),'performance_after_transition':{'accuracy':.175,'brier_skill_score':.093,'tw_score':1336.61},'searches_remaining_at_opening':43,'no_forecast_calls_since_transition':True,'tomorrow_metadata_flags':['163032','292136','565579'],'metadata_flags_are_not_literal_cutoffs':True,'no_new_clock_call_before_today_close_audit':True,'deliberate_clock_advances_this_session':0,'snapshot_scope':'Opening-only; current-day research and forecasts occur later, after this frozen reconciliation. Rounded incoming TW contributions sum to 72.16 and exactly reconcile to the displayed 1336.61 cumulative TW-score.'}
(m/f'post_transition_{DAY}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
state=json.loads((m/'daily_review_state.json').read_text())
state.update(current_simulation_date=DAY,last_daily_completion_date=PREV,last_transition_date=DAY,last_review_date=None,deliberate_clock_advances_this_session=1)
state['days'][PREV].update(status='closed_and_transition_reconciled',clock_advanced=True,clock_advanced_for_today_close=True,deliberate_clock_advances=1,post_transition_record=f'memory/post_transition_{DAY}.json',post_active=134,post_resolved=118,post_score=1336.61)
state['days'][DAY]={'active_questions_at_start':134,'active_covered_at_start':134,'resolved_questions_at_start':118,'status':'opening_reconciled_research_pending','newly_resolved_incoming_qids':sorted(new),'clock_advanced_after_prior_audit':True,'opening_tw_score':1336.61,'opening_record':f'memory/post_transition_{DAY}.json','clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0,'metadata_flags':['163032','292136','565579'],'metadata_flags_are_not_literal_cutoffs':True}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (m/'SCORING_LESSONS.md').open('a') as f:f.write('\n## August 16 transition — three-event check\n\n- q279786 Arsenal .52 gives literal Brier +.5392 (displayed +.54) and TW +46.17. Penalty-inclusive criteria do not require knowing the shootout itself when the official resolved club is returned.\n- q616886 Cameroon .48 with Malawi .52 gives literal Brier +.4592 (displayed +.46), but TW −10.67. A mildly wrong favorite can still have a positive closing Brier when probabilities are close to balanced; do not rewrite a binary forecast to the winner merely because a preview leans that way. Earlier weaker daily forecasts remain part of the TW result.\n- q969395 Scheffler .56/Im .16/Burns .145/Knapp .05/Fleetwood .045 gives sum of squares .36475 and closing Brier +.75525 (displayed +.76), TW +36.66. The server’s narrative rounds Burns/Fleetwood to two decimals; do not overwrite accepted values or derive a false bookkeeping discrepancy from the display.\n- Three incoming TW contributions +46.17 −10.67 +36.66 = **72.16**, reconciling 1264.45 to **1336.61**.\n')
if (w/'predictions'/f'{DAY}.json').exists():
 assert json.loads((w/'predictions'/f'{DAY}.json').read_text())==[]
print(json.dumps({'simulation_date':DAY,'active':len(a),'covered':len(v['forecasts']),'resolved':len(res),'new_resolutions':{q:r['truth'] for q,r in settled.items()},'literal_briers':{q:r['literal_key_brier'] for q,r in settled.items()},'official_tw':1336.61,'searches_remaining_at_open':43,'tomorrow_flags':['163032','292136','565579'],'clock_advances_for_aug16_close':0},ensure_ascii=False,indent=2))
