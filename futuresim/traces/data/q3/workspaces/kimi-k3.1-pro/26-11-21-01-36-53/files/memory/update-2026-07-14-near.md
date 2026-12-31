# July 14 near-term/events review

## Scope, criteria, lineage and close counts

Evidence cutoff is **2026-07-14 inclusive**. All current-news evidence below came directly from `mcp__forecast__search_news`; no native web was used. Local files were used only to read the question records and reconcile forecast lineage. Exact scope was the **20 active qids** assigned in the July 14 plan: **q988210, q163032, q872064, q817209, q442417, q107175, q339902, q149811, q425213, q772343, q683823, q490094, q56802, q720892, q576510, q882554, q685197, q788295, q423956 and q48050**.

All 20 exact current rows in `/agent/workspace/market.csv` were read. Every row had `is_resolved=False` and blank ground truth. Every question's complete resolution criteria and candidate set was checked, including all six newly added direct-lead checks. Latest-per-qid forecast lineage across `/agent/predictions/2026-06-24.json` through `/agent/predictions/2026-07-13.json` was reconciled against `my_prediction` before research. The pre-write prediction directory ended at July 13, so there were no pre-existing July 14 scoped submissions to duplicate.

**Final result: 20/20 scoped active qids reviewed; 3 unique qids materially updated; 17 deliberate no-ops; 17 targeted MCP searches returning 101 chunks; 3 successful API submissions; 0 failed submissions; 0 duplicate current-day scoped submissions; 0 submission conflicts; 0 resolved/out-of-scope submissions.** No sports-owned question outside the explicit near-desk list was handled. In particular, resolved q666563/q803035/q935518/q607314 and parent q709570/q329053 were not submitted.

Every accepted write used one bare numeric active qid, 1–5 genuine named outcomes, finite nonnegative probabilities and sum <=1. Residual mass was retained where applicable rather than inventing an “Other” answer. **None** in q339902 and **No qualifying minister** in q423956 remain their criteria's genuine permitted outcomes and were not treated as fabricated placeholders. There was no age-only refresh.

No `next_day`, native-web, Git or parent-close action occurred. I did not edit `market.csv`, any prediction file, the parent manifest or a pre-existing state file. The only manually created files are this ledger and `/agent/workspace/memory/accepted-2026-07-14-near.json`. The API-created July 14 prediction file was read back, not manually edited.

## Three accepted revisions and literal API returns

### 1. q882554 — first post-Maduro government–opposition negotiating round's comprehensive overhaul

Previous (June 24), sum **0.775**, residual **0.225**:
```json
{"Electoral branch":0.63,"Judicial branch":0.09,"Legislative branch":0.03,"Executive branch":0.02,"Citizen branch":0.005}
```

Accepted payload, sum **0.855**, residual **0.145**:
```json
{"question_id":"882554","outcomes":{"Electoral branch":0.7,"Judicial branch":0.11,"Legislative branch":0.025,"Executive branch":0.015,"Citizen branch":0.005}}
```

Literal API response:
```text
{"result":"Prediction recorded for question 882554: {'Electoral branch': 0.7, 'Judicial branch': 0.11, 'Legislative branch': 0.025, 'Executive branch': 0.015, 'Citizen branch': 0.005}"}
```

AP's July 14 report says Venezuela's progovernment National Assembly and opposition former legislators announced that a joint democracy-strengthening agenda will begin **August 1**: https://apnews.com/article/venezuela-gobierno-oposicion-agenda-estados-unidos-terremotos-f98c635e300c93a064eac8c966b75536. El Mundo's July 14 account identifies this as the roadmap following the June 18 Rodríguez–Figuera contact and says the opposition statement prioritises democratic institutions, **the electoral system** and political-participation guarantees. It also puts selection of a new CNE and Supreme Court at the centre of the prospective talks: https://www.elmundo.es/internacional/2026/07/14/6a564fffe85eceac418b45a9.html. Clarín independently describes electoral overhaul as the agenda's priority: https://www.clarin.com/mundo/chavismo-oposicion-acuerdan-plan-llamar-elecciones-fortalecer-democracia-venezuela_0_QZZ2OCS0HU.html. MercoPress confirms that the two assemblies both announced the August 1 process and that the electoral question has returned to the centre of it: https://en.mercopress.com/2026/07/14/us-backed-talks-between-venezuela-s-two-parliaments-to-begin-august-1.

