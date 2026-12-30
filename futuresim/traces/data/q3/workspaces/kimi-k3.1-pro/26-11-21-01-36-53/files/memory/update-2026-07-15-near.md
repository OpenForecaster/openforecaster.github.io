# July 15 near-term/events review

Evidence cutoff **2026-07-15 inclusive**. I used only `mcp__forecast__search_news` for current-news evidence (no native web) and used the local priority file only for leads. I checked the exact criteria/current row for all 23 active qids; every row remained `is_resolved=False` with blank ground truth. Latest-wins lineage across all 21 `/agent/workspace/predictions/*.json` files through July 14 superseded `my_prediction`. No pre-existing July 15 scoped forecast was duplicated.

**Final result including targeted follow-up: 23/23 unique scoped questions reviewed; 3 materially updated (q927657, q817209, q149811); 20 final deliberate no-ops; 23 targeted MCP searches returning 138 chunks (base run 18/103 plus q149811 follow-up 5/35); 3 accepted submissions; 0 failed/duplicate submissions; 0 submission conflicts; 0 resolved/out-of-scope submissions.** Each accepted call used one active bare numeric qid and five real outcomes with sum <=1. No age-only, event-absence-from-zero-results, placeholder or exhaustive residual write occurred. No `next_day`, Git, parent close or market/prediction manual edit occurred.

## Accepted revision 1 — q927657 Syria National Security Bureau

Previous (June 24), sum **0.830**, residual **0.170**:
```json
{"Anas Khattab":0.46,"Hussein al-Salama":0.17,"Abdul Qader al-Tahhan":0.12,"Murhaf Abu Qasra":0.055,"Maher al-Sharaa":0.025}
```
Accepted July 15, sum **0.900**, residual **0.100**:
```json
{"question_id":"927657","outcomes":{"Hussein al-Salama":0.8,"Anas Khattab":0.055,"Abdul Qader al-Tahhan":0.035,"Maher al-Sharaa":0.005,"Murhaf Abu Qasra":0.005}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 927657: {'Hussein al-Salama': 0.8, 'Anas Khattab': 0.055, 'Abdul Qader al-Tahhan': 0.035, 'Maher al-Sharaa': 0.005, 'Murhaf Abu Qasra': 0.005}"}
```

The National, visibly updated **July 15 17:50**, reports Abdulqader al-Tahhan replacing Hussein al-Salama as General Intelligence chief and al-Salama moving to head national security: https://www.thenationalnews.com/news/mena/2026/07/15/syria-security-al-shara-tahhan/. Independent Arabia, **July 15 18:18**, specifically says al-Salama was appointed head of **جهاز الأمن القومي** (National Security Bureau/apparatus), while al-Tahhan heads the General Intelligence Administration: https://www.independentarabia.com/node/653499/سياسة/متابعات/ترتيب-بيت-الاستخبارات-السورية-ما-علاقة-خلية-تفجير-7-يوليو؟. July 14/15 Arabic reports likewise name Hussein Abdullah al-Salama in this new role; one relay describes the expected formal designation as **director of the National Security Administration**, not General Intelligence: https://nabd.com/s/175323676-ba0a54/الشرع-يعيّن-اللواء-طحان-رئيساً-لجهاز-المخابرات-السورية.

This is a direct office-specific reshuffle, not the unrelated chemical-officer arrest analogue. Hussein therefore rises decisively; al-Tahhan falls because his reported appointment is the different General Intelligence post. Interior Minister Anas Khattab remains a smaller succession/reshuffle possibility, not the reported appointee. New deputy/security appointees such as Dhirar al-Shamlan do not meet the target office and were not added.

**No qualifying SANA/official Syrian announcement was located by the cutoff.** The National expressly says al-Tahhan's appointment had not yet been officially announced and another report says the formal decree is expected shortly. Thus .80 rather than certainty, and this is a forecast revision, not a claim that the question has resolved. The .10 residual preserves other names and the possibility that the official announcement identifies a different office/person.

## Accepted revision 2 — q817209 Iran joint Hormuz mine-clearance project

Previous (July 12), sum **0.835**, residual **0.165**:
```json
{"United States":0.36,"Pakistan":0.25,"Oman":0.18,"United Kingdom":0.035,"France":0.01}
```
Accepted July 15, sum **0.845**, residual **0.155**:
```json
{"question_id":"817209","outcomes":{"United States":0.34,"Pakistan":0.25,"Oman":0.2,"Japan":0.035,"United Kingdom":0.02}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 817209: {'United States': 0.34, 'Pakistan': 0.25, 'Oman': 0.2, 'Japan': 0.035, 'United Kingdom': 0.02}"}
```

