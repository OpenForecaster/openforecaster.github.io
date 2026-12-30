# July 12 near-term/events review

## Exact scope, outcome and evidence discipline

Evidence cutoff is **2026-07-12 inclusive**. Exact scope was **14 active qids**: q362674, q666563, q803035, q442417, q107175, q339902, q872064, q149811, q425213, q772343, q683823, q817209, q988210 and q163032. Every row was checked as `is_resolved=False` in the current `/agent/workspace/market.csv`; all 14 latest-per-qid forecasts were reconciled before research.

**Active scoped qids reviewed: 14. Material revisions submitted: 4 unique qids. Deliberate no-ops: 10. Successful API writes: 4. Failed API writes: 0. Duplicate submissions: 0. Resolved/out-of-scope submissions: 0. Targeted MCP news searches: 14, returning 57 chunks.** The four revisions are **q988210, q163032, q872064 and q817209**, in API-call order. There were no age-only submissions.

No `next_day`, Git, native-web or parent-advance action occurred. I did not edit `market.csv`, any prediction record, accepted-parent manifest or other pre-existing state file. The only manual file created is this requested ledger. Submission-side automatic prediction writes were verified, not manually modified.

### Local-first archive and timestamp audit

`/agent/workspace/articles/2026/07/12/articles.jsonl` was read locally with null-safe `python -I` before targeted searching: **2,066 valid object records, 0 malformed JSON records, 0 non-object records**. Exactly **1,992** were metadata-eligible through July 12: **1,613 July 12, 238 July 11, 14 July 10, 92 July 9 and 35 earlier** (earliest July 1). **74 future records were excluded: 72 July 13, one July 19 and one July 24.**

Visible publication/update lines were checked independently. Timestamp-valid examples used below include BBC **July 12 13:58 BST**, The Independent **July 12 15:02 BST**, Reuters/New Straits Times **July 12 05:23**, Senenews **July 12 09:14, updated 09:15**, The Hindu **updated July 12 14:27 IST**, and India Today **updated July 12 14:59 IST**. The ABC result whose URL is dated July 13 and the Times of India result visibly updated **July 13 00:06 IST** were excluded despite July 12 MCP metadata. A separate valid TOI result visibly updated July 12 14:43 IST was not needed because The Hindu/India Today supplied sufficient confirmation. Scheduled July 13 and July 16 events were not treated as having occurred. No July 13+ event report was used as evidence.

## Exact accepted revisions and literal API returns

### 1. q988210 — permanent England men's Test head coach succeeding McCullum

**Accepted request payload:**
```json
{"question_id":"988210","outcomes":{"Andy Flower":0.42,"Jonathan Trott":0.18,"Rahul Dravid":0.08,"Justin Langer":0.07,"Andrew Flintoff":0.05}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 988210: {'Andy Flower': 0.42, 'Jonathan Trott': 0.18, 'Rahul Dravid': 0.08, 'Justin Langer': 0.07, 'Andrew Flintoff': 0.05}"}
```
Sum **0.800**, residual **0.200**. This replaces the stale pre-vacancy field of Shastri .28/Trott .25/Flintoff .23/Morgan .14/Kirsten .10.

McCullum's dismissal creates the vacancy but does **not** itself appoint a permanent successor. The ECB process is live. BBC's July 12 candidate review says England are considering six to ten names, calls Andy Flower probably near the top of the wishlist, and reports he is the standout candidate in its dismissal report: https://www.bbc.com/sport/cricket/articles/c0ly317wg32o and https://www.bbc.com/sport/cricket/articles/c8028vm2g9ro. The i Paper, visibly **July 12 14:00**, reports Flower is the ECB's **No. 1 choice** and that it is going “all out” to land him, while noting franchise commitments and that an appointment is not completed: https://inews.co.uk/sport/cricket/england-sack-brendon-mccullum-andy-flower-replacement-4641266. BBC also notes an interim solution remains possible; that does not satisfy this market's permanent-appointment gate.