This materially improves the chance of an electoral-branch agreement during the first formal round, so Electoral rises .63→.70. Judicial rises .09→.11 because the TSJ is also an evidenced central negotiating issue. The fact that the interlocutors are two rival **legislative bodies** is not itself an agreement to overhaul the legislative branch; Legislative and Executive therefore ease slightly rather than being promoted from the institutional setting. Citizen stays .005.

**No qualifying resolution has occurred.** The round remains scheduled for August 1, and these reports announce an agenda, not a concluded agreement by both sides to comprehensively overhaul a branch. The exact criteria still require that agreement during the first formal post-removal round, concluded by August 31. The increase reflects the new agenda and reduced agenda uncertainty, not a premature claim of resolution.

### 2. q988210 — permanent successor to Brendon McCullum as England men's Test head coach

Previous (July 13), sum **0.840**, residual **0.160**:
```json
{"Andy Flower":0.4,"Jonathan Trott":0.21,"Rahul Dravid":0.13,"Justin Langer":0.06,"Andrew Flintoff":0.04}
```

Accepted payload, sum **0.815**, residual **0.185**:
```json
{"question_id":"988210","outcomes":{"Andy Flower":0.31,"Jonathan Trott":0.24,"Stephen Fleming":0.15,"Justin Langer":0.08,"Rahul Dravid":0.035}}
```

Literal API response:
```text
{"result":"Prediction recorded for question 988210: {'Andy Flower': 0.31, 'Jonathan Trott': 0.24, 'Stephen Fleming': 0.15, 'Justin Langer': 0.08, 'Rahul Dravid': 0.035}"}
```

The Daily Mail's July 14 nine-name shortlist keeps **Flower as the preferred choice**, but reports both his RCB/London Spirit commitments and private uncertainty about returning to a high-profile job at 58. The same report explicitly includes Trott, Dawson, Fleming, Langer, Sangakkara, Moody, Hesson and Birrell. It says **Dravid and Flintoff have been mentioned but are not on that shortlist**, with Flintoff not considered ready. It also reports that Fleming's departure after 18 years at CSK has created ECB interest: https://www.dailymail.com/sport/cricket/article-15976805/england-brendon-mccullum-test-coach-replacement.html. Indian Express independently relays the shortlist/Fleming development and the Dravid/Flintoff exclusions: https://indianexpress.com/article/sports/cricket/stephen-fleming-linked-with-england-coach-role-after-csk-exit-10786580/.

Flower consequently falls .40→.31 while remaining the leader. Trott rises .21→.24: he is available, reportedly wants the job and is firmly on the shortlist. Newly submitted **Stephen Fleming receives .15**, rather than leaving his fresh availability entirely in residual. Langer rises .06→.08 on inclusion in the current shortlist. Dravid falls sharply .13→.035 because his BBC statement about being open to good coaching opportunities was generic, not England-specific, and the newest shortlist contradicts the earlier Telegraph-relayed contender report; his earlier presence in competing reporting justifies retaining a small probability rather than treating him as impossible. BBC's July 13 statements remain context: https://www.bbc.com/sport/cricket/articles/cvgl2zx2z1po.

The Flower availability evidence is balanced rather than one-sided. ECB CEO Richard Gould has expressly said England would consider a coach retaining franchise work, as Wisden and CricketAddictor report: https://www.wisden.com/cricket-news/the-candidates-to-replace-brendon-mccullum-as-test-coach and https://cricketaddictor.com/cricket-news/andy-flower-could-keep-rcb-role-if-appointed-england-test-coach-after-brendon-mccullums-exit-461371/. Conversely, RCB's Dinesh Karthik says the pre-signed RCB contract and missed Tests would make Flower's acceptance surprising: https://www.hindustantimes.com/cricket/rcb-wont-lose-andy-flower-to-england-insists-dinesh-karthik-amid-test-coach-speculation-101783991547300.html. This is why Flower is reduced, not discarded.

Flintoff is removed from the five-name submission on the newest not-shortlist/not-ready report. Dawson, Sangakkara, Hesson, Moody, Birrell, Flintoff and competing-source possibilities remain represented by the larger **.185 residual**. No permanent appointment has been announced, and an interim appointment would not qualify.

