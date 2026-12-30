# July 13 near-term/events review

## Scope, lineage, evidence cutoff and close counts

Evidence cutoff is **2026-07-13 inclusive**. Exact scope was the **16 active qids** assigned in the July 13 plan: **q666563, q803035, q988210, q163032, q872064, q817209, q442417, q107175, q339902, q149811, q425213, q772343, q683823, q490094, q56802 and q720892**. Resolved q362674 and sports-owned q607314/q935518 were excluded. I did not submit any sports question or any other out-of-scope qid.

All 16 exact current rows in `/agent/workspace/market.csv` were read: each had `is_resolved=False`, blank ground truth and the criteria described below. Latest-per-qid forecast lineage across `/agent/predictions/2026-06-24.json` through `/agent/predictions/2026-07-12.json` was reconciled before research. This mattered for q803035, whose controlling forecast is the July 10 corrected .60 New York distribution rather than the superseded .88 same-day entry.

**Final result: 16/16 scoped active qids reviewed; 4 unique qids materially updated; 12 deliberate no-ops; 16 targeted MCP searches returning 78 chunks; 4 successful API calls; 0 failed API calls; 0 duplicate current-day scoped submissions; 0 resolved/out-of-scope submissions.** There was no age-only refresh. Every accepted write used one bare numeric qid, 1–5 genuine named outcomes, finite nonnegative probabilities and sum <=1. Unallocated mass remains residual, not a fabricated “Other/Unknown” answer. q339902's existing **None** is the criteria's genuine permitted option and was retained unchanged.

No `next_day`, native-web, Git or parent-close action occurred. I did not modify `market.csv`, any prediction file, the parent manifest, or any pre-existing state file. The only manually created files are this ledger and `/agent/workspace/memory/accepted-2026-07-13-near.json`. Submission-side prediction writes were read back but not manually edited.

## Local-first archive and timestamp audit

`/agent/workspace/articles/2026/07/13/articles.jsonl` was read locally with `python -I` before MCP searching: **2,719 valid object records; 0 malformed JSON records; 0 non-object records**. Using `date_publish`, **2,647 records were eligible through July 13**: 2,221 July 13, 224 July 12, 3 July 11, 7 July 10, 132 July 9, 7 July 8, 14 July 7, 8 July 6, 8 July 5, 6 July 4, 5 July 3, 2 July 2 and 10 July 1. **72 records dated July 14 were excluded.** The archive's indexing `date` was July 13 for every row and was not substituted for actual publication date.

The local question matcher was then run for all 16 scoped qids with cutoff July 13. Exact local term checks were also made for AIPAC/Face the Nation and new AIPAC reports. Visible evidence times used below include Hindustan Times **July 13 06:37:26 IST** (Dravid), **July 13 07:47:17 IST** (monsoon), Reuters/New Straits Times **July 13 09:53** and Straits Times **July 13 17:40, updated 17:46** (Ebola), Senenews **July 12 09:20** (Vieira), CNN **July 13 05:41 ET, updated 07:13 ET** (wildfire) and Jerusalem Post **July 12 13:03, updated 14:16** (Deaton). BBC's Dravid report is July 13 and was labelled “4 hours ago” in the retrieved content. No future-dated event or publication was treated as accomplished.

## Four accepted revisions and literal API returns

### 1. q988210 — permanent successor to Brendon McCullum as England men's Test head coach

Previous (July 12), sum **0.800**, residual **0.200**:
```json
{"Andy Flower":0.42,"Jonathan Trott":0.18,"Rahul Dravid":0.08,"Justin Langer":0.07,"Andrew Flintoff":0.05}
```

Accepted request payload, sum **0.840**, residual **0.160**:
```json
{"question_id":"988210","outcomes":{"Andy Flower":0.4,"Jonathan Trott":0.21,"Rahul Dravid":0.13,"Justin Langer":0.06,"Andrew Flintoff":0.04}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 988210: {'Andy Flower': 0.4, 'Jonathan Trott': 0.21, 'Rahul Dravid': 0.13, 'Justin Langer': 0.06, 'Andrew Flintoff': 0.04}"}
```