Ellie Geranmayeh's **July 15 06:48** Foreign Policy analysis newly supplies mine-specific pathways rather than generic navigation language: it proposes US–Iran agreement on clearance of the original IMO traffic-separation scheme, says Iran rejected the European-led mission, and identifies **Japan** as a neutral/friendly state with advanced minesweeping capability that Tehran may accept. It also discusses an Omani–Iranian control centre: https://foreignpolicy.com/2026/07/15/hormuz-iran-united-states-trump-war-israel-shipping/. Oman consequently rises .18→.20 and Japan is promoted from residual to .035; the US eases slightly and Europe-centred UK/France probabilities shrink. Pakistan remains .25. The larger named mass reflects these more concrete negotiating proposals, not a concluded deal.

Oman's **July 14** official statement still promises only transparent, neutral cooperation to restore navigation: https://www.fm.gov.om/en/50942/. **No qualifying joint-government mine-clearance statement or agreement exists yet.** A proposal, navigation guarantee or analyst recommendation does not satisfy resolution.

## Base-run twenty-one deliberate no-ops (q149811 subsequently revised below)

- **q988210**, sum .815/residual .185: `{"Andy Flower":0.31,"Jonathan Trott":0.24,"Stephen Fleming":0.15,"Justin Langer":0.08,"Rahul Dravid":0.035}`. July 15 stories largely recycle the July 14 nine-name shortlist. Flower remains preferred with franchise/availability concerns; Fleming is newly available; Dravid/Flintoff remain outside the shortlist. No permanent ECB appointment or genuinely new availability signal beyond yesterday's revision: https://www.dailymail.com/sport/cricket/article-15976805/england-brendon-mccullum-test-coach-replacement.html.
- **q163032**, sum .91/residual .09: `{"Omar Daf":0.33,"Patrick Vieira":0.21,"Hervé Renard":0.2,"Habib Beye":0.15,"Aliou Cissé":0.02}`. The qualifying FSF public appointment must occur August 1–31; no actual current appointment qualifies and no new material candidate evidence was found in today's leads.
- **q872064**, sum .89/residual .11: `{"Gujarat":0.27,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.14,"Kerala":0.14}`. Latest Maharashtra SDMA reporting says 12 mixed weather deaths July 8–13, including nine building-collapse deaths, wall collapses and one flood drowning; it is not a clean cumulative flood/landslide toll: https://theprint.in/india/12-killed-in-rain-related-incidents-over-6-days-in-maharashtra-excess-rainfall-in-coastal-areas/2986104/. Arunachal's official ongoing deluge toll is seven (https://news.abplive.com/news/india/arunachal-pradesh-fresh-floods-landslides-death-live-updates-1856182), below the already-supported Wayanad eight and Surat/Gujarat counts. Gujarat's 17 mixed rain deaths were not converted wholesale into flood mortality. No zero-result inference or unsupported new leader was made; Arunachal/Uttarakhand/others remain in residual.
- **q442417**, sum .91/residual .09: `{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}`. NMC's July 15 forecast describes a South China Sea tropical disturbance and rain, not a Noul centre crossing or named-Noul track. Bavi/a disturbance cannot substitute for Noul: https://www.chinanews.com.cn/sh/2026/07-15/10659435.shtml.
- **q107175**, sum 1: `{"Egypt":0.42,"Saudi Arabia":0.16,"United Kingdom":0.16,"France":0.14,"United States":0.12}`. Reuters' July 15 report raises the Bab el-Mandeb/Red Sea threat but announces no new navigation coalition: https://www.tbsnews.net/worldbiz/middle-east/after-hormuz-iran-turns-red-sea-gateway-new-pressure-point-1488716. Existing missions and Hormuz coordination remain nonqualifying.
- **q339902**, sum 1: `{"Iraq":0.4,"Yemen":0.3,"Syria":0.13,"Lebanon":0.09,"None":0.08}`. The July 22–29 direct-US-strike/Al Jazeera window is future. Today's Iraq balancing analysis and strikes inside Iran are context, not completed qualifying strikes.
- **q149811 — original base-run no-op, superseded by the accepted targeted follow-up below.** The initial distribution was `{"Portugal":0.45,"France":0.24,"Greece":0.13,"Spain":0.075,"Turkey":0.04}`. The literal-criteria and legal-semantic re-examination materially raised Portugal to .86; this question is not included in the final 20 no-ops.
- **q425213**, sum .77/residual .23: `{"Gaza City":0.43,"Khan Younis":0.17,"Deir el-Balah":0.07,"Nuseirat":0.055,"Maghazi":0.045}`. Al Jazeera's July 15 locality-specific Deir el-Balah apartment strike killed three relatives, with other attacks causing fewer reported deaths: https://www.aljazeera.com/news/2026/7/15/israeli-air-attack-on-gaza-apartment-kills-family-of-3. It does not preselect the separate deadliest strike in Al Jazeera's future July 17 report, so no day-proximity refresh.
- **q772343**, sum .0375/residual .9625: `{"Slovenia":0.024,"Hungary":0.012,"France":0.001,"Switzerland":0.0005}`. August 1–13 whole-fleet announcement window is future; no new sole complete-fleet drought plan replaced yesterday's checked partial-French-reactor analogue.
- **q683823**, sum 1: `{"Slovenia":0.48,"Bulgaria":0.2,"Hungary":0.18,"Romania":0.08,"Netherlands":0.06}`. No qualifying July 1–August 2 official complete sole-plant drought-shutdown plan surfaced in today's leads; prior partial French reactor trips/output cuts remain irrelevant.
- **q490094**, sum .955/residual .045: `{"Ituri":0.73,"North Kivu":0.1,"Tshopo":0.09,"South Kivu":0.01,"Haut-Uele":0.025}`. AP confirms 2,011 cases/754 deaths July 15: https://apnews.com/article/congo-ebola-outbreak-who-2000-cases-b0645a84c4f95c7101e343484edeac1b. The detailed July 12 WHO situation report puts Ituri at 89.2% of recent 21-day cases and 90.3% cumulatively, with concentrated hotspots and continuing expansion: https://reliefweb.int/report/democratic-republic-congo/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-uganda-weekly-external-situation-report-09-data-12-july-2026. This is directionally consistent with yesterday's .73 revision, not a WHO September 10–16 weekly-surge assessment; no marginal age-only edit.
- **q56802**, sum 1: `{"Pakistan":0.4,"Oman":0.22,"Qatar":0.21,"China":0.09,"Egypt":0.08}`. Required Reuters private-request reporting window is August 1–September 17 and remains future; current threats/diplomacy do not name the private intermediary.
- **q720892**, sum .90/residual .10: `{"John Deaton":0.34,"Ken Paxton":0.28,"John E. Sununu":0.16,"Susan Collins":0.07,"Mike Rogers":0.05}`. No current lead establishes a Republican Senate candidate personally or through allies requesting AIPAC refrain from campaigning; donation refusal and AIPAC commentary remain insufficient.
- **q576510**, sum .86/residual .14: `{"Al-Fateh Abdullah Idris":0.23,"Gedo Hamdan Ahmed Mohamed":0.22,"Tijani Ibrahim Moussa Mohamed":0.19,"Edris Kafuti":0.12,"Abdul Rahim Hamdan Dagalo":0.1}`. August 1–10 Minnawi/Al Jazeera announcement window is future. Sudan trade/legal/death-sentence analogues do not identify an RSF field commander killed in western Sudan.
- **q882554**, sum .855/residual .145: `{"Electoral branch":0.7,"Judicial branch":0.11,"Legislative branch":0.025,"Executive branch":0.015,"Citizen branch":0.005}`. Yesterday's Electoral/Judicial revision already reflected the August 1 agenda and proposed CNE/TSJ priorities. No later completed both-sides comprehensive-overhaul agreement was confirmed today.
- **q685197**, sum 1: `{"Muzaffarabad and Neelum and Jhelum Valley":0.38,"Mirpur and Kotli and Bhimber":0.29,"Poonch and Bagh and Sudhnoti and Haveli":0.23,"Muzaffarabad and Neelum":0.05,"Poonch and Bagh and Sudhnoti":0.05}`. Pakistan's official radio reports July 15 that AJK elections **will not be postponed** and will occur July 27: https://www.radio.gov.pk/15-07-2026/ajk-elections-will-not-be-postponed-tariq-fazal. Al Jazeera confirms nine deaths/protests but still says elections are scheduled July 27: https://www.aljazeera.com/news/2026/7/15/protest-in-pakistans-kashmir-stalls-after-nine-killed-in-clashes. There is no official August 10 district set; no new combination was invented from unrest.
- **q788295**, sum 1: `{"Wael Nawar":0.33,"Nabil Chennoufi":0.27,"Ghassan Henchiri":0.22,"Ghassan Boughediri":0.18}`. September 12–27 actual suspension by one of the four named Tunisian detainees remains future. Sonam Wangchuk's Indian hunger-strike stories are person/event analogues only.
- **q423956**, sum 1: `{"No qualifying minister":0.55,"Antal Rogan":0.17,"Miklos Sesztak":0.14,"Janos Lazar":0.08,"Bence Tuzson":0.06}`. September parliamentary immunity/embezzlement gate is future; no new qualifying former Orban minister vote. President Sulyok's removal is a different office/action.
- **q48050**, sum .96/residual .04: `{"Honor Flash (Shandian)":0.44,"Tien Kung Ultra":0.25,"Unitree H1":0.2,"Tiangong 1.0 Ultra":0.04,"Unitree G1":0.03}`. No official Beijing 100m entrant/form/result news appeared in today's leads; Unitree surgery is unrelated and human-teleoperated.
- **q249565**, sum .865/residual .135: `{"Kyrylo Budanov":0.26,"Mykhailo Drapatyi":0.24,"Andrii Biletskyi":0.18,"Andrii Hnatov":0.16,"Valerii Zaluzhnyi":0.025}`. Ukrainska Pravda reports Zelensky views the Fedorov–Syrskyi conflict as systemic and ideally both would be dismissed **but cannot be now**: https://www.pravda.com.ua/eng/news/2026/07/15/8044274/. Fedorov was dismissed as defence minister, a different office; Ihor Klymenko's proposed defence appointment also is not commander-in-chief. No permanent Syrskyi successor was appointed or credibly named. BBC Ukraine additionally reports Budanov is not being removed as presidential-office head, but supplies no successor appointment: https://www.bbc.com/ukrainian/articles/cj3g36zpjx0o. This uncertainty did not justify arbitrarily redistributing the named-commander field.
- **q605397**, sum .805/residual .195: `{"France":0.49,"China":0.14,"India":0.075,"United Kingdom":0.055,"Turkey":0.045}`. Exact current invocation search returned no articles; broader search found only general discussion that Section 338 was never used and remained an option, alongside actual Section 301/122/232 measures: https://www.grantthornton.com/insights/alerts/tax/2026/insights/the-trump-administration-new-tariff-road-map and https://pmmi.org/blog/cross-border-trade-updates-61. Russia-sanctions tariff bills/threats are not a Section 338 announcement. No nominal-date inflation.

