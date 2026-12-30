# July 11 near-term/events review

## Scope, evidence discipline and outcome

Evidence cutoff is **2026-07-11 inclusive**. Exact scope was **q442417, q107175, q339902, q872064, q149811, q362674, q666563, q803035**. All eight were checked as `is_resolved=False` in the current `/agent/workspace/market.csv`. **q66613 was excluded from research actions and submission** because it is now resolved (`is_resolved=True`, truth **Zhejiang**); Bavi search collisions were treated as a different storm and were not transferred to Noul. Previously scoped q902592 was not in this review.

Before searching, I reconciled the then-current **17** dated prediction files, June 24 through July 10, latest-per-qid, and read `/agent/workspace/memory/update-2026-07-10-near.md`, `/agent/workspace/memory/update-2026-07-10-main.md`, `/agent/workspace/memory/MEMORY.md`, `/agent/workspace/memory/CALIBRATION.md`, `/agent/workspace/memory/PLAYBOOK.md` and the search-budget note. The controlling q803035 forecast is the July 10 parent correction back to **New York .60**, not the superseded .88 submission recorded earlier in the near ledger.

Outcome: **8 active scoped qids reviewed; 0 material revisions; 8 deliberate no-ops; 9 targeted MCP searches; 0 submissions; 0 failed submissions; 0 duplicate submissions; 0 resolved/out-of-scope submissions**. No forecast was refreshed merely for age. No generic no-event/void answer was invented for a conditional question. The genuine q339902 **None** option was retained because it is present in the exact current prior and is expressly permitted by the criteria. No `next_day`, Git, native-web or parent-advance action occurred. No market, prediction, accepted-parent or other pre-existing state file was manually edited.

### Local-first archive audit and timestamp exclusions

Local `/agent/workspace/articles/2026/07/11/articles.jsonl` was read first with null-safe `python -I`: **2,005** object records, **0** malformed JSON records, **0** non-object records and **0** missing publication-date records. **1,937** records were metadata-eligible through July 11: **1,447 July 11, 320 July 10, 120 July 9 and 50 earlier**. **68 future-metadata records were excluded: 64 July 12, two July 20 and two July 31**. Raw earliest excluded metadata was July 12; raw latest eligible metadata was July 11.

Visible timestamps in MCP-returned evidence were checked separately rather than relying on indexing date. Examples used in verification were India Today NE **updated July 11 08:57 IST**, Indian Express live **updated July 11 09:54 IST**, and CNN wildfire **published/updated July 11 09:59 ET**. Al Jazeera's US–Lebanon report is visibly July 11. No visibly July 12+ report, future fixture, future-dated snapshot or nominal resolution date was treated as an accomplished event. Host UTC was used only for file reconciliation, never as evidence.

## Exact accepted revisions and API returns

**Affected qids: none. Successful API writes: none. Failed API writes: none.** `mcp__forecast__submit_forecasts` was deliberately not called because no new evidence met the material-change threshold. Consequently there are **no literal API return strings to report**; none are fabricated here.

At the final audit, `/agent/predictions/2026-07-11.json` and `/agent/workspace/memory/accepted-2026-07-11.json` contained the **same three other-desk records and exact distributions**, q329053, q617889 and q981188, with no scoped qid and no q66613. These files were read only and left untouched.

## Deliberate no-ops — exact latest forecasts retained

### q442417 — Noul mainland-China first landfall province

Retain June 24, sum **0.910**, residual **0.090**:
```json
{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}
```

Six search chunks produced no Noul-specific NMC landfall report or current distinct-Noul track. The NMC's July 10 **17:52** result concerned **Bavi**, not Noul: http://www.nmc.cn/publish/cms/view/193c7732328c43d5bc675d708db35c3e.html. A July 1 China Daily **22:18** report described an unnamed tropical depression forecast toward Hainan/Guangdong/Guangxi, not an achieved, identified Noul first mainland crossing: https://www.chinadaily.com.cn/a/202607/01/WS6a4521aaa310986e2b462ff7.html. No storm identity or Bavi/Maysak result was transferred. Since the qualifying July landfall remains conditional and unverified, the province distribution and unallocated void/other residual remain; no synthetic no-landfall option was added or submitted.

### q107175 — country announcing a new Red Sea/Bab al-Mandeb/Gulf of Aden coalition

Retain June 24, sum **1.000**, unallocated residual **0.000**:
```json
{"Egypt":0.42,"Saudi Arabia":0.16,"United Kingdom":0.16,"France":0.14,"United States":0.12}
```

The first three chunks concerned the **Strait of Hormuz**, including the July 3 UK–France statement and proposed multinational mine-clearing/navigation mission, not creation of the required new Red Sea/Bab al-Mandeb/Gulf of Aden coalition: https://www.gov.uk/government/news/joint-statement-on-the-strait-of-hormuz-3-july-2026 and https://bairdmaritime.com/security/naval/naval-ships/iran-rejection-likely-to-sink-joint-uk-france-hormuz-naval-mission. Geography and event gates both fail.