The Independent's **July 12 15:02 BST** review names Flower, Flintoff, Trott, Gareth Batty and Justin Langer as five possible contenders: https://www.independent.co.uk/sport/cricket/brendon-mccullum-sacked-next-england-test-coach-trott-langer-flower-flintoff-b3013437.html. BBC says Trott is available and someone to watch, while Langer is also on its wider list. India Today, visibly updated **July 12 23:32 IST**, cites the Daily Telegraph shortlist including **Rahul Dravid**, Flower and Richard Dawson, while cautioning Dravid does not want a full-time role: https://www.indiatoday.in/sports/cricket/story/rahul-dravid-brendon-mccullum-england-test-coach-contenders-report-2946428-2026-07-12. Flintoff has conflicting evidence: the i Paper names him as a fallback leading contender, while another BBC report says he is not thought to be under consideration; he therefore gets only .05. The .20 residual retains Dawson, Batty, Eoin Morgan, Ryan Campbell and other real candidates. No appointment is inferred from the shortlist.

### 2. q163032 — Senegal successor publicly appointed August 1–31

**Accepted request payload:**
```json
{"question_id":"163032","outcomes":{"Omar Daf":0.28,"Patrick Vieira":0.27,"Hervé Renard":0.19,"Habib Beye":0.14,"Aliou Cissé":0.02}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 163032: {'Omar Daf': 0.28, 'Patrick Vieira': 0.27, 'Hervé Renard': 0.19, 'Habib Beye': 0.14, 'Aliou Cissé': 0.02}"}
```
Sum **0.900**, residual **0.100**. This replaces Habib Beye .50/Omar Daf .24/Hervé Renard .14/Aliou Cissé .02 by adding the newly evidenced Vieira and reweighting the field.

The FSF's official July 12 posting, dated Dakar **July 11**, says its executive committee decided to begin termination proceedings for Pape Thiaw and his staff and mandated further formal notification; it does not name a successor: https://fsfoot.sn/actualites/cessation-des-fonctions-du-selectionneur-national-pape-thiaw/. Its July 13 press conference is still future. Reuters via New Straits Times, visibly **July 12 05:23**, reports the dismissal and L'Equipe's report that Dakar-born **Patrick Vieira** is among the favourites: https://www.nst.com.my/sports/football/2026/07/1486964/senegal-fire-coach-thiaw-after-disappointing-world-cup. Al Jazeera independently carries the same Vieira favourite report: https://www.aljazeera.com/sports/2026/7/12/pape-thiaw-fired-as-senegal-coach-after-disappointing-fifa-world-cup.

Senenews, visibly **July 12 09:14, updated 09:15**, calls **Omar Daf** the most credible favourite because compensation and salary constraints may make higher-paid alternatives difficult: https://www.senenews.com/actualites/selection-nationale-comment-omar-daf-est-devenu-le-favori-pour-remplacer-pape-thiaw_593158.html. AfricaSoccer reports the FSF is considering **Hervé Renard**, but explicitly says no successor has been officially announced: https://africasoccer.com/senegal-fa-consider-former-afcon-winner-herve-renard-for-teranga-lions-coaching-job/. Footmercato's **July 12 21:06** interview with the FSF secretary general says local versus foreign coach has not been debated and consultations must happen during August: https://www.footmercato.net/a5902896961755112675-futur-selectionneur-polemiques-a-la-coupe-du-monde-depart-de-thiaw-le-secretaire-general-du-senegal-balance-tout. Beye therefore falls from his supporter-driven prior but remains live. No successor was appointed by the cutoff and the qualifying appointment window is August 1–31.

### 3. q872064 — state with highest official cumulative July 1–August 5 flood/landslide toll

**Accepted request payload:**
```json
{"question_id":"872064","outcomes":{"Gujarat":0.27,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.14,"Kerala":0.14}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 872064: {'Gujarat': 0.27, 'Himachal Pradesh': 0.19, 'Maharashtra': 0.15, 'Assam': 0.14, 'Kerala': 0.14}"}
```
Sum **0.890**, residual **0.110**. The limited revision is Gujarat .28→.27, Assam .15→.14 and Kerala .12→.14; HP and Maharashtra are unchanged.

