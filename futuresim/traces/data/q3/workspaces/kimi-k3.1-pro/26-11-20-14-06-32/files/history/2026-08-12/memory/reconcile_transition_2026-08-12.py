"""Read-only market reconciliation after the sole authorized August 12 transition."""
from pathlib import Path
import csv,json,hashlib,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
pre=json.loads((m/'pre_transition_2026-08-12.json').read_text())
assert pre['target_opening_date']=='2026-08-12' and pre['state']['active']==153
v=validate_current_market(str(w),'2026-08-12');assert not v['errors']
with (w/'market.csv').open() as f:rows=list(csv.DictReader(f))
act={r['qid']:r for r in rows if r['is_resolved']=='False'};res={r['qid']:r for r in rows if r['is_resolved']=='True'}
opening={r['qid']:r for r in pre['opening_records']}
new=[q for q in opening if q not in act]
server={'422179':(26.57,.27),'459381':(-2.07,.73),'604201':(8.13,.99),'628038':(-8.94,-.09),'754377':(-25.55,-.97),'882554':(44.64,.28)}
assert set(new)==set(server)=={'422179','459381','604201','628038','754377','882554'}
assert len(rows)==252 and len(act)==len(v['forecasts'])==147 and set(act)==set(v['forecasts']) and len(res)==105
assert not set(new)&set(v['forecasts'])
records={}
for q in new:
 r=res[q];p=opening[q]['forecast'];truth=r['ground_truth'];pt=p.get(truth,0)
 records[q]={'qid':q,'title':r['title'],'truth':truth,'incoming_forecast':p,'incoming_forecast_source':opening[q]['forecast_source'],'literal_name_brier_if_truth_is_unmapped':2*pt-sum(x*x for x in p.values()),'truth_name_exact_match':truth in p,'server_tw_contribution':server[q][0],'server_displayed_brier':server[q][1]}
records['882554']['server_supported_alias']='Scorer assigned judicial value to returned Judiciary: displayed +.28 is consistent with incoming Judicial branch .305, not literal zero matching. Preserve distinction between scoring label normalization and semantic category assessment.'
records['754377']['naming_failure']='Returned Group stage not in forecast keys. Phase One .985 did not protect score: displayed -.97. Inspect active question option/accepted format and canonical phase terminology; never assume an unobserved lexical alias.'
records['628038']['scoring_note']='Truth exactly equals named Cameroon, Malawi key carrying .11. Literal standard calculation is -.0922, consistent with server displayed -.09 when rounded.'
prev=json.loads((m/'accepted_calls_2026-08-11.json').read_text());prev.update(clock_advanced_after_audit=True,deliberate_clock_advances=1,post_transition_record='memory/post_transition_2026-08-12.json',post_active=147,post_resolved=105,post_score=1133.46)
(m/'accepted_calls_2026-08-11.json').write_text(json.dumps(prev,ensure_ascii=False,indent=2)+'\n')
out={'simulation_date':'2026-08-12','transition_verified':True,'official_result':'Day advanced to 2026-08-12.','counts':{'total':252,'active':147,'covered':147,'resolved':105},'frozen_pre_transition':'memory/pre_transition_2026-08-12.json','frozen_pre_transition_sha256':hashlib.sha256((m/'pre_transition_2026-08-12.json').read_bytes()).hexdigest(),'closing_audit':'memory/final_audit_2026-08-11.json','closing_audit_sha256':hashlib.sha256((m/'final_audit_2026-08-11.json').read_bytes()).hexdigest(),'newly_resolved':records,'forecast_exclusions':sorted(set(prev.get('resolved_qids_not_resubmitted',[]))|set(new)),'performance_after_transition':{'accuracy':.151,'brier_skill_score':.074,'tw_score':1133.46},'server_tw_delta':42.78,'opening_search_calls_remaining':330,'no_forecast_calls_since_transition':True,'snapshot_scope':'Opening-only state before any August 12 forecast calls. Opening flags are not current-day close counters. Server TW deltas are taken directly from official transition output; do not sum per-question contributions as if they were independent daily deltas.','next_metadata_resolution_alert':sorted(q for q in act if act[q]['resolution_date']<='2026-08-13'),'literal_calendar_alert':{'229258':'Canadian Open: live result reporting required','311120':'RFEF host announcement on August 13 agenda, not merely reported favorites','604201':'Already resolved Oman; do not resubmit even though title date is August 13'},'naming_and_closing_alerts':{'754377':'Group stage did not match Phase One despite semantic similarity; review canonical wording on active forecasts.','882554':'Judiciary did appear to score against Judicial branch, so exact name matching is not a universal scoring rule; server output controls realized scores.','628038':'Truth Cameroon, Malawi carried .11 incoming; Algeria and Morocco are no longer possible finalists. Update active q616886 only to actual finalists.'},'no_new_clock_call_before_today_close_audit':True,'deliberate_clock_advances_this_session':0}
(m/'post_transition_2026-08-12.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
state=json.loads((m/'daily_review_state.json').read_text());state['current_simulation_date']='2026-08-12';state['last_daily_completion_date']='2026-08-11';state['last_transition_date']='2026-08-12';state['days']['2026-08-12']={'active_questions_at_start':147,'active_covered_at_start':147,'resolved_questions_at_start':105,'status':'opening_reconciled_research_in_progress','newly_resolved_incoming_qids':sorted(new),'clock_advanced_after_prior_audit':True,'opening_tw_score':1133.46,'opening_record':'memory/post_transition_2026-08-12.json','clock_advanced_for_today_close':False,'deliberate_clock_advances_today':0}
(m/'daily_review_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'active':len(act),'covered':len(v['forecasts']),'resolved':len(res),'newly_resolved':new,'tw_score':1133.46,'searches_remaining':330,'literal_name_scores':{q:round(records[q]['literal_name_brier_if_truth_is_unmapped'],6) for q in new}},indent=2))
