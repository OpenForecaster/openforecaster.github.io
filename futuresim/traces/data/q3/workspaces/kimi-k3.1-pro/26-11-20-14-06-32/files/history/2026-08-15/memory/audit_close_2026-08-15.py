"""Strict Aug15 close audit; no forecast/clock API. Freeze only all checks passing."""
from pathlib import Path
import json,hashlib,math,re,sys
from decimal import Decimal
m=Path(__file__).resolve().parent;w=m.parent;sys.path.insert(0,str(w))
from forecast_utils import validate_current_market
DAY='2026-08-15';TARGET='2026-08-16';PREV='2026-08-14'
v=validate_current_market(str(w),DAY);assert not v['errors'],v['errors']
a={str(r['qid']):r for r in v['active_rows']};resolved={str(r['qid']) for r in v['resolved_rows']}
led=json.loads((m/f'accepted_calls_{DAY}.json').read_text())
opening=json.loads((m/f'post_transition_{DAY}.json').read_text())
previous=json.loads((m/f'accepted_calls_{PREV}.json').read_text())
state=json.loads((m/'daily_review_state.json').read_text())
research=(m/f'RESEARCH_{DAY}.md').read_text();journal=(m/f'DAILY_{DAY}.md').read_text()
expath=w/'predictions'/f'{DAY}.json';xb=expath.read_bytes();exp=json.loads(xb)
xsha=hashlib.sha256(xb).hexdigest();calls=led['accepted_calls']
latest={str(x['qid']):x['outcomes'] for x in calls}
exmap={str(x['question_id']):x['outcomes'] for x in exp}
checks={}
def ck(name,value):checks[name]=bool(value)
incoming=set(opening['newly_resolved'])
expected_incoming={'113668','277746','40115','541001','764544','777991','985937'}
retained=set(led['reviewed_unchanged'])
ck('full_market_dimensions_and_coverage',len(v['rows'])==252 and len(a)==137 and len(resolved)==115 and len(v['forecasts'])==137 and set(a)==set(v['forecasts']) and not v['errors'])
ck('research_completed_and_final_reports_present',led['status']=='research_completed_pending_closing_audit' and led['parent_only_submission'] is True and all(d['status']=='final_report_received' for d in led['delegate_final_reports'].values()))
ck('exact_eight_accepted_forecast_calls',len(calls)==led['accepted_call_count']==led['unique_question_count']==8 and [x['call_index'] for x in calls]==list(range(1,9)) and all(x['accepted'] is True and x['current_export_version'] is True for x in calls))
ck('accepted_calls_exactly_match_active_titles',all(x['qid'] in a and x['title_at_submission']==a[x['qid']]['title'] and str(a[x['qid']]['is_resolved']).lower()=='false' for x in calls))
ck('export_exact_latest_unique_records',len(exp)==len(exmap)==len(latest)==8 and exmap==latest and set(exmap)<=set(a))
ck('immutable_export_hash_verified',xsha==led['current_export']['sha256'] and xsha in journal)
ck('all_current_updates_sourced_from_today',all(v['sources'][q]==f'predictions/{DAY}.json' and v['forecasts'][q]==p for q,p in exmap.items()))
ck('all_incoming_settlements_excluded',incoming==expected_incoming and incoming<=resolved and not incoming&set(a) and not incoming&set(exmap))
ck('full_overlay_replays_frozen_opening_except_updates',all(x['qid'] in incoming or x['qid'] in latest or v['forecasts'][x['qid']]==x['forecast'] for x in json.loads((m/f'pre_transition_{DAY}.json').read_text())['opening_records']))
ck('incoming_7_and_prior_108_reconcile_to_115',len(json.loads((m/f'pre_transition_{DAY}.json').read_text())['resolved_baseline'])==108 and len(expected_incoming)==7 and 108+7==len(resolved))
ck('sixteen_distinct_review_targets',len(latest)==8 and len(retained)==8 and not latest.keys()&retained and len(latest.keys()|retained)==led['targeted_review_count']==16 and (latest.keys()|retained)<=set(a))
ck('retained_records_are_current_inherited_not_today',all(v['sources'][q]!=f'predictions/{DAY}.json' for q in retained))
expected_titles={
'720221':'Who will win the 2026 Republican U.S. House primary featuring Florida incumbent Cory Mills?',
'163032':"Who will be appointed to succeed Pape Thiaw as head coach of Senegal's men's national football team by August 31, 2026?",
'845687':"Who will win Florida's 2026 Democratic primary for the U.S. Senate special election?",
'970733':'Who will President Donald Trump nominate in 2026 to succeed Marty Makary as FDA commissioner?',
'565579':"Which broad demand component will contribute most to Japan's quarter-on-quarter GDP growth in April–June 2026?",
'984539':'To which hospital will Pakistan’s Supreme Court order Imran Khan transferred for medical care in August 2026?',
'969395':'Who will win the 2026 St Jude Championship on the PGA Tour?',
'279786':'Which club will win the 2026 FA Community Shield?',
'616886':'Which country will win the 2026 Women’s Africa Cup of Nations?',
'260735':"Who will win the women's singles title at the 2026 Cincinnati Open?",
'372528':"Who will win the men's singles title at the 2026 Cincinnati Open?",
'418046':"If Daniil Medvedev loses a men's singles match at the 2026 Cincinnati Open, which player will defeat him?",
'225772':'Which club will sign Savinho from Manchester City during the summer 2026 transfer window?',
'770763':'Which club will sign Ezri Konsa from Aston Villa during the 2026 summer transfer window?',
'876325':'If Enzo Fernandez leaves Chelsea permanently during the 2026 summer transfer window, which club will sign him?',
'222955':"Which club will sign Ayyoub Bouaddi from Lille during the 2026 summer transfer window?"}
ck('every_review_target_exact_title',set(expected_titles)==latest.keys()|retained and all(a[q]['title']==t for q,t in expected_titles.items()))
forbidden={'','unknown','other','tbd','n/a','na','uncertain','none of the above'}
badshape=[];badnums=[];badsum=[];badnone=[]
for q,p in v['forecasts'].items():
 if not isinstance(p,dict) or not 1<=len(p)<=5 or any(not isinstance(k,str) or k.strip().lower() in forbidden for k in p):badshape.append(q)
 if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1 for x in p.values()):badnums.append(q)
 if not p or sum(Decimal(str(x)) for x in p.values())<=0 or sum(Decimal(str(x)) for x in p.values())>1:badsum.append(q)
 if 'None' in p and not re.search(r'[“\"]None[”\"]',a[q]['resolution_criteria'],re.I):badnone.append(q)