The Hindu, visibly updated **July 12 14:27 IST**, reports that recovery of the final missing person after the **July 7 Kalladi, Wayanad debris slip** took that disaster's toll from seven to **eight**, with all missing people accounted for: https://www.thehindu.com/news/national/kerala/wayanad-debris-slip-death-toll-rises-to-eight-as-lone-project-managers-body-recovered/article71213481.ece. India Today, visibly updated **July 12 14:59 IST**, quotes the district administration confirming the body's identification and the eight-person toll: https://www.indiatoday.in/india/story/wayanad-landslide-vikram-rana-body-recovered-toll-rises-to-8-ptag-2946118-2026-07-12. The victim's origin in Himachal Pradesh does not move a Wayanad, Kerala disaster death to HP.

Eight remains below the separately supported Surat/Gujarat flood count, so this does not resolve the August 5 leadership question. I did **not** add Surat's 17- and 21-person reports, generic nationwide rain deaths, lightning/electrocution, building/wall collapses, road accidents or foreign tolls. The Hindu's separate July 12 national tracker describes further landslide/flood impacts without a new comparable state death total. Uttarakhand, Arunachal Pradesh and other unlisted states remain in the .110 residual.

### 4. q817209 — country jointly agreeing with Iran to clear Strait of Hormuz sea mines

**Accepted request payload:**
```json
{"question_id":"817209","outcomes":{"United States":0.36,"Pakistan":0.25,"Oman":0.18,"United Kingdom":0.035,"France":0.01}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 817209: {'United States': 0.36, 'Pakistan': 0.25, 'Oman': 0.18, 'United Kingdom': 0.035, 'France': 0.01}"}
```
Sum **0.835**, residual **0.165**. This changes US .40→.36, Pakistan .27→.25, Oman .10→.18, UK .05→.035 and France .015→.01.

Oman's official Foreign Ministry, in a statement visibly dated **July 11**, says Omani and Iranian foreign ministers held direct talks in Muscat on safety and freedom of navigation in the Strait of Hormuz and **agreed to continue political- and technical-level discussions to reach necessary understandings under international law**: https://www.fm.gov.om/en/50684/. That is new, country-specific progress supporting Oman's relative probability. It is **not** an announced two-government joint mine-clearance project and is not treated as resolution.

The UK–France–Oman July 3 navigation statement concerns cooperation with Oman rather than an Iran–other-country joint mine-clearance agreement: https://www.gov.uk/government/news/joint-statement-on-the-strait-of-hormuz-3-july-2026. Iran has warned against the foreign UK/France-led mission, which is the opposite of the required Iranian agreement: https://gulfnews.com/world/mena/iran-warns-britain-france-against-hormuz-mine-clearing-mission-as-europe-moves-to-help-free-worlds-most-critical-oil-chokepoint-1.500599310. Continued July 12 US–Iran hostilities reduce near-term confidence in a US or other agreement but do not eliminate it through August 26. The exact criterion is joint **mine clearance**, not seizure of shipments, a generic navigation arrangement or UK–France mission formation.

## Ten deliberate no-ops — exact forecasts retained

### q362674 — Trump's TN-9 endorsement
```json
{"Brent Taylor":0.75,"Todd Warner":0.14,"Charlotte Bergmann":0.02,"Jeremy Thompson":0.01,"Kevin Young":0.005}
```
Sum **0.925**, residual **0.075**. Four endorsement-specific searches plus zero local candidate-name hits found no public Trump endorsement. Tennessee Lookout's **July 8 05:02** profile calls Taylor and Warner leading candidates, but campaign positioning and redistricting pressure are not Trump's endorsement: https://tennesseelookout.com/2026/07/08/what-do-we-have-in-common-traveling-the-250-miles-through-tennessees-house-district-9/. WREG's July 7 article reports **Jim Jordan**, not Trump, backing Taylor and saying Taylor would fight for Trump's agenda: https://wreg.com/news/your-local-election-headquarters/aoc-coming-to-memphis-as-big-names-lend-support-in-9th-district/. The Williamson Herald merely lists Bergmann, Taylor, Thompson and Warner for a future July 16 forum: https://www.williamsonherald.com/news/williamson-county-gop-to-host-tn-09-candidate-forum-july-16/article_ed3a967e-83d2-4cea-a667-b1a10a895ace.html. Neither is qualifying. There is no genuine “no endorsement” outcome in this name-answer market, so no such inference was inserted merely because nominal resolution is tomorrow.