The ninth, broader follow-up returned two additional non-qualifying items. Somalia's July 9 approval is a **bilateral Egypt–Somalia maritime transport/port-development MoU**, not a new multinational navigation coalition; a separate Saudi–Somali ministerial expression of support for navigation is not a coalition creation announcement: https://saxafimedia.com/somalia-maritime-cooperation-deal-egypt/. NATO's July 10 flagship projects deepen cooperation under the existing Istanbul Cooperation Initiative and do not identify a country announcing the specified new coalition: https://www.nato.int/en/news-and-events/articles/news/2026/07/10/nato-deepens-security-cooperation-with-gulf-countries-through-the-launch-of-flagship-projects. Joining/extending an existing coalition was not substituted for creating a new one. No no-announcement answer was added.

### q339902 — US strike on Iran-aligned groups outside Iran, July 22–29

Retain June 24, sum **1.000**, unallocated residual **0.000**:
```json
{"Iraq":0.4,"Yemen":0.3,"Syria":0.13,"Lebanon":0.09,"None":0.08}
```

Four current chunks did not produce direct US participation in a qualifying current regional-proxy strike. Al Jazeera reports approximately 80–90 US attacks on military targets **inside Iran** on July 8–9, which fail the required outside-Iran geography and Iran-aligned-group target test: https://www.aljazeera.com/news/2026/7/9/us-iran-launch-more-attacks-as-mediators-urge-warring-sides-to-uphold-mou and https://www.aljazeera.com/news/2026/7/8/us-says-conducting-new-wave-of-strikes-on-iran-as-ceasefire-falters-2. Its July 11 report describes US–Lebanese military talks and **Israeli**, not direct US, attacks in Lebanon: https://www.aljazeera.com/news/2026/7/11/us-lebanese-delegations-meet-to-discuss-israeli-pilot-zones-withdrawal. Threats, Israeli operations and strikes on Iran itself were not relabelled.

The actual scoring window, **July 22–29 inclusive**, is still future. Neither a current strike nor lack of one resolves that window. Existing **None .08** is a real answer expressly supported by the criteria and exact active prior, not a synthetic placeholder; it was left unchanged rather than raised merely because no qualifying strike has happened yet.

### q872064 — official cumulative July 1–August 5 state flood/landslide toll

Retain July 10, sum **0.890**, residual **0.110**:
```json
{"Gujarat":0.28,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.15,"Kerala":0.12}
```

Eight chunks supplied fresh incident reporting but no cleaner official all-state cumulative July 1+ comparison that justified changing the July 10 distribution. India Today NE, visibly updated **July 11 08:57 IST**, reports five more generic rain-related deaths, one Himachal death from falling boulders and a teenager's death amid Uttarakhand landslides; it also repeats Arunachal Pradesh's current flood toll of seven: https://www.indiatodayne.in/assam/story/rain-chaos-across-india-mizoram-tripura-reel-under-floods-uttarakhand-himachal-highways-blocked-1422316-2026-07-11. The Indian Express live page was visibly updated **July 11 09:54 IST**, but its nationwide “more than ten rain-related deaths” is not a qualifying state total: https://indianexpress.com/article/india/today-india-breaking-news-live-updates-11-july-2026-monsoon-landslides-uttarakhand-himachal-surat-floods-10781475/.

The July 10 Surat police flood lower bound of at least 21 remains the basis for Gujarat's lead; it was not added to the separate Surat/generic-rain 17 count. Wayanad's seven flood/landslide-wave toll, Arunachal's seven, HP's fresh boulder incident and Uttarakhand's fresh landslide death were not mechanically stitched into incompatible historical umbrella totals. **No June totals, generic nationwide rain deaths, electrocutions, lightning, tree/building/wall collapses, road accidents, foreign tolls or city/district-as-state totals were added.** Uttarakhand, Arunachal Pradesh and every unlisted state remain live in the **.110 residual**. August 5 cumulative official comparison remains unresolved; current Gujarat leadership is not presented as final resolution.

### q149811 — explicit European national wildfire emergency

Retain July 8, sum **0.925**, residual **0.075**:
```json
{"Portugal":0.48,"France":0.2,"Greece":0.13,"Spain":0.075,"Turkey":0.04}
```

Three chunks showed severe fires but no new explicit national-government emergency declaration. CNN, visibly **July 11 09:59 ET**, reports at least 12 Spanish deaths and nearly 20 missing with attribution to regional officials; it does not establish a Spanish national declaration: https://www.cnn.com/2026/07/11/europe/spain-france-wildfires-heat-intl. The July 11 Basilicata item explicitly says **regional crisis
[...truncated]