## Search audit

All 18 calls used `to_date=2026-07-15`, `max_results=10`; shared remaining counter is not treated as desk call count.

| # | Scoped qid(s) / check | From date | Chunks |
|---|---|---|---:|
| 1 | q927657 broad Syrian National Security Bureau/candidate search | 2026-07-01 | 3 |
| 2 | q249565 permanent Syrskyi successor/reshuffle | 2026-07-01 | 5 |
| 3 | q605397 current Section 338 invocation | 2026-06-24 | 0 |
| 4 | q149811 Europe official wildfire national emergency | 2026-07-01 | 9 |
| 5 | q872064 broad official cumulative state toll | 2026-07-01 | 10 |
| 6 | q988210 permanent coach/new shortlist | 2026-07-13 | 10 |
| 7 | q927657 official SANA/exact Arabic office follow-up | 2026-07-14 | 6 |
| 8 | q249565 specific successor/dismissal candidates | 2026-07-10 | 5 |
| 9 | q605397 full-2026 Section 338/legal-instrument check | 2026-01-01 | 2 |
| 10 | q149811 Portugal/Greece native official-declaration wording | 2026-07-01 | 10 |
| 11 | q872064 July 11–15 alternative-state official tolls | 2026-07-11 | 5 |
| 12 | q249565 Ukrainian-language commander candidate check | 2026-07-01 | 2 |
| 13 | q872064 Gujarat/Maharashtra/Kerala/HP exact-toll follow-up | 2026-07-06 | 6 |
| 14 | q490094 current province distribution/2,000-case report | 2026-07-13 | 8 |
| 15 | q685197 revised August 10 schedule versus July 27 | 2026-07-13 | 6 |
| 16 | q425213 July 15 locality-specific strike evidence | 2026-07-14 | 9 |
| 17 | q107175/q817209 coalition and mine-clearance conditions | 2026-07-13 | 5 |
| 18 | q442417 NMC/Noul track versus Bavi/disturbance | 2026-07-13 | 2 |