### 3. q490094 — WHO's mid-September DRC province weekly Ebola surge

Previous (July 13), sum **0.955**, residual **0.045**:
```json
{"Ituri":0.7,"North Kivu":0.12,"Tshopo":0.09,"South Kivu":0.025,"Haut-Uele":0.02}
```

Accepted payload, sum **0.955**, residual **0.045**:
```json
{"question_id":"490094","outcomes":{"Ituri":0.73,"North Kivu":0.1,"Tshopo":0.09,"South Kivu":0.01,"Haut-Uele":0.025}}
```

Literal API response:
```text
{"result":"Prediction recorded for question 490094: {'Ituri': 0.73, 'North Kivu': 0.1, 'Tshopo': 0.09, 'South Kivu': 0.01, 'Haut-Uele': 0.025}"}
```

WHO's July 14 Geneva warning, reported by UN News, calls this the fastest-growing Ebola outbreak it has managed, with 80% of new infections coming from unknown transmission chains. Its modelling puts actual scale at **at least two to four times reported cases**. Crucially for the province distribution, more than 90% and as many as 95% of new cases remain in **Ituri**, the outbreak's heart, even though it is expanding: https://news.un.org/en/story/2026/07/1167933. Straits Times independently reports more than 90% in Ituri: https://www.straitstimes.com/world/drc-ebola-outbreak-two-to-four-times-bigger-than-official-scale-who. Al Jazeera confirms the WHO 2–4x assessment and the five affected provinces including Tshopo and Haut-Uele: https://www.aljazeera.com/news/2026/7/14/who-warns-dr-congo-ebola-outbreak-may-be-double-the-official-tally.

Ituri rises only .70→.73 because the concentration evidence is strong but the scored week is still two months away. North Kivu eases .12→.10; Tshopo remains .09. Haut-Uele rises .02→.025 as a newly affected province, with IRC's July 13 operational update reporting two confirmed cases in Wamba and warning of further spread: https://reliefweb.int/report/democratic-republic-congo/ebola-outbreak-intensifies-across-drc-risk-spread-south-sudan-grows. South Kivu falls .025→.01, extending yesterday's downgrade based on its previously reported lack of new cases and current concentration elsewhere. The 2–4x figure describes the **overall** outbreak's likely undercount, not a claim that each new province has four times its reported total.

The **.045 residual is unchanged** for another province or a different WHO-selected geography by September. The exact gate remains future and source-specific: WHO must explicitly identify a province as experiencing surging **weekly** cases in an outbreak assessment publicly reported **September 10–16**. Today's data and WHO warning are prior evidence, not that September statement and not an early resolution.

## Seventeen deliberate no-ops — exact current forecasts retained

### q163032 — Senegal successor publicly appointed August 1–31
```json
{"Omar Daf":0.33,"Patrick Vieira":0.21,"Hervé Renard":0.2,"Habib Beye":0.15,"Aliou Cissé":0.02}
```
Sum **0.910**, residual **0.090**, latest lineage July 13. RFI's July 14 account says the FSF is only starting the successor search and still describes all options as open; it names Beye, Renard and Vieira but appoints nobody: https://www.rfi.fr/fr/afrique/20260714-coupe-du-monde-2026-la-f%C3%A9d%C3%A9ration-s%C3%A9n%C3%A9galaise-pointe-du-doigt-pape-thiaw-pour-les-r%C3%A9sultats-d%C3%A9cevants. The other retrieved reports repeat yesterday's candidacy evidence and the need to complete Thiaw's separation first. The criteria require an official successor publicly announced **between August 1 and August 31**. No official appointment or materially new candidate information warranted revising the barely day-old distribution.

### q872064 — highest official cumulative July 1–August 5 monsoon flood/landslide toll
```json
{"Gujarat":0.27,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.14,"Kerala":0.14}
```
Sum **0.890**, residual **0.110**, latest lineage July 12. The precise current official-state-toll search returned **zero chunks**. That absence is not affirmative evidence that no deaths occurred; it means no new compatible official toll was located. Existing Gujarat/Surat and Wayanad evidence remains the basis of the current lead. Generic rain impacts, injuries, road closures, electrocutions or nationwide umbrella totals would not satisfy the state's cumulative monsoon flood/landslide mortality comparison. Uttarakhand and every other unlisted state remain live in residual.