This is a permanent-appointment candidate update, not a claimed appointment. Hindustan Times, visibly updated **July 13 06:37:26 IST**, relays the Daily Telegraph shortlist including **Rahul Dravid, Andy Flower and Richard Dawson**. It calls Dravid a surprise/shock contender and says he has “no desire” to coach full-time, while noting a Test-only role could allow more time at home. It also adds Kumar Sangakkara, Flintoff, Mike Hesson and Langer to the wider field: https://www.hindustantimes.com/cricket/rahul-dravid-emerges-as-shock-contender-for-england-test-coach-after-brendon-mccullums-sacking-101783903370570.html.

The material new information is BBC Sport's **July 13** direct interview: Dravid says he is still open to coaching, “certainly” keen if good opportunities arise, and that his one-month ETPL ownership commitment leaves much of the year free. This does not say he wants or accepted the England job, but it weakens an overly categorical reluctance inference: https://www.bbc.com/sport/cricket/articles/cvgl2zx2z1po. Dravid therefore rises .08→.13 rather than to co-favourite status.

Revsportz's **July 13** sourced report says the race could be tight between Flower and Trott and calls Dravid the dark horse: https://revsportz.in/race-tight-between-flower-and-trott-for-england-test-job-dravid-dark-horse/. Trott rises .18→.21; Flower remains leader but eases .42→.40. BBC July 12 still puts Flower near the top of the ECB wishlist, while Steven Finn questions whether he would accept: https://www.bbc.com/sport/cricket/articles/c0ly317wg32o. Langer and Flintoff fall slightly because Dawson and other evidenced names need meaningful residual representation. A targeted bookmaker-odds query did **not** produce a reliable numeric price set, so no numerical odds were fabricated or copied. A Guardian-labelled result also was not located; the eligible evidence actually used is Telegraph-relayed HT, BBC and Revsportz. No ECB appointment was found, and interim/white-ball possibilities remain non-qualifying.

### 2. q163032 — Senegal successor publicly appointed August 1–31

Previous (July 12), sum **0.900**, residual **0.100**:
```json
{"Omar Daf":0.28,"Patrick Vieira":0.27,"Hervé Renard":0.19,"Habib Beye":0.14,"Aliou Cissé":0.02}
```

Accepted request payload, sum **0.910**, residual **0.090**:
```json
{"question_id":"163032","outcomes":{"Omar Daf":0.33,"Patrick Vieira":0.21,"Hervé Renard":0.2,"Habib Beye":0.15,"Aliou Cissé":0.02}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 163032: {'Omar Daf': 0.33, 'Patrick Vieira': 0.21, 'Hervé Renard': 0.2, 'Habib Beye': 0.15, 'Aliou Cissé': 0.02}"}
```

Senenews, visibly **July 12 09:20**, reports from FSF sources that Vieira is **not among the federation's priority options at this stage**, directly tempering the L'Equipe favourite narrative: https://www.senenews.com/actualites/equipe-nationale-du-senegal-patrick-vieira-nest-pas-le-favori-pour-remplacer-pape-thiaw_593160.html. That new federation-specific contradiction reduces Vieira .27→.21, but does not eliminate him because reliable competing reports remain.

AfricaSoccer's **July 13** report calls **Omar Daf** a leading candidate and says federation officials regard his Senegalese football knowledge, leadership and tactical experience as matching the desired profile; it explicitly says no appointment has been made: https://africasoccer.com/omar-daf-emerges-as-leading-contender-for-senegal-coaching-job-after-pape-thiaw-exit/. Walf's July 13 review says Daf is domestically well placed partly because of budget constraints, while Renard's cost could be a problem: https://walf-groupe.com/blog/2026/07/13/equipe-nationale-ces-profils-qui-tapent-a-la-porte-pour-remplacer-pape-thiaw/. Omar rises .28→.33 and Renard only .19→.20.