ck('outcome_names_probability_validity',not badshape and not badnums and not badsum)
ck('literal_none_only_explicit',not badnone and v['forecasts']['903565']=={'None':.98} and 'None' in a['903565']['resolution_criteria'])
ck('poll_is_not_primary_result',latest['720221']=={'Ryan Elijah':.740,'Cory Mills':.215,'Sarah Ulrich':.025,'Michael Johnson':.020} and all(s in research for s in ['929','Elijah **44**','Mills **27**','not an election result']))
ck('senegal_official_appointment_still_pending',latest['163032']['Patrick Vieira']==.860 and 'no official FSF appointment' in research and 'Omar Daf' in latest['163032'])
ck('fundraising_is_not_election_result',retained>={'845687'} and '$16.3m' in research and 'Vindman .770 / Nixon .230' in research)
ck('fda_search_no_nomination_not_outcome',retained>={'970733'} and 'No actual Trump nomination was found' in research)
ck('monthly_jcer_not_quarterly_components',retained>={'565579'} and 'JCER' in research and 'not the official April–June quarterly demand-component ranking' in research)
ck('hospital_petition_not_transfer_order',retained>={'984539'} and 'August 18' in research and 'not the same as a court-ordered hospital transfer' in research)
ck('golf_r3_and_rest_of_field',latest['969395']=={'Scottie Scheffler':.560,'Sungjae Im':.160,'Sam Burns':.145,'Jake Knapp':.050,'Tommy Fleetwood':.045} and sum(Decimal(str(x)) for x in latest['969395'].values())==Decimal('.960') and all(s in research for s in ['54-hole','Burns **−11/199 (62)**','Im **−11/199 (67)**','No genuine post-R3 odds board','R2 only']))
ck('shield_two_way_future_penalties',retained>={'279786'} and v['forecasts']['279786']=={'Arsenal':.52,'Manchester City':.48} and 'penalty shootout' in a['279786']['resolution_criteria'] and 'Sunday August 16' in research and 'remains future, 15:00 UK' in research)
ck('wafcon_future_and_suspension_not_double_counted',retained>={'616886'} and v['forecasts']['616886']=={'Malawi':.52,'Cameroon':.48} and 'The final remains future Sunday August 16' in research and 'not double-counted today' in research)
ck('wta_still_r2_all_five_alive',retained>={'260735'} and v['forecasts']['260735']=={'Aryna Sabalenka':.33,'Elena Rybakina':.215,'Iga Swiatek':.15,'Coco Gauff':.13,'Mirra Andreeva':.08} and 'No late-round bracket exists' in research)
ck('mens_title_eliminated_djokovic_removed',latest['372528']=={'Alexander Zverev':.245,'Ben Shelton':.14,'Taylor Fritz':.12,'Rafael Jodar':.085,'Felix Auger-Aliassime':.055} and 'Novak Djokovic' not in latest['372528'] and 'lost R2 to Thiago Agustín Tirante' in research and 'pending' in research and 'incomplete, overround, now-partly-stale board' in research)
ck('medvedev_no_actual_loss_and_correct_next_opponent',latest['418046']=={'Marco Trungelliti':.185,'Taylor Fritz':.13,'Ben Shelton':.125,'Rafael Jodar':.075,'Alexander Zverev':.075} and 'Hamad Medjedovic' not in latest['418046'] and 'No Medvedev loss had occurred' in research and 'pre-match withdrawal or walkover does not count' in a['418046']['resolution_criteria'])
ck('transfer_player_club_mapping_not_crossed',a['225772']['title'].find('Savinho')>=0 and a['770763']['title'].find('Konsa')>=0 and a['876325']['title'].find('Fernandez')>=0 and a['222955']['title'].find('Bouaddi')>=0)
ck('savinho_progress_not_official_completion',latest['225772']=={'Tottenham Hotspur':.86,'Arsenal':.01} and 'No official signing was found' in research and 'fixed fee/add-ons was missing' in research)
ck('konsa_near_done_claim_tempered_not_accepted_fee',retained>={'770763'} and v['forecasts']['770763']=={'Arsenal':.365,'Tottenham Hotspur':.0125,'Manchester United':.01,'Liverpool':.0075,'Manchester City':.0075} and 'Romano' in research and 'Without an accepted fee or official signing' in research)
ck('enzo_deadline_passed_but_window_not_closed',latest['876325']=={'Manchester City':.23,'Real Madrid':.03,'Paris Saint-Germain':.02,'Bayern Munich':.005} and 'no City offer arrived before' in research and 'remains open until September 1' in research and 'Stay' not in latest['876325'])
ck('bouaddi_advanced_confirmed_talks_not_done',late
[...truncated]