### q817209 — two-government Iran–country joint Hormuz mine-clearance project
```json
{"United States":0.36,"Pakistan":0.25,"Oman":0.18,"United Kingdom":0.035,"France":0.01}
```
Sum **0.835**, residual **0.165**, latest lineage July 12. Oman's July 14 Foreign Ministry statement promises transparent, neutral cooperation with all parties to restore **freedom of navigation**, not a joint mine-clearance project with Iran: https://www.fm.gov.om/ar/50925/ and https://www.aa.com.tr/en/middle-east/oman-says-it-continues-transparent-neutral-cooperation-with-all-parties-over-hormuz/3997840. AP describes escalating attacks and an interim peace deal in tatters, also not a bilateral demining agreement: https://apnews.com/article/iran-us-hormuz-strait-war-july-14-2026-abd060c55feea216625689e57d8f76be. The required statement must come from both governments and identify the country agreeing with Iran to clear mines. Current wording does not meet it or materially change candidate order.

### q442417 — Typhoon Noul's mainland-China landfall province, if it landfalls in July
```json
{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}
```
Sum **0.910**, residual **0.090**, latest lineage June 24. Current National Meteorological Centre reporting again concerns **Typhoon Bavi**, already inland and moving through Shandong/the Yellow Sea, not Noul: https://cnews.chinadaily.com.cn/a/202607/14/WS6a5574b8a310d709c2fbd4e9.html. Bavi's actual Zhejiang landfall and current Korean-track forecast cannot be copied to Noul. No Noul NMC centre-crossing report or storm-specific new track was found. No synthetic no-landfall label was introduced into this conditional province question.

### q107175 — new Red Sea/Bab al-Mandeb/Gulf of Aden navigation coalition, July 1–August 1
```json
{"Egypt":0.42,"Saudi Arabia":0.16,"United Kingdom":0.16,"France":0.14,"United States":0.12}
```
Sum **1.000**, residual **0**, latest lineage June 24. July 14 reporting establishes a renewed Houthi/Bab al-Mandeb threat, not a country announcing the specified new coalition: https://foreignpolicy.com/2026/07/14/houthis-iran-war-saudi-arabia-bab-el-mandeb-strait-hormuz-oil/ and https://www.aljazeera.com/economy/2026/7/14/how-new-yemen-tensions-could-complicate-the-global-energy-crisis. GCC–EU coordination concerns **Hormuz**, while EUNAVFOR ASPIDES is an existing Red Sea operation and the reported France/UK effort concerns Hormuz: https://www.leaders-mena.com/securing-choke-points-gcc-eu-align-against-maritime-threats/. None joins all three required geographies, new-coalition formation, stated navigation-protection purpose and announcement window. Risk alone is not actor-specific evidence.

### q339902 — US strike on Iran-aligned groups outside Iran, July 22–29
```json
{"Iraq":0.4,"Yemen":0.3,"Syria":0.13,"Lebanon":0.09,"None":0.08}
```
Sum **1.000**, latest lineage June 24. The exact scoring window remains future. The forecast was reviewed under its requirements for direct US participation against Iran-aligned armed groups outside Iran, contemporaneous Al Jazeera reporting, and either unilateral or joint action. Current attacks, Israeli operations, threats and strikes inside Iran cannot establish or pre-decide a July 22–29 event. The expressly allowed **None** outcome remains .08; no age-only adjustment was made.

### q149811 — explicit European national wildfire emergency, July 1–25
```json
{"Portugal":0.45,"France":0.24,"Greece":0.13,"Spain":0.075,"Turkey":0.04}
```
Sum **0.935**, residual **0.065**, latest lineage July 13. Valencia's Generalitat has declared maximum **regional pre-emergency** level 3 for July 15–16. This is an autonomous-community precaution, not Spain's national government declaring a national emergency: https://www.europapress.es/comunitat-valenciana/noticia-generalitat-declara-maxima-preemergencia-incendios-toda-comunitat-valenciana-pide-extremar-precauciones-20260714134919.html. AP's July 14 Fontainebleau update raises the burned area and evacuations but reports action by local authorities, not a French national declaration: https://apnews.com/article/spain-france-wildfires-europe-climate-change-54c775ade550b9e8d802ad27f30df27c. Spanish aid, a proposed national climate pact and regional operational control likewise do not qualify. Yesterday's .24 for France already incorporated the major fire, so no further revision was forced by scale alone.