DSports **July 13** says no name has been retained and the FSF must finalize separation from Thiaw before opening the formal recruitment process, while listing Vieira, Beye and Renard: https://dsports.sn/fsf-patrick-vieira-habib-beye-et-herve-renard-cites-pour-la-succession/. DW July 13 says a replacement is not expected immediately and French press favourites are Vieira and Beye: https://www.dw.com/fr/senegal-pape-thiaw-limoge/a-77927831. Beye therefore edges .14→.15 despite Vieira's downgrade. RTS's July 13 press-conference report concerns the contractual “rupture de confiance” with Thiaw, not a successor announcement: https://www.rts.sn/actualite/detail/a-la-une/fsf-abdoulaye-fall-evoque-une-rupture-de-confiance-avec-pape-thiaw-apres-les-tensions-autour-de-son-contrat. The appointment still must be publicly announced **between August 1 and August 31**, and no July selection/report was treated as resolving that window.

### 3. q490094 — WHO's mid-September DRC province weekly Ebola surge

Previous (July 10), sum **0.955**, residual **0.045**:
```json
{"Ituri":0.72,"North Kivu":0.12,"Tshopo":0.065,"South Kivu":0.035,"Haut-Uele":0.015}
```

Accepted request payload, sum **0.955**, residual **0.045**:
```json
{"question_id":"490094","outcomes":{"Ituri":0.7,"North Kivu":0.12,"Tshopo":0.09,"South Kivu":0.025,"Haut-Uele":0.02}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 490094: {'Ituri': 0.7, 'North Kivu': 0.12, 'Tshopo': 0.09, 'South Kivu': 0.025, 'Haut-Uele': 0.02}"}
```

Reuters/New Straits Times, visibly **July 13 09:53**, and Reuters/Straits Times, visibly **July 13 17:40, updated 17:46**, report that the DRC National Institute of Public Health's report dated **July 11** has added **Tshopo and Haut-Uele** as epidemic-zone provinces. Tshopo had four cases including two deaths; Haut-Uele had one confirmed death as of July 11. National confirmed cases reached 1,926 with 702 deaths. The new provinces' investigated cases were primarily imported from **Niania in Ituri**, and the outbreak remains largely concentrated in Ituri: https://www.nst.com.my/world/world/2026/07/1487779/congos-ebola-outbreak-spreads-two-more-provinces and https://www.straitstimes.com/world/congos-ebola-outbreak-spreads-to-two-more-provinces.

This upgrades the earlier suspected/health-minister-only expansion into inclusion in the official daily outbreak reports. Tshopo rises .065→.09 and Haut-Uele .015→.02. Ituri stays dominant but eases .72→.70 because surveillance now formally covers more transmission geography; North Kivu stays .12. South Kivu falls .035→.025, consistent with Xinhua's July 10 health-minister report that it had no new cases since May 26 and could soon be declared over: https://english.news.cn/20260710/334b8d4a8f534afc9a46b3dc6ce9e366/c.html.

**The exact resolution gate is future and source-specific:** WHO must explicitly identify a province as experiencing surging **weekly** cases in an outbreak assessment publicly reported **September 10–16**. The July INSP/Reuters expansion is useful prior evidence, not that WHO statement and not an early resolution. The .045 residual remains for another real province/source-selected outcome.

### 4. q149811 — explicit European national wildfire emergency, July 1–25

Previous (July 8), sum **0.925**, residual **0.075**:
```json
{"Portugal":0.48,"France":0.2,"Greece":0.13,"Spain":0.075,"Turkey":0.04}
```

Accepted request payload, sum **0.935**, residual **0.065**:
```json
{"question_id":"149811","outcomes":{"Portugal":0.45,"France":0.24,"Greece":0.13,"Spain":0.075,"Turkey":0.04}}
```
Literal API response:
```text
{"result":"Prediction recorded for question 149811: {'Portugal': 0.45, 'France': 0.24, 'Greece': 0.13, 'Spain': 0.075, 'Turkey': 0.04}"}
```