**Base-run total 18 calls / 103 chunks.** Stable far-future gates q107175's non-new event, q772343, q683823, q56802, q720892, q576510, q882554, q788295, q423956, q48050 and q163032 were reviewed without mechanical extra searches; q339902 likewise was not treated as resolvable before its strike window. Lexical analogues were not allowed to replace exact resolution criteria.

## Accepted/daily-record reconciliation

At the original close, `/agent/workspace/predictions/2026-07-15.json` had been read with `python -I` immediately after each call. Exactly one current row for **q927657** and later exactly one for **q817209** was present, each matching its accepted payload above exactly. The original near-desk accepted manifest had **2 records / 2 unique qids**; other desks' shared daily records were not claimed. That base-run **2 updated + 21 retained** accounting is superseded by the targeted q149811 follow-up below.

## Targeted follow-up — q149811 Portugal national wildfire declaration

I re-read the literal criterion: identify the European country whose **national government declares a national emergency because of wildfires between July 1 and July 25**; official national announcements or reliable reporting through July 25 control, and regional/local declarations alone do not qualify. Nothing requires the constitutional `estado de emergência`, a declaration on July 15, or an event after the original review. The original no-op therefore applied an unnecessarily narrow nomenclature threshold.

### National/fire-specific sources and legal semantics