### q666563 — Reuters/KCNA senior Chinese official holding Jo Yong Won talks, actual July 1–15
```json
{"Liu Haixing":0.42,"Cai Qi":0.2,"Wang Yi":0.14,"Wang Wentao":0.07,"Wang Yajun":0.04}
```
Sum **0.870**, residual **0.130**. Seven fresh chunks returned no qualifying new Jo talks. Those concerning Jo again locate him at the Chinese Embassy reception on **June 30**, not qualifying July 1–15 talks. A Reuters/Yahoo item visibly posted **July 10 22:09 UTC** concerns Xi–Kim letters and Premier Pak's visit to Beijing, not Jo talks in Pyongyang: https://www.yahoo.com/news/world/articles/xi-says-china-commitment-north-220938768.html. July 12 Yonhap reports **Pak Thae Song meeting Li Qiang in Beijing**, which fails both person and location. Reuters/KCNA source, actual event date, person and Pyongyang gates remain unmet; no synthetic no-talks answer was added.

### q803035 — first formally imposed statewide hyperscale-data-centre moratorium
```json
{"New York":0.6,"Maine":0.07,"Pennsylvania":0.04,"Vermont":0.03,"South Dakota":0.02}
```
Sum **0.760**, residual **0.240**. The current exact-status search returned zero articles and local exact searches for A11560, S10642 and hyperscale/data-centre moratorium terms returned zero hits. Sparse search absence is not affirmative proof of no action. The controlling specific status evidence therefore remains the July 10 parent correction to the unresolved NY .60 prior, not the superseded shorthand “enacted.” No official new signature/publicly announced imposition was found; proposal, passage and municipal action are not substituted.

### q442417 — Noul's mainland-China first landfall province
```json
{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}
```
Sum **0.910**, residual **0.090**. Local exact searches found no Noul/红霞 report. July 12 reporting concerns **Bavi**, whose centre made a separate Zhejiang landfall around 23:20 July 11: https://www.straitstimes.com/asia/east-asia/typhoon-bavi-makes-landfall-in-china-downgraded-to-severe-tropical-storm. Bavi's separately resolved storm outcome was not copied to Noul. No synthetic no-landfall option was introduced into this conditional question.

### q107175 — new Red Sea/Bab al-Mandeb/Gulf of Aden navigation coalition
```json
{"Egypt":0.42,"Saudi Arabia":0.16,"United Kingdom":0.16,"France":0.14,"United States":0.12}
```
Sum **1.000**. The exact new-coalition search returned zero articles. No qualifying local maritime hit supplied a new coalition-creation announcement either. Hormuz coalitions and mine-clearing projects are geographically and operationally different; joining an existing coalition does not qualify. No no-announcement option was added.

### q339902 — US strike on Iran-aligned groups outside Iran, July 22–29
```json
{"Iraq":0.4,"Yemen":0.3,"Syria":0.13,"Lebanon":0.09,"None":0.08}
```
Sum **1.000**. Five current chunks show US forces hitting approximately 140 military targets **inside Iran**, not direct US strikes on Iran-aligned groups outside Iran: https://www.aljazeera.com/news/2026/7/12/missiles-and-drones-fired-at-gulf-states-after-night-of-us-strikes-on-iran. Al Jazeera's July 11 Lebanon report describes US–Lebanese military talks and Israeli attacks; Hezbollah had held fire, so neither direct US participation nor a qualifying Lebanon strike is shown: https://www.aljazeera.com/news/2026/7/11/us-lebanese-delegations-meet-to-discuss-israeli-pilot-zones-withdrawal. The actual July 22–29 window remains future. **None .08 is an expressly permitted real option**, not a synthetic placeholder, and was retained without an age-only change.