Fresh July 13 reporting raises France's forward declaration hazard without misclassifying current operational alerts as the qualifying national declaration. AP reports evacuations from a major **Fontainebleau forest** fire south of Paris amid western Europe's third red-alert heatwave: https://apnews.com/article/france-fire-fontainebleau-heat-9231f354a12af0d1fd40aff4f759240b. CNN, visibly **July 13 05:41 ET, updated 07:13 ET**, reports about 800 hectares burned, water-scooping aircraft using the Seine and a police investigation: https://www.cnn.com/2026/07/13/europe/europe-heatwave-monday-intl. BBC calls it a fire of “exceptional scale” and reports the rare dispatch of firefighting aircraft to the Paris region: https://www.bbc.com/news/articles/clye4z168edo. Tagesschau reports 42 of 101 French departments at the highest drought alert and 37 at red heat alert: https://www.tagesschau.de/ausland/europa/hitzewelle-europa-deutschland-100.html.

France rises .20→.24, funded mainly by Portugal .48→.45 and a .010 reduction in residual. This is a modest hazard revision, **not** an assertion that France declared a national emergency. EFE's July 13 Spain report says 13 died in the Almeria fire and the prime minister supports financial help and a national climate pact, but operational control remains regional and none of this is converted into a declaration: https://efe.com/english/latest-news/2026-07-13/spain-wildfire-almeria-casualties-containment/. The required official national-government declaration between July 1 and July 25 remains unverified for every candidate.

## Twelve deliberate no-ops — exact current forecasts retained

### q666563 — Reuters-reported KCNA Jo Yong Won talks, actual July 1–15 in Pyongyang
```json
{"Liu Haixing":0.42,"Cai Qi":0.2,"Wang Yi":0.14,"Wang Wentao":0.07,"Wang Yajun":0.04}
```
Sum **0.870**, residual **0.130**. Nine chunks again identify the **June 30** Chinese Embassy reception/round-table attended by Jo and Wang Yajun, not talks actually held July 1–15. The July 13 Aju Press retrospective gives high-level participants in **Premier Pak Thae Song's July 10–12 Beijing visit**—Li Qiang, Zhao Leji, Cai Qi and others—but names neither Jo talks nor the required Pyongyang location: https://www.ajupress.com/view/20260713104847324. The July 10 Chinese foreign ministry account likewise places Pak's Xi meeting in Beijing: https://www.fmprc.gov.cn/mfa_eng/xw/zyxw/202607/t20260710_11979902.html. No new Reuters-reported KCNA identification met person, event-date, location and source gates simultaneously; no no-talks answer was invented.

### q803035 — first actually imposed statewide hyperscale-data-centre moratorium
```json
{"New York":0.6,"Maine":0.07,"Pennsylvania":0.04,"Vermont":0.03,"South Dakota":0.02}
```
Sum **0.760**, residual **0.240**. The fresh exact A11560/S10642/current-status query returned **zero chunks**. This absence is not affirmative proof of no signature; the controlling status evidence remains the July 10 correction that the NY bill had not been delivered and was awaiting Hochul, with no official announced imposition. Proposed legislation, Assembly passage, BGOV's loose “enacted” shorthand and municipal restrictions do not meet the official-state/current-news qualifying gate. Another state remains possible through December 31, so no unsupported status change or age-only rewrite was made.

### q872064 — highest official cumulative July 1–August 5 monsoon flood/landslide toll
```json
{"Gujarat":0.27,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.14,"Kerala":0.14}
```
Sum **0.890**, residual **0.110**. Two targeted searches each returned only the Hindustan Times July 13 **07:47:17 IST** report. It documents 69 roads closed in Uttarakhand, landslides/infrastructure damage, an Anantnag cloudburst/flash flood and Himachal weather warnings, but **no new official death toll**: https://www.hindustantimes.com/india-news/monsoon-mayhem-heavy-rain-brings-landslides-in-uttarakhand-flash-floods-in-j-k-himachal-hit-by-storms-101783904144868.html. “Worst hit” by disruption does not mean highest qualifying mortality. The article's injuries, escaped car occupants and property/agricultural damage were not counted as deaths. J&K impacts were not silently converted into a fictional new state-total outcome. Gujarat's separately supported Surat police flood lower bound remains the current lead basis; Wayanad remains eight after July 12 confirmation. No Surat 17/21 totals, generic nationwide rain deaths, electrocutions, lightning, collapses, road accidents or incompatible state umbrella totals were added. Uttarakhand, Arunachal and all unlisted states stay live in the .110 residual.

