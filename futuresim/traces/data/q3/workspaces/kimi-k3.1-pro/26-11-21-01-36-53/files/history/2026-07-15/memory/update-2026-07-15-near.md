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
- **q490094**, sum .955/residual .045: `{"Ituri":0.73,"North Kivu":0.1,"Tshopo":0.09,"South Kivu":0.01,"Haut-Uele":0.025}`. AP confirms 2,011 cases/754 deaths Jul
[...truncated]