### q425213 — deadliest individual Israeli strike in Al Jazeera's July 17 Gaza reporting
```json
{"Gaza City":0.43,"Khan Younis":0.17,"Deir el-Balah":0.07,"Nuseirat":0.055,"Maghazi":0.045}
```
Sum **0.770**, residual **0.230**, latest lineage June 24. The required source/date reporting remains future. It asks for the locality of the **single deadliest strike**, not a locality with the largest cumulative deaths over separate attacks. Recent Gaza attacks cannot be automatically transferred to Al Jazeera's July 17 report, and no current-date proxy was used. Other camps and localities remain live in residual.

### q772343 — August 1–13 announced complete drought-related whole-fleet nuclear shutdown
```json
{"Slovenia":0.024,"Hungary":0.012,"France":0.001,"Switzerland":0.0005}
```
Sum **0.0375**, residual **0.9625**, latest lineage June 24. Current reporting concerns three shut French reactors and seven or eight more at reduced output, within a **57-reactor** fleet. It is partial heat-related discharge management, not an announced complete operating-fleet shutdown: https://www.politico.eu/article/warming-europe-complicate-france-nuclear-power/ and https://www.france24.com/en/france/20260712-france-temporarily-shuts-down-three-nuclear-reactors-over-heatwave. Nor is the August 1–13 announcement window open. This remains separate from q683823's sole-plant plan gate.

### q683823 — announced complete shutdown plan for a country's sole nuclear plant by August 2
```json
{"Slovenia":0.48,"Bulgaria":0.2,"Hungary":0.18,"Romania":0.08,"Netherlands":0.06}
```
Sum **1.000**, latest lineage June 24. The exact government announcement of planned complete shutdown of the country's **sole operating nuclear plant** because drought reduced river cooling water was not found. France has many operating plants, and partial output reductions/reactor trips do not meet either nuclear criterion. The broad combined nuclear search did not identify a new qualifying Slovenian/Bulgarian/Hungarian/Romanian/Dutch plan, so no candidate was promoted from France's non-qualifying event.

### q56802 — country privately asking Iran to restrain Houthis following Saudi appeal
```json
{"Pakistan":0.4,"Oman":0.22,"Qatar":0.21,"China":0.09,"Egypt":0.08}
```
Sum **1.000**, latest lineage June 24. The source gate is specifically **Reuters reporting between August 1 and September 17**, identifying a country's private request to Iranian officials after a Saudi appeal over Houthi attacks. That source-reporting window remains future. Current Red Sea threats and general GCC diplomacy do not identify the required private intermediary or establish the timing/source condition. No generic no-request answer was added.

### q720892 — Republican Senate candidate requesting AIPAC not to campaign for them
```json
{"John Deaton":0.34,"Ken Paxton":0.28,"John E. Sununu":0.16,"Susan Collins":0.07,"Mike Rogers":0.05}
```
Sum **0.900**, residual **0.100**, latest lineage June 24. Deaton's Jerusalem Post pledge remains a refusal of **campaign contributions**, not a request that AIPAC refrain from running a campaign on his behalf: https://www.jpost.com/american-politics/article-902222. The full July 12 Face the Nation transcript lists Tim Scott, Michael Leiter, Rahm Emanuel, Mike Turner and Frank McKenzie, not one of the Republican Senate candidates making the exact request: https://www.cbsnews.com/news/face-the-nation-full-transcript-07-12-2026/. A fresh Cornyn/Paxton convention story also contains no AIPAC request. Criticism, personal donation refusals and noncandidate appearances still fail the candidate-ally/request gate.

