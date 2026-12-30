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

WHO's July 14 Geneva warning, reported by UN News, calls this the fastest-growing Ebola outbreak it has managed, with 80% of new infections coming from unknown transmission chains. Its modelling puts actual scale at **at least two to four times reported cases**. Crucially for the province distribution, more than 90% and as many as 95% of new cases remain in **Ituri**, the outbreak's heart, even though it is expanding: https://news.un.org/en/story/2026/07/1167933. Straits Times independently reports more than 90% in Ituri: https://www.straitstimes.com/world/drc-ebola-outbreak-two-to-four-times-bigger-than-official-scale-who. Al Jazeera confirms the WHO 2–4x assessment and the five affected provinces including Tshopo and Haut-Uele: https:/
[...truncated]