### q817209 — two-government Iran–country joint Hormuz mine-clearance project
```json
{"United States":0.36,"Pakistan":0.25,"Oman":0.18,"United Kingdom":0.035,"France":0.01}
```
Sum **0.835**, residual **0.165**. Anadolu's July 13 report reaffirms that Iranian and Omani political/legal/technical consultations on **navigation and vessel movement** will continue: https://www.aa.com.tr/en/middle-east/iran-says-to-continue-talks-with-oman-on-managing-hormuz-navigation/3996495. It adds no actual joint mine-clearance project and largely restates Oman's July 11 statement: https://www.fm.gov.om/en/50684/. Continued talks are not agreement to clear mines, and shipping management/US-Iran hostilities are not substitutes for a statement from both governments announcing the specified project. Yesterday's Oman adjustment already incorporated this diplomatic direction, so another probability move was not justified.

### q442417 — Typhoon Noul's mainland-China landfall province
```json
{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}
```
Sum **0.910**, residual **0.090**. Local eligible records provide no distinct Noul/NMC landfall update. The July 11–12 reports concern **Typhoon Bavi**, with its actual Zhejiang landfall, not Noul: https://www.straitstimes.com/asia/east-asia/typhoon-bavi-makes-landfall-in-china-downgraded-to-severe-tropical-storm. Bavi's outcome was not copied, no storm-name lexical proxy was used, and no synthetic no-landfall answer was inserted into this conditional question.

### q107175 — country creating a new Red Sea/Bab al-Mandeb/Gulf of Aden navigation coalition
```json
{"Egypt":0.42,"Saudi Arabia":0.16,"United Kingdom":0.16,"France":0.14,"United States":0.12}
```
Sum **1.000**, residual **0**. Current local hits remain about Hormuz, bilateral maritime agreements, existing coalition activity or generic navigation, not a country announcing creation of the specified new multinational coalition in the required geography. Hormuz navigation/mine-clearance diplomacy does not qualify for the Red Sea/Bab al-Mandeb/Gulf of Aden market. Joining an existing coalition is likewise excluded; no no-answer label was fabricated.

### q339902 — US strike on Iran-aligned groups outside Iran, July 22–29
```json
{"Iraq":0.4,"Yemen":0.3,"Syria":0.13,"Lebanon":0.09,"None":0.08}
```
Sum **1.000**. The exact scoring window remains future. Current local reporting of US/Israeli/Iranian operations does not establish direct US participation against Iran-aligned groups outside Iran during July 22–29, let alone allow a current geography to be projected as an accomplished future strike. Direct strikes inside Iran and Israeli operations in Lebanon are not relabelled. The expressly permitted **None** option stays .08 without an age-only increase.

### q425213 — deadliest individual Israeli strike in Al Jazeera's July 17 Gaza reporting
```json
{"Gaza City":0.43,"Khan Younis":0.17,"Deir el-Balah":0.07,"Nuseirat":0.055,"Maghazi":0.045}
```
Sum **0.770**, residual **0.230**. July 17 Al Jazeera reporting remains future. Current Al Jazeera July 9/Reuters July 12 locality and toll reports cannot decide or be transferred verbatim to that later source-specific comparison. Separate strikes were not aggregated and no locality was promoted merely from today's casualties.

### q772343 — August 1–13 announced complete drought-related whole-fleet nuclear shutdown
```json
{"Slovenia":0.024,"Hungary":0.012,"France":0.001,"Switzerland":0.0005}
```
Sum **0.0375**, residual **0.9625**. The eligible local nuclear lead remains France's July 12 partial heat precautions: three reactors shut and eight at reduced power to limit hot-water discharges, not an announced shutdown of the country's entire operating fleet and not in the August 1–13 announcement window: https://www.straitstimes.com/world/europe/france-powers-down-nuclear-reactors-over-heatwave. Partial heat response is not promoted into a future national-fleet event.