### q576510 — Minn Minnawi's Al Jazeera-reported August 1–10 announcement of an RSF field commander killed in western Sudan
```json
{"Al-Fateh Abdullah Idris":0.23,"Gedo Hamdan Ahmed Mohamed":0.22,"Tijani Ibrahim Moussa Mohamed":0.19,"Edris Kafuti":0.12,"Abdul Rahim Hamdan Dagalo":0.1}
```
Sum **0.860**, residual **0.140**, latest lineage June 24. The death-sentence lead does not satisfy the death/event gate. Al Jazeera's July 14 report concerns an **in-absentia judicial sentence** for RSF leader Mohamed Hamdan Dagalo and 15 senior figures. It names Abdelrahim Hamdan Dagalo and Abdul Rahman Juma Barkallah and says their whereabouts remain unknown and they remain beyond the army-led authorities' reach: https://www.aljazeera.com/news/2026/7/14/sudan-sentences-rsf-chief-hemedti-to-death-whos-he-whats-he-accused-of. BBC likewise identifies sentencing, not battlefield killing: https://www.bbc.com/news/articles/cn4dk3kl0l4o.

The question is not who was sentenced, who leads the RSF, or who is governor. It requires **Darfur Governor Minni Arko Minnawi**, during **August 1–10**, to announce that a prominent RSF **field commander** has been **killed in fighting in western Sudan**, according to **Al Jazeera**. The legal verdict could affect the future command environment but supplies no sufficiently direct candidate-specific mortality signal, and Khamis Abbakar was the murdered governor in the historical case, not the announcing officeholder or a currently killed RSF commander. Retain the field rather than confuse person, office and event.

### q685197 — complete district set polling in Pakistan-administered Kashmir on August 10
```json
{"Muzaffarabad and Neelum and Jhelum Valley":0.38,"Mirpur and Kotli and Bhimber":0.29,"Poonch and Bagh and Sudhnoti and Haveli":0.23,"Poonch and Bagh and Sudhnoti":0.05,"Muzaffarabad and Neelum":0.05}
```
Sum **1.000**, latest lineage June 24. New AP reporting documents serious clashes and an officer's death, while July 14 Election Commission reporting still concerns preparations for **July 27**, not a three-phase August 10 calendar: https://apnews.com/article/pakistan-kashmir-police-launched-operation-protest-demonstrators-31532da792eb8060787c106dbbaab57b and https://www.24newshd.tv/14-Jul-2026/ajk-election-commission-reviews-preparations-july-27-polls. The targeted official-schedule follow-up found a July 8 Election Commission statement explicitly denying postponement and confirming all 45 constituencies on July 27: https://www.dailyparliamenttimes.com/2026/07/08/ec-ajk-denies-reports-of-postponement-confirms-polls-in-all-45-constituencies-on-july-27/. Pakistan Today's July 13 report likewise rules out any schedule change: https://www.pakistantoday.com.pk/2026/07/13/ajk-vows-july-27-polls-on-schedule-despite-refugee-seats-protests/.

The clashes and calls for cancellation are material context but are not an official new three-phase schedule or an exact August 10 district set. The opening forecast already treated the official single-date July 27 calendar as contrary evidence and its district combinations as low-confidence change scenarios. No specific new grouping can be justified yet, and the localised clashes were not silently equated with cancelled polling. Wait for an official postponement/calendar before replacing these combinations.

### q788295 — Tunisian Global Sumud Flotilla detainee actually suspending hunger strike September 12–27
```json
{"Wael Nawar":0.33,"Nabil Chennoufi":0.27,"Ghassan Henchiri":0.22,"Ghassan Boughediri":0.18}
```
Sum **1.000**, latest lineage June 24. Al Jazeera's July 14 hunger-strike article concerns **Sonam Wangchuk in New Delhi**, an Indian education-policy protest, not any of the four Tunisian fundraising-case detainees. It reports that Wangchuk refuses to end his fast despite appeals; appeals would not count even for the correct person: https://www.aljazeera.com/news/2026/7/14/indian-activist-wangchuk-urged-to-end-hunger-strike-over-exam-paper-leaks. The exact required event remains an Al Jazeera-reported actual suspension by one of Wael Nawar, Nabil Chennoufi, Ghassan Henchiri or Ghassan Boughediri between September 12 and 27. A parallel topical hunger strike cannot change that person/date/source condition.

### q423956 — former Orban minister's parliamentary immunity lifted in September for embezzlement investigation
```json
{"No qualifying minister":0.55,"Antal Rogan":0.17,"Miklos Sesztak":0.14,"Janos Lazar":0.08,"Bence Tuzson":0.06}
```
Sum **1.000**, latest lineage June 24. Parliament's July 13 action removes **President Tamás Sulyok** through a constitutional amendment; he is head of state, not a qualifying former Orban-government minister in this question: https://www.bbc.com/news/articles/cp8r002gdevo and https://www.aa.com.tr/en/europe/hungarys-parliament-votes-to-remove-orban-appointed-president/3997493. It does not lift a legislator's immunity, does not occur in September and is not specifically to permit an embezzlement investigation. No qualifying-minister candidate should be inferred merely from a different parliamentary removal. The criteria's real no-minister option stays .55.

