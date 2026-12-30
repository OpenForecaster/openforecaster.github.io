"""Document August 14 accepted calls; no market, predictions, forecast, or clock changes."""
from pathlib import Path
import json,csv,hashlib,sys
w=Path('/agent/workspace');m=w/'memory';sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-14';PREV='2026-08-13'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']}
assert len(a)==144 and len(v['resolved_rows'])==108 and len(v['forecasts'])==144
p=w/'predictions'/f'{DAY}.json';b=p.read_bytes();exp=json.loads(b)
exmap={str(x['question_id']):x['outcomes'] for x in exp}
order=['969395','777991','279786','764544','113668','40115','616886','225772','770763','260735','720221','260735']
assert len(order)==12 and len(set(order))==11
oldwomen={'Aryna Sabalenka':.295,'Iga Swiatek':.205,'Elena Rybakina':.18,'Coco Gauff':.145,'Mirra Andreeva':.09}
accepted=[]
for n,q in enumerate(order,1):
 outcomes=oldwomen if n==10 else exmap[q]
 accepted.append({'call_index':n,'qid':q,'title_at_submission':a[q]['title'],'outcomes':outcomes,'accepted':True,'current_export_version':n!=10,'reason_note':'Intermediate same-day refinement retained in ledger only' if n==10 else 'Current latest unique-qid export payload'})