### q149811 — explicit national European wildfire emergency, July 1–25
```json
{"Portugal":0.48,"France":0.2,"Greece":0.13,"Spain":0.075,"Turkey":0.04}
```
Sum **0.925**, residual **0.075**. Five chunks and a zero-result local wildfire/emergency term check found no new national-government declaration. July 12 Spanish live reports say the Almería fire was stabilised/perimetered and downgraded by **Andalusian** authorities, not a national emergency: https://www.elconfidencial.com/espana/2026-07-12/incendios-espana-ultima-hora-directo_4388611/. Severe casualties and fires in Spain, France and Portugal do not themselves satisfy the explicit national-declaration gate. The known July 11 severity was already reflected in yesterday's no-op and was not used as a pretext to refresh the forecast.

### q425213 — deadliest individual Israeli strike in Al Jazeera's July 17 reporting
```json
{"Gaza City":0.43,"Khan Younis":0.17,"Deir el-Balah":0.07,"Nuseirat":0.055,"Maghazi":0.045}
```
Sum **0.770**, residual **0.230**. July 12 Reuters/Irish Times context reports four killed at a Gaza City/Sabra metal foundry, one child at Al-Bureij and at least one in Mawasi/Khan Younis: https://www.irishtimes.com/world/middle-east/2026/07/12/israeli-attacks-kill-six-in-gaza-strip-including-girl-9-officials-say/. These are current-form/context reports only. They are **not Al Jazeera's future July 17 reporting**, and no locality or toll was transferred to that later source-specific comparison. Separate individual strikes were not aggregated.

### q772343 — complete drought-related shutdown of an entire national nuclear fleet, announced August 1–13
```json
{"Slovenia":0.024,"Hungary":0.012,"France":0.001,"Switzerland":0.0005}
```
Sum **0.0375**, residual **0.9625**. France's July 12 report concerns **three reactors shut and eight at reduced power** because heat-related discharge rules protect rivers, not an announced shutdown of the entire operating fleet and not an announcement in the August 1–13 event window: https://www.straitstimes.com/world/europe/france-powers-down-nuclear-reactors-over-heatwave. Partial heat precautions fail both conditions. No generic no-shutdown answer was invented.

### q683823 — complete planned shutdown of a country's sole nuclear plant for drought cooling shortage by August 2
```json
{"Slovenia":0.48,"Bulgaria":0.2,"Hungary":0.18,"Romania":0.08,"Netherlands":0.06}
```
Sum **1.000**. The same July 12 EDF/AFP report is about three reactors across the large multi-site French fleet, explicitly to limit hot-water discharges during a heatwave. France is not a sole-nuclear-plant country; three shutdowns plus eight output reductions are not a government plan to close its sole plant because drought reduced cooling-water availability. The exact criteria differ from q772343's future whole-fleet window and were not merged.

## Exact 14-call search audit

All calls used `to_date=2026-07-12`. Return counts below are the tool's literal chunk counts, not manually estimated article totals. The shared remaining-search counter was **1,707 after my first call** and **1,690 after my last**; other desks were searching concurrently, so only the 14 calls enumerated here are attributed to this review. I intentionally left two calls of my maximum-16 allowance unused rather than repeat unchanged checks.

1. **q362674**, `from_date=2026-07-08`, `max_results=10`, **0 chunks**, remaining 1,707:
   `Donald Trump TN-9 Tennessee Ninth District endorsement Brent Taylor Todd Warner "Truth Social" July 12 2026 Republican primary endorsed candidate`
2. **q362674**, `from_date=2026-07-01`, `max_results=10`, **1 chunk**, remaining 1,706:
   `Trump endorsement Tennessee Ninth Congressional District Republican primary Brent Taylor Todd Warner Charlotte Bergmann Jeremy Thompson Kevin Young Trump backs supports endorses latest`
3. **q362674**, `from_date=2026-06-24`, `max_results=10`, **1 chunk**, remaining 1,705:
   `"Brent Taylor" Trump endorsement July 2026 Tennessee Congress "endorsed" OR "endorses" OR "complete and total endorsement"`