### q48050 — actual qid identity: Beijing Games opening-day 100m winner, not robotic surgery
```json
{"Honor Flash (Shandian)":0.44,"Tien Kung Ultra":0.25,"Unitree H1":0.2,"Tiangong 1.0 Ultra":0.04,"Unitree G1":0.03}
```
Sum **0.960**, residual **0.040**, latest lineage June 24.

**Current-record identity check controls over the lexical direct-lead description.** Market q48050 is titled “Which humanoid robot will win the opening-day 100-metre race at the 2026 World Humanoid Robot Games in Beijing?”, resolves on August 22 to the reported 100m winner, and has the five robot race candidates above. A whole-market criteria/title scan found **no robotic-surgery question**. Therefore the first-live-surgery lead cannot be submitted as though q48050 were a surgical-autonomy/company question.

The surgical reporting itself identifies **Unitree G1**, modified into the system called Surgie, but says human surgeons **teleoperated** it and it made no medical decisions. Operations were gallbladder removals on two live pigs, not humans or autonomous operations: https://www.globaltimes.cn/page/202607/1365722.shtml, https://singularityhub.com/2026/07/13/in-a-first-a-humanoid-robot-performed-live-surgery-under-a-surgeons-control/ and https://www.foxnews.com/tech/humanoid-robots-perform-live-surgery-world-first. That is non-qualifying for any autonomous-surgery interpretation and irrelevant to relative 100m speed. No official Games entrant, qualifying result or race winner was reported, so Unitree G1 remains .03 and the race forecast is unchanged.

## Exact 17-call MCP search audit

Every call used `to_date=2026-07-14`. Counts are the tool's literal returned chunk counts, including relevant non-qualifying analogues needed to reject lexical proxies. Zero-result searches count as completed searches, not errors. Other desks searched concurrently, so the shared remaining-search counter is not treated as this desk's call count; its final displayed value was **1,604**.

1. **q576510**, `from_date=2026-07-11`, `max_results=10`, **7 chunks**:
   `Darfur Governor Minni Arko Minnawi RSF prominent field commander death sentence killed western Sudan Al-Fateh Abdullah Idris Gedo Hamdan Ahmed Mohamed Tijani Ibrahim Moussa Mohamed Edris Kafuti Abdul Rahim Dagalo July 14 2026`
2. **q882554**, `from_date=2026-07-10`, `max_results=10`, **10 chunks**:
   `Venezuela government opposition first formal negotiating round talks overhaul legislative branch power earthquake anger July 14 2026 Delcy Rodriguez agreement electoral judicial National Assembly`
3. **q685197**, `from_date=2026-07-08`, `max_results=10`, **8 chunks**:
   `Azad Kashmir Legislative Assembly election August 10 polling districts clashes cancellation Muzaffarabad Neelum Jhelum Valley Mirpur Kotli Bhimber Poonch Bagh Sudhnoti Haveli July 14 2026`
4. **q788295**, `from_date=2026-07-10`, `max_results=10`, **8 chunks**:
   `Sonam Wangchuk parallel hunger strike Tunisia Global Sumud Flotilla detained activists Wael Nawar Nabil Chennoufi Ghassan Henchiri Ghassan Boughediri suspend July 14 2026`
5. **q423956**, `from_date=2026-07-10`, `max_results=10`, **5 chunks**:
   `Hungary parliament removes president immunity July 14 2026 former Orban minister embezzlement investigation Antal Rogan Miklos Sesztak Janos Lazar Bence Tuzson September vote`
6. **q48050 direct-lead identity/capability check**, `from_date=2026-07-10`, `max_results=10`, **6 chunks**:
   `first robot performs live surgery surgical autonomy company identification robot July 14 2026 World Humanoid Robot Games Beijing opening day 100 metre Tiangong Tien Kung Honor Flash Unitree`