- The **July 2 Portuguese government announcement** says the Government, acting through multiple national ministers, declared `situação de alerta` across **all mainland Portugal**, effective July 3–6, because of a significant worsening of **rural-fire risk**: https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental-. It expressly invokes the Basic Law on Civil Protection and Article 14, announces exceptional nationwide restrictions, raises police/emergency-service readiness, suspends leave/rest where necessary, mobilises forest-fire and medical teams, and activates territorial civil-protection coordination. This is a central-government nationwide legal declaration, not a municipal/regional declaration or merely an IPMA weather alert.
- **Reuters, July 3**, independently describes mainland Portugal under a state of alert, with wildfire-specific forest access, machinery and controlled-burning restrictions; Montenegro calls the circumstances an “exceptional situation” with the “entire country” facing very high wildfire risk: https://www.aol.com/articles/portugal-asks-eu-spain-morocco-173628000.html. This also rules out a local/state-only interpretation.
- Most importantly for the emergency-versus-alert wording, **Xinhua, July 2**, reports a **“nationwide state of alert”** and **“exceptional emergency measures”** to reduce wildfire risks. It directly quotes Interior Minister Luís Neves: **“For major emergencies, the government will issue a state of alert, which involves exceptional measures for extraordinary and difficult circumstances and also triggers emergency legislation.”** https://english.news.cn/europe/20260702/606f941e07264856a29aca008bf72d1c/c.html. The July 7 Xinhua/Lusa follow-up again calls it a nationwide state of alert declared because of the significant rural-fire risk: https://english.news.cn/20260707/011dada5a44c4183b6aef3fd4f743360/c.html.
- Euronews likewise confirms a government-declared alert situation, while still using the narrower label “state of alert”: https://www.euronews.com/2026/07/02/extreme-heat-portugal-under-red-warning-and-state-of-alert. I found no official constitutional `estado de emergência`, and the separately reported SIOPS Level III special-readiness elevation is not itself the qualifying declaration. Those distinctions prevent treating every operational or weather alert as an emergency; here, however, the formal government declaration, nationwide exceptional restrictions and the minister's own emergency-law explanation supply substantially more than alert nomenclature.

**Assessment:** Portugal strongly satisfies the functional national-government/fire-emergency gate as worded. The prior statement that it was not a “new legal state/national emergency” was not a valid standalone basis for nonqualification. Residual uncertainty remains because the formal name is `situação de alerta`, and English sources do not uniformly call it a “national emergency”; a resolver could adopt a narrower naming interpretation. Portugal is therefore materially increased but not placed at 1, and other countries plus an unlisted-country residual remain.

### Accepted material revision

Previous sum .935/residual .065: Portugal .45; France .24; Greece .13; Spain .075; Turkey .04. Accepted July 15, sum **.945**, residual **.055**:
```json
{"question_id":"149811","outcomes":{"Portugal":0.86,"France":0.04,"Greece":0.025,"Spain":0.015,"Turkey":0.005}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 149811: {'Portugal': 0.86, 'France': 0.04, 'Greece': 0.025, 'Spain': 0.015, 'Turkey': 0.005}"}
```

Immediate `python -I` verification of `/agent/workspace/predictions/2026-07-15.json`: **MATCHES 1; EXACT True; TOTAL_RECORDS 18** (including other desks' records). One active bare qid, five named outcomes, all finite/nonnegative and sum .945. The actual accepted forecast was then appended to the near manifest without removing q927657 or q817209.

**Final scope/count reconciliation: 23 unique scoped questions (not 24); 3 accepted updates — q927657, q817209, q149811; 20 final no-ops; 3 accepted submissions; 0 failed/duplicate/conflicted/resolved/out-of-scope submissions. Manifest: 3 records / 3 unique qids. Follow-up searches: 5 calls/35 chunks; combined task: 23 calls/138 chunks. No sports/other-parent work, no next_day and no manual market/prediction edits.**