latest={str(x['qid']):x['outcomes'] for x in accepted}
assert exmap==latest and len(exp)==len(exmap)==11 and set(exmap)<=set(a)
retained=['985937','277746','372528','541001','292136','876325','163032','970733']
assert not set(retained)&set(exmap)
# Check every retained and updated payload against the authoritative day-opening overlay.
op=json.loads((m/f'post_transition_{DAY}.json').read_text())
pre=json.loads((m/'pre_transition_2026-08-14.json').read_text())
opening={x['qid']:x['forecast'] for x in pre['opening_records']}
assert opening.pop('356699')=={'Mominul Haque':.34,'Tanzid Hasan':.275,'Najmul Hossain Shanto':.11,'Mushfiqur Rahim':.065,'Litton Das':.05}
assert set(opening)==set(a)
assert all(opening[q]==v['forecasts'][q] for q in retained)
assert all(v['sources'][q]==f'predictions/{DAY}.json' for q in exmap)
opening.update(exmap)
delta=[(q,opening.get(q),v['forecasts'].get(q)) for q in set(opening)|set(v['forecasts']) if opening.get(q)!=v['forecasts'].get(q)]
assert not delta and set(opening)==set(v['forecasts']),delta
assert '356699' not in v['forecasts'] and not set(exmap)&{'356699'}
led={
 'simulation_date':DAY,'status':'research_completed_pending_closing_audit',
 'evidence_cutoff':DAY,'parent_only_review':True,
 'scope':'Bounded targeted review of 19 qids, not fresh research on all 144 active questions.',
 'delegate_search_accounting':{'status':'no_delegate_calls_occurred','delegate_calls':0,'planning_file_only':'memory/aug14_delegates.txt'},
 'parent_search_calls':17,'search_budget_at_open':104,'final_observed_searches_remaining':87,'search_budget_units_consumed_today':17,'unreconciled_accounting_units':0,
 'accepted_call_count':12,'unique_question_count':11,'accepted_calls':accepted,
 'export_latest_per_qid':True,
 'same_day_refinement':{'qid':'260735','accepted_calls':[10,12],'intermediate_export_not_separately_retained':True,'current_export_outcomes':exmap['260735']},
 'reviewed_unchanged':retained,'targeted_review_count':len(set(order)|set(retained)),
 'deferred_no_new_evidence':sorted(set(a)-set(order)-set(retained)),
 'current_export':{'path':f'predictions/{DAY}.json','records':len(exp),'unique_qids':len(exmap),'sha256':hashlib.sha256(b).hexdigest()},
 'opening_record':f'memory/post_transition_{DAY}.json','opening_tw_score':op['performance_after_transition']['tw_score'],
 'incoming_settlements_excluded':['356699'],
 'date_rules':{'541001':'Literal August 19 full-day standings; metadata August 15 is not the event cutoff.','764544':'Deadliest by BNPB deaths through August 17; magnitude alone not decisive.','277746':'A withdrawal without an actual loss is void; Tirante matchup not yet played.'},
 'no_delegated_api':'No delegate calls of any kind were made August 14.',
 'clock_advanced_this_session':False,'deliberate_clock_advances_this_session':0,'opening_clock_executions':1,
 'research_notebook':f'memory/RESEARCH_{DAY}.md'
}
(m/f'accepted_calls_{DAY}.json').write_text(json.dumps(led,ensure_ascii=False,indent=2)+'\n')
journal=f'''# August 14, 2026 — daily review journal

## Opening and boundary

Opening reconciled **252 total / 144 active / 144 covered / 108 resolved**, cumulative TW-score **1062.38**, search counter **104**. q356699 resolved **Tanzid Hasan**, literal-key closing Brier +.33995 (displayed +.34), official TW contribution −7.71, assessed against frozen August 13 forecasts. q356699 is excluded from all today's submissions.

All evidence **no later than August 14**. This is a bounded **19-qid** targeted review: 11 unique updated and eight retained, not fresh research on all active questions. No delegates ran; `aug14_delegates.txt` is planning-only and is not a factual report or search-count source. No forecast/market/export file was edited by the parent.

## Accepted calls and precise dispositions

1. **969395** Scheffler .445/Im .1425/Hovland .135/Aberg .0775/Spieth .040: Scheffler leads by three at halfway after course-record 61; not final.
2. **777991** Walsh .475/Douglass .425/Harris .055/Manuel .025/Huske .020: Walsh and Douglass took the 50-free world record this summer (23.55/23.59); Harris's 100-free victory is not the target final.
3. **279786** Arsenal .52/Manchester City .48: normalized quoted trophy prices, with both teams' reported absences considered; match not played.
4. **764544** Central Sulawesi .83/East Nusa Tenggara .125/East Java .02/West Java .015/West Sumatra .01: new Flores/NTT M7.7 hazard but no confirmed BNPB death balance. Deadline is August 17, not current metadata.
5. **113668** Dern .657/Robertson .343: normalized quoted −218/+180 after all made weight; August 15 result not yet known.
6. **40115** Makhachev .755/Garry .245: near the normalized −360/+285 relationship; weigh-ins are not a fight result.
7. **616886** Malawi .52/Cameroon .48: actual finalists only; Malawi 12 scored vs Cameroon five, but Kadzere suspended and Sunday final is future.
8. **225772** Tottenham .84/Arsenal .015: £85m/€100m bid rejected, total assigned transfer mass reduced; rejection is not confirmation of a later signing.
9. **770763** Arsenal .365/Tottenham .0125/Manchester United .01/Liverpool .0075/Manchester City .0075: player preference and rejected £40m bid ≠ completed permanent signing.
10. **260735 intermediate** Sabalenka .295/Iga Swiatek .205/Rybakina .18/Gauff .145/Andreeva .09: accepted after withdrawals/draw check.
11. **720221** Mills .435/Ryan Elijah .51/Sarah Ulrich .03/Michael Johnson .025: Friday's direct DeSantis non-support negative and late uncertainty versus both polls' Mills leads; narrow Elijah favorite, no vote result implied.
12. **260735 latest** Sabalenka .330/Rybakina .215/Iga Swiatek .150/Gauff .130/Andreeva .080: +650 Rybakina quote shorter than +800 Swiatek, with +220 Sabalenka favorite. Odds excerpt is not a full normalized market.

The daily export retains only the latest q260735 payload, so **12 accepted calls become 11 unique qid records**. Exact title definitions and payload reconciliation verified.

## Freshly researched but retained

- **985937:** Ledecky .65/Pallister .29/Grimes .025/Fairweather .02/Cox .005; Pallister's 200 victory and 1500 gap are not the target 800 result.
- **277746:** Zverev .17/de Minaur .155/Tirante .09/Mensik .06/Landaluce .05. Djokovic–Tirante is not yet played and a withdrawal without defeating opponent is void.
- **372528:** Zverev .16/Djokovic .135/Auger-Aliassime .095/Medvedev .09/de Minaur .06. Djokovic +600 was close enough not to chase a partial futures excerpt.
- **541001:** Nashville .73/Miami .27. Nashville40/Miami38 with key availability issues; literal endpoint is the full August19 table, not August15 head-to-head or metadata.
- **292136:** England .67/India .24/Pakistan .055/Wales .015; Pool D is still at zero played games.
- **876325:** City .405/Real .05/PSG .02/Bayern .005; Enzo bids, deadlines and Rodri-dependence are not completed permanent transfers.
- **163032:** Vieira .56/Beye .115/Daf .07/Cissé .04/Diallo .01; Tuesday presentation scheduled but no name/official appointment announced.
- **970733:** Overton .365/Ferrara .24/Vacirca .2/Sharpless .04/Crowley .035; final exact FDA search returned no new nomination evidence.

No market field was used to infer results. Metadata versus literal-window differences, withdrawal conditions, incomplete bids, nominations, court petitions, future presentations, and scheduled finals were kept separate from actual outcomes.

## Verified export and search accounting

Immutable `{DAY}.json` read-back: **{len(exp)} unique qids / {len(exp)} records**, exact latest outcome equality for all qids. SHA-256 `{hashlib.sha256(b).hexdigest()}`. All **144 active** forecasts validate; q356699 absent. Updates {len(exmap)} + freshly reviewed retained {len(retained)} = **19 targets**. All remaining active qids retain their latest prior forecasts.

**17 parent requests**, opening **104** to last returned **87**: exactly 17 units, **zero unexplained**. No August14 delegate search was made.

Closing checks are pending. `clock_advanced_for_today_close=false`; zero deliberate closes so far. No frozen August15 baseline exists before all checks pass. No second opening advance occurred, and no August14 closing advance occurred during research.
'''
(m/f'DAILY_{DAY}.md').write_text(journal)
print(json.dumps({'status':'documented_not_yet_audited','active':len(a),'covered':len(v['forecasts']),'accepted_calls':12,'unique_updates':len(exmap),'retained':len(retained),'reviewed':19,'export_sha256':hashlib.sha256(b).hexdigest(),'searches_remaining':87,'clock_advanced_for_today_close':False},indent=2))