### q683823 — announced complete shutdown plan for a country's sole nuclear plant by August 2
```json
{"Slovenia":0.48,"Bulgaria":0.2,"Hungary":0.18,"Romania":0.08,"Netherlands":0.06}
```
Sum **1.000**. The same French report concerns three reactors in a large multi-site fleet during a heatwave. France does not have a sole operating nuclear plant, and partial output/temporary reactor measures are not the required government plan to close one country's only plant because drought reduced cooling water. This different nuclear explanation was not merged with q772343.

### q56802 — country privately asking Iran to restrain Houthis following Saudi appeal
```json
{"Pakistan":0.4,"Oman":0.22,"Qatar":0.21,"China":0.09,"Egypt":0.08}
```
Sum **1.000**. The source gate is specifically **Reuters reporting between August 1 and September 17**, and that source-reporting window remains future. Current July reports show Saudi–Houthi retaliation, Iranian-Houthi contacts and generic Saudi–Pakistan support for mediation, not the actual private request by an identified third country after a Saudi appeal. In particular, Saudi/Pakistani calls to support mediation are not evidence Pakistan privately asked Iranian officials to rein in the Houthis: https://english.aawsat.com/gulf/5294839-saudi-arabia-pakistan-urge-need-support-mediation-efforts-contain-regional-tensions. Red Sea attacks and coalition claims were not substituted for the required request.

### q720892 — Republican Senate candidate requesting AIPAC not to campaign for them
```json
{"John Deaton":0.34,"Ken Paxton":0.28,"John E. Sununu":0.16,"Susan Collins":0.07,"Mike Rogers":0.05}
```
Sum **0.900**, residual **0.100**. The Jerusalem Post's **July 12** interview says John Deaton **would refuse AIPAC campaign contributions** so voters know his views are not financially influenced: https://www.jpost.com/american-politics/article-902222. That is a personal donation pledge, not a communicated candidate/campaign-ally request that AIPAC **not run a campaign on his behalf**. It is therefore not a qualifying resolution or a reason to treat donor wording as the answer. Direct CBS/Face the Nation searches produced no qualifying Republican Senate candidate request; the retrieved Face the Nation item concerned Democratic Senator Chris Van Hollen's appearance and his criticism of AIPAC spending, a different person and event. Generic donor discussion, AIPAC invitations/appearances and criticism do not prove the exact request. The existing live candidate distribution and real residual were retained.

## Exact 16-call MCP search audit

All calls used `to_date=2026-07-13`. Counts are the tool's literal returned chunk counts, including non-qualifying results used to reject lexical proxies. The shared remaining counter was **1,664 after the first scoped call** and **1,645 after the last**; other desks searched concurrently, so only these 16 calls are attributed here.

1. **q666563**, `from_date=2026-07-01`, `max_results=10`, **9 chunks**:
   `Reuters KCNA "Jo Yong Won" OR "Jo Yong-won" talks Pyongyang senior Chinese official July 13 2026 Liu Haixing Cai Qi Wang Yi Wang Wentao Wang Yajun high-ranking Chinese official held talks July 1 July 15`
2. **q803035**, `from_date=2026-07-07`, `max_results=10`, **0 chunks**:
   `New York A11560 S10642 hyperscale data center moratorium Hochul signed delivered actual imposed July 13 2026 statewide construction permitting official bill status Maine Pennsylvania Vermont South Dakota`
3. **q988210**, `from_date=2026-07-12`, `max_results=10`, **10 chunks**:
   `Rahul Dravid shock contender England Test head coach Telegraph Guardian July 13 2026 Andy Flower Jonathan Trott odds ECB appointment shortlist`
4. **q872064**, `from_date=2026-07-11`, `max_results=10`, **1 chunk**:
   `July 13 2026 India monsoon Uttarakhand Jammu Kashmir Himachal Pradesh floods landslides official death tolls cumulative July 1 Gujarat Surat Assam Maharashtra Kerala state data deaths`
5. **q490094**, `from_date=2026-07-08`, `max_results=10`, **6 chunks**:
   `WHO DRC Ebola weekly new cases province July 2026 Ituri North Kivu South Kivu Tshopo Haut-Uele outbreak report newly affected provinces week World Health Organization situation report`