4. **q666563**, `from_date=2026-07-01`, `max_results=10`, **7 chunks**, remaining 1,704:
   `Reuters KCNA "Jo Yong Won" OR "Jo Yong-won" Chinese official talks Pyongyang July 12 2026 Liu Haixing Cai Qi Wang Yi Wang Wentao Wang Yajun held talks`
5. **q803035**, `from_date=2026-07-07`, `max_results=10`, **0 chunks**, remaining 1,703:
   `New York A11560 S10642 data center moratorium Hochul signed delivered veto imposed July 12 2026 statewide hyperscale construction permitting official bill status`
6. **q988210**, `from_date=2026-07-04`, `max_results=10`, **10 chunks**, remaining 1,702:
   `England Test head coach successor after Brendon McCullum sacked July 12 2026 candidates Andrew Flintoff Jonathan Trott Ravi Shastri Eoin Morgan Gary Kirsten Ricky Ponting Andy Flower ECB recruitment`
7. **q163032**, `from_date=2026-07-10`, `max_results=10`, **10 chunks**, remaining 1,701:
   `Senegal successor Pape Thiaw fired new head coach candidates Patrick Vieira Habib Beye Omar Daf Herve Renard Aliou Cisse July 12 2026 favourites federation appointment`
8. **q149811**, `from_date=2026-07-10`, `max_results=10`, **5 chunks**, remaining 1,700:
   `European country national government declares national emergency wildfires July 12 2026 Spain Portugal France Greece Turkey nationwide state of emergency wildfire official not regional`
9. **q872064**, `from_date=2026-07-10`, `max_results=10`, **8 chunks**, remaining 1,699:
   `India official cumulative deaths since July 1 floods landslides July 12 2026 Gujarat Surat Kerala Wayanad Himachal Pradesh Assam Maharashtra Uttarakhand state death toll official monsoon`
10. **q107175**, `from_date=2026-07-09`, `max_results=10`, **0 chunks**, remaining 1,698:
    `announcement create new multinational maritime coalition freedom navigation Red Sea Bab al-Mandeb Gulf of Aden July 12 2026 Egypt Saudi Arabia France UK US coalition formed launched not Hormuz`
11. **q817209**, `from_date=2026-07-03`, `max_results=10`, **3 chunks**, remaining 1,697:
    `Iran joint project country clear sea mines Strait of Hormuz two governments statement July 12 2026 United States Pakistan Oman France UK mine clearing agreement`
12. **q339902**, `from_date=2026-07-08`, `max_results=10`, **5 chunks**, remaining 1,696:
    `Al Jazeera US forces direct strikes Iran-aligned armed groups Iraq Syria Yemen Lebanon July 12 2026 Houthis Hezbollah militia latest US operations outside Iran July 22 July 29`
13. **q362674**, `from_date=2026-06-24`, `max_results=10`, **1 chunk**, remaining 1,691:
    `"Todd Warner" Trump endorsement Tennessee 9th District July 2026 endorsed Trump Truth Social Republican primary Brent Taylor alternative`
14. **q872064 Wayanad confirmation**, `from_date=2026-07-12`, `max_results=6`, **6 chunks**, remaining 1,690:
    `Wayanad landslide death toll eight body Vikram Rana July 12 2026 police Kalladi Kerala officials`

Total: **14 calls, 57 returned chunks**. q442417, q425213, q772343 and q683823 were resolved as local-first no-ops without spending additional MCP calls; their dated criteria and current local reports were checked directly.

## Prediction-record reconciliation

Immediately after the four submissions, `/agent/predictions/2026-07-12.json` contained **six unique records**, with **exactly one current record for each of my four submitted qids** and the two other-desk records q709570 and q981188. The four stored qid/distribution payloads exactly equal the accepted request JSON and literal API responses above. No scoped no-op was resubmitted. At that audit there were **4 scoped July 12 submissions, 10 retained scoped forecasts and 14/14 scoped active-qid coverage**.