7. **q988210**, `from_date=2026-07-12`, `max_results=10`, **10 chunks**:
   `England next permanent Test head coach Andy Flower Royal Challengers Bengaluru RCB availability Rahul Dravid Jonathan Trott July 14 2026 ECB appointment shortlist`
8. **q490094**, `from_date=2026-07-12`, `max_results=10`, **7 chunks**:
   `WHO DRC Ebola cases underestimate two to four times 2-4 times new provinces Ituri Tshopo Haut-Uele North Kivu South Kivu July 14 2026 weekly cases outbreak assessment`
9. **q872064**, `from_date=2026-07-12`, `max_results=10`, **0 chunks**:
   `India monsoon flood landslide official cumulative state death toll July 14 2026 Gujarat Surat Himachal Pradesh Maharashtra Assam Kerala Uttarakhand since July 1 state disaster authority`
10. **q149811**, `from_date=2026-07-12`, `max_results=10`, **4 chunks**:
    `July 14 2026 wildfire national emergency declared national government Portugal France Greece Spain Turkey Europe not regional local state emergency official`
11. **q817209**, `from_date=2026-07-12`, `max_results=10`, **3 chunks**:
    `Iran joint sea mine clearance project Strait of Hormuz agreement two governments July 14 2026 Oman Pakistan United States demining versus navigation talks official statement`
12. **q442417**, `from_date=2026-07-11`, `max_results=10`, **5 chunks**:
    `Typhoon Noul China National Meteorological Centre forecast track landfall July 14 2026 Guangdong Hainan Fujian Zhejiang Guangxi not Bavi`
13. **q107175**, `from_date=2026-07-07`, `max_results=10`, **3 chunks**:
    `new multinational maritime coalition Red Sea Bab al-Mandeb Gulf of Aden announced July 14 2026 Egypt Saudi Arabia protect freedom navigation new coalition not Hormuz existing`
14. **q720892**, `from_date=2026-07-10`, `max_results=10`, **3 chunks**:
    `Republican Senate candidate asked AIPAC not to campaign on his behalf Face the Nation July 14 2026 John Deaton Ken Paxton John Sununu Mike Rogers Susan Collins request allies`
15. **q163032**, `from_date=2026-07-12`, `max_results=10`, **10 chunks**:
    `Senegal new national football coach successor Pape Thiaw Omar Daf Patrick Vieira Herve Renard Habib Beye July 14 2026 FSF official appointment August`
16. **q685197 exact-schedule follow-up**, `from_date=2026-06-17`, `max_results=10`, **8 chunks**:
    `AJK election three phases July 27 August 5 August 10 official revised schedule postponement polling districts Election Commission Azad Kashmir July 14 2026 cancelled Poonch Muzaffarabad Mirpur`
17. **q772343/q683823 combined nuclear-condition check**, `from_date=2026-07-08`, `max_results=10`, **4 chunks**:
    `Slovenia Krsko sole nuclear plant complete shutdown plan drought cooling water river government announced July 14 2026 Hungary Paks Bulgaria Kozloduy Romania Cernavoda Netherlands Borssele France heatwave nuclear fleet August`

Total: **17 calls, 101 chunks**. q339902, q425213 and q56802 were deliberately not searched merely to refresh unchanged future source/date conditions. q772343/q683823 share one call and are counted once in the 101-chunk total. This preserves the search budget while still testing every supplied direct-current lead.

## Prediction and manifest reconciliation

Immediately after the three successful submissions, `/agent/predictions/2026-07-14.json` held **3 records / 3 unique qids**: q882554, q988210 and q490094. The three stored distributions exactly equal the accepted payloads above and `/agent/workspace/memory/accepted-2026-07-14-near.json`. Another desk subsequently appended sports records to the shared July 14 file; those are not claimed as near-desk writes. Final per-qid read-back confirmed that all three near entries remained unchanged despite those concurrent additions. The manifest contains only those successful unique writes; no failed or no-op row was added.

Final scope accounting is **20 active reviewed = 3 updated + 17 retained**. Accepted sums/residuals are q882554 **.855/.145**, q988210 **.815/.185** and q490094 **.955/.045**. Successful current unique submissions in the near manifest: **3**. Failed calls: **0**. Duplicate calls: **0**. Submission conflicts: **0**. All 20 forecasts retain effective current lineage either through the latest prior prediction file or today's three accepted replacements.