6. **q56802**, `from_date=2026-07-01`, `max_results=10`, **4 chunks**:
   `Reuters country privately asked Iran restrain Houthis after Saudi Arabia appeal Pakistan Oman Qatar China Egypt private request Iranian officials Houthi attacks Red Sea July 2026`
7. **q720892**, `from_date=2026-07-01`, `max_results=10`, **1 chunk**:
   `CBS "Face the Nation" AIPAC asked not to campaign Republican Senate candidate requested future appearance interview John Deaton Ken Paxton Mike Rogers John Sununu Susan Collins July 2026`
8. **q817209**, `from_date=2026-07-10`, `max_results=10`, **2 chunks**:
   `Iran country joint mine clearance project Strait of Hormuz two governments statement July 13 2026 Oman Pakistan United States UK France agreed clear mines not navigation talks`
9. **q163032**, `from_date=2026-07-12`, `max_results=10`, **10 chunks**:
   `Senegal federation July 13 2026 press conference new national team coach successor Pape Thiaw Omar Daf Patrick Vieira Herve Renard Habib Beye appointment official FSF`
10. **q988210 source follow-up**, `from_date=2026-07-12`, `max_results=10`, **4 chunks**:
    `Guardian Rahul Dravid England Test coach July 13 2026 "shock contender" Andy Flower Jonathan Trott bookmakers odds favourites ECB shortlist`
11. **q720892 exact-CBS follow-up**, `from_date=2026-07-10`, `max_results=10`, **1 chunk**:
    `"AIPAC" "asked" "campaign" "Face the Nation" Republican Senate July 12 2026 CBS interview`
12. **q149811**, `from_date=2026-07-11`, `max_results=10`, **6 chunks**:
    `Europe national wildfire emergency declared July 13 2026 Portugal Spain France Greece Turkey national government state of emergency forest fires not regional local`
13. **q872064 official-toll follow-up**, `from_date=2026-07-12`, `max_results=10`, **1 chunk**:
    `Uttarakhand Himachal Jammu Kashmir monsoon flood landslide deaths July 13 2026 official death toll disaster control room state cumulative since July 1 India`
14. **q720892 candidate-name follow-up**, `from_date=2026-06-24`, `max_results=10`, **4 chunks**:
    `"John Deaton" OR "Ken Paxton" OR "John E. Sununu" OR "Susan Collins" OR "Mike Rogers" "AIPAC" "asked" not campaign behalf support 2026 Senate requested interview`
15. **q988210 odds follow-up**, `from_date=2026-07-12`, `max_results=10`, **10 chunks**:
    `England next Test coach betting odds July 13 2026 Andy Flower Jonathan Trott Rahul Dravid favourite odds Telegraph Guardian bookmakers`
16. **q163032 post-conference/federation follow-up**, `from_date=2026-07-12`, `max_results=10`, **9 chunks**:
    `Abdoulaye Fall July 13 press conference Senegal new coach Vieira not favorite Omar Daf Herve Renard Habib Beye FSF sources priority successor appointment August`

Total: **16 calls, 78 chunks**. The remaining four scoped questions—q442417, q107175, q339902, q425213—and the two nuclear questions q772343/q683823 were no-oped from exact criteria, latest forecast lineage and eligible local checks rather than consuming additional searches on unchanged future/different-event conditions. This stays within the near desk's 16-call audit rather than searching simply to justify refreshes.

## Prediction and manifest reconciliation

The pre-submission current-day file `/agent/predictions/2026-07-13.json` held only out-of-scope **q329053**. Immediately after the four accepted calls it held **5 records / 5 unique qids**: the four scoped IDs above plus q329053. The stored four scoped distributions exactly equal the accepted request payloads, literal API responses and `/agent/workspace/memory/accepted-2026-07-13-near.json`. There is no q362674, q607314, q935518 or other sports/out-of-scope near write.

Final scope accounting is **16 active reviewed = 4 updated + 12 retained**. Accepted totals/residuals: q988210 **.840/.160**, q163032 **.910/.090**, q490094 **.955/.045**, q149811 **.935/.065**. Successful current unique submissions in the near manifest: **4**. Failed calls: **0**. Duplicate calls: **0**. All 16 scoped forecasts now have effective current lineage through the latest prior file or today's four records.
