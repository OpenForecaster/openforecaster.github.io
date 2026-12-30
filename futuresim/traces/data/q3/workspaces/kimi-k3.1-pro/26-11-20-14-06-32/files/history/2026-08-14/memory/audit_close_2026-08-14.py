"""Strict August 14 close audit. No forecast or clock API. Freeze only if every check passes."""
from pathlib import Path
import json,hashlib,math,re,sys
from decimal import Decimal
m=Path(__file__).resolve().parent;w=m.parent;sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-14';TARGET='2026-08-15';PREV='2026-08-13'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};res={str(r['qid']) for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text());opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text());state=json.loads((m/'daily_review_state.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
expath=w/'predictions'/f'{DAY}.json';xb=expath.read_bytes();exp=json.loads(xb)
xsha=hashlib.sha256(xb).hexdigest();calls=led['accepted_calls'];latest={str(x['qid']):x['outcomes'] for x in calls}
exmap={str(x['question_id']):x['outcomes'] for x in exp}
checks={}
def ck(k,value):checks[k]=bool(value)
ck('market_dimensions_and_full_coverage',len(v['rows'])==252 and len(a)==144 and len(res)==108 and len(v['forecasts'])==144 and set(a)==set(v['forecasts']) and not v['errors'])
ck('ledger_research_finished_before_audit',led['status']=='research_completed_pending_closing_audit' and led['parent_only_review'] is True)
ck('all_twelve_accepted_calls',len(calls)==led['accepted_call_count']==12 and [x['call_index'] for x in calls]==list(range(1,13)) and all(x['accepted'] is True for x in calls))
ck('accepted_calls_match_current_exact_titles',all(x['qid'] in a and x['title_at_submission']==a[x['qid']]['title'] for x in calls))
ck('export_exact_latest_per_qid',len(exp)==len(exmap)==len(latest)==led['unique_question_count']==11 and exmap==latest and set(exmap)<=set(a))
ck('all_current_updates_from_correct_date_export',all(v['forecasts'][q]==p and v['sources'][q]==f'predictions/{DAY}.json' for q,p in exmap.items()))
ck(' Twelve_calls_with_one_same_day_women_refinement'.strip(),led['same_day_refinement']['qid']=='260735' and led['same_day_refinement']['accepted_calls']==[10,12] and calls[9]['qid']==calls[11]['qid']=='260735' and calls[9]['outcomes']!=calls[11]['outcomes'] and not calls[9]['current_export_version'] and calls[11]['current_export_version'] and exmap['260735']==calls[11]['outcomes'])
ck('export_hash_and_no_edit_to_immutable_files',xsha=='0a2767d7112b8eba4597a5d37825d81ca5c62fcb433736f1cbbce116f4ac16cb'==led['current_export']['sha256'] and xsha in journal)
settled=set(opening['newly_resolved'])
ck('incoming_settlement_excluded',settled=={'356699'} and settled<=res and not settled&set(a) and not settled&set(exmap))
retained=set(led['reviewed_unchanged'])
ck('nineteen_targets_disjoint',len(retained)==8 and not set(latest)&retained and len(set(latest)|retained)==led['targeted_review_count']==19 and (set(latest)|retained)<=set(a) and not (set(latest)|retained)&res)
expected_titles={
'969395':"Who will win the 2026 St Jude Championship on the PGA Tour?",
'777991':"Who will win the women's 50m freestyle at the 2026 Pan Pacific Swimming Championships?",
'985937':"Who will win the women's 800m freestyle at the 2026 Pan Pacific Swimming Championships?",
'279786':"Which club will win the 2026 FA Community Shield?",
'764544':"Which Indonesian province will be struck by the country's deadliest earthquake between January 1 and August 17, 2026?",
'113668':"Who will leave UFC 330 as the UFC women's strawweight champion?",
'40115':"Who will win the welterweight championship main event at UFC 330?",
'616886':"Which country will win the 2026 Women’s Africa Cup of Nations?",
'225772':"Which club will sign Savinho from Manchester City during the summer 2026 transfer window?",
'770763':"Which club will sign Ezri Konsa from Aston Villa during the 2026 summer transfer window?",
'260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
'372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
'277746':"If Novak Djokovic loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'720221':"Who will win the 2026 Republican U.S. House primary featuring Florida incumbent Cory Mills?",
'541001':"Which club will lead Major League Soccer's Eastern Conference at the end of play on August 19, 2026?",
'292136':"Which country will finish top of Pool D at the 2026 men's Hockey World Cup?",
'876325':"If Enzo Fernandez leaves Chelsea permanently during the 2026 summer transfer window, which club will sign him?",
'163032':"Who will be appointed to succeed Pape Thiaw as head coach of Senegal's men's national football team by August 31, 2026?",
'970733':"Who will President Donald Trump nominate in 2026 to succeed Marty Makary as FDA commissioner?"}
ck('every_target_exact_title',set(expected_titles)==set(latest)|retained and all(a[q]['title']==t for q,t in expected_titles.items()))
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if not p or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if 'None' in p and not re.search(r'[“\"]None[”\"]',a[q]['resolution_criteria'],re.I):badnone.append(q)
ck('outcome_names_probability_validity',not badshape and not badnums and not badsum)
ck('literal_none_only_explicit',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'])
ck('frozen_opening_replay_except_authorized_updates',all(x['qid'] in res or x['qid'] in set(latest) or v['forecasts'][x['qid']]==x['forecast'] for x in json.loads((m/'pre_transition_2026-08-14.json').read_text())['opening_records']))
ck('golf_halfway_not_final',latest['969395']=={'Scottie Scheffler':.445,'Sungjae Im':.1425,'Viktor Hovland':.135,'Ludvig Aberg':.0775,'Jordan Spieth':.04} and sum(Decimal(str(x)) for x in latest['969395'].values())==Decimal('.84') and 'three-shot lead' in research and 'not the tournament result' in research)
ck('pan_pac_event_differentiation',latest['777991']['Gretchen Walsh']==.475 and latest['777991']['Kate Douglass']==.425 and '23.55 and 23.59' in research and "does not make Harris's 100-free result the target 50-free final" in research and retained>={'985937'} and '2.53 seconds behind' in research and 'not in the target 800' in research)
ck('earthquake_bnpb_vs_magnitude_window',latest['764544']=={'Central Sulawesi':.83,'East Nusa Tenggara':.125,'East Java':.02,'West Java':.015,'West Sumatra':.01} and '21:58 GMT August 14' in research and 'no confirmed BNPB official fatality/damage balance' in research and 'magnitude alone is insufficient' in research and '2026-08-17' in a['764544']['resolution_criteria'])
ck('ufc_fights_future_and_derived_odds',latest['113668']=={'Mackenzie Dern':.657,'Gillian Robertson':.343} and latest['40115']=={'Islam Makhachev':.755,'Ian Machado Garry':.245} and '.6575/.3425' in research and '.7509/.2491' in research and 'weigh-ins are not results' in research and a['113668']['resolution_date']=='2026-08-15' and a['40115']['resolution_date']=='2026-08-15')
ck('wafcon_future_final_and_suspension',latest['616886']=={'Malawi':.52,'Cameroon':.48} and all(x in research for x in ['Sunday August 16 in Rabat','Rose Kadzere','expressly lacked available odds','No final has been played']))
ck('community_shield_penalties_included_and_prices',latest['279786']=={'Arsenal':.52,'Manchester City':.48} and abs((5/9)/(5/9+20/39)-.52)<.00001 and 'incl' in a['279786']['resolution_criteria'].lower() and 'penalty' in a['279786']['resolution_criteria'].lower())
ck('cincinnati_latest_order_and_partial_price_caution',latest['260735']=={'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08} and latest['260735']['Elena Rybakina']>latest['260735']['Iga Swiatek'] and 'Sabalenka +220, Elena Rybakina +650, Iga Swiatek +800' in research and 'not a complete, vig-free model' in research and retained>={'372528'} and 'Djokovic +600' in research)
ck('conditional_djokovic_actual_loss_only',retained>={'277746'} and 'Thiago Agustin Tirante' in v['forecasts']['277746'] and 'withdraws without losing' in a['277746']['resolution_criteria'] and 'No Djokovic loss or title result had occurred' in research)
ck('mls_literal_full_aug19_table',retained>={'541001'} and 'after all matches dated August 19, 2026' in a['541001']['resolution_criteria'] and 'Nashville 40 points' in research and 'Inter Miami 38' in research and 'meeting remained future' in research and 'not August15 head-to-head or metadata' in journal)
ck('hockey_zero_played_future_fixtures',retained>={'292136'} and v['forecasts']['292136']=={'England':.67,'India':.24,'Pakistan':.055,'Wales':.015} and 'zero played points' in research and 'not results' in research)
ck('transfers_uncompleted_not_stay_placeholders',latest['225772']=={'Tottenham Hotspur':.84,'Arsenal':.015} and latest['770763']=={'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075} and retained>={'876325'} and sum(Decimal(str(x)) for x in latest['225772'].values())==Decimal('.855') and sum(Decimal(str(x)) for x in latest['770763'].values())==Decimal('.4025') and 'bid was rejected' in research and 'No invented' in research and 'Stay' not in v['forecasts']['876325'] and 'Other' not in v['forecasts']['876325'])
ck('florida_update_not_vote_result',latest['720221']=={'Cory Mills':.435,'Ryan Elijah':.51,'Sarah Ulrich':.03,'Michael Johnson':.025} and all(x in research for x in ['Mills 28.3 / Elijah 22.0','Mills 29.5 / Elijah 13.9','I do
[...truncated]