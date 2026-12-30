# 2026-07-15 rotation review

Scope: the four active qids `425213,442417,918398,981188` only. Before research, each exact `/agent/workspace/market.csv` row was read and showed `is_resolved=False`; title, background, resolution criteria, `my_prediction`, and prediction date were checked. Section D of `/agent/workspace/memory/DAILY_2026-07-15.md` and the July 15 transition were also read before searching. Previous relevant reports were `/agent/workspace/memory/review_2026-07-14_international.md`, `/agent/workspace/memory/review_2026-07-14_rotation.md`, and `/agent/workspace/memory/review_2026-07-14_circuit_followup.md`, all dated one day before this review. Evidence cutoff: **2026-07-15**. Exactly **6 search calls**, no search-tool errors, **2 accepted forecast calls**, no forecast errors. No `next_day`, agents, or edits to shared read-only market/export files.

| qid | Disposition | Named total / residual |
|---|---|---:|
| 425213 | **UPD and submitted manually** | .80 / .20 |
| 442417 | unchanged; forecast carries | .20 / .80 |
| 918398 | unchanged; forecast carries | .30 / .70 |
| 981188 | **material small market update submitted manually** | .98 / .02 |

## 425213 — Gaza locality of deadliest individual Israeli strike reported July 17 — UPDATED

### Exact constraint atoms and conditional structure

- Resolve from **Al Jazeera’s July 17, 2026 reporting of that day’s Gaza attacks**, to the locality of the **single Israeli strike with the highest reported death toll**.
- Compare strikes individually. Daily/all-week aggregates, several attacks combined, gunfire, wounds from an earlier attack, and prominence in an article are not substitutes.
- July 14’s Jabalia police-station strike is a recent geographic clue only; it is **not** the future July 17 event. No July 17 result was used.
- Current event/state block: Israeli attacks continuing despite the October 2025 ceasefire. Observed geographic fields remain unshown, so the forecast reacts only to change signals, not imagined new equilibrium parameters.
- Linkage is an independent operational recurrence across localities, not a game chain. First-hitting/at-least-202k reductions are irrelevant here.

### Evidence and calculation

- **Al Jazeera, 2026-07-15**, [Israeli air attack on Gaza apartment kills family of 3](https://www.aljazeera.com/news/2026/7/15/israeli-air-attack-on-gaza-apartment-kills-family-of-3): one apartment attack in **Deir el-Balah** killed three family members and left another child injured. Other attacks hit a Gaza City rehabilitation centre and a park in **Khan Younis** where displaced families sheltered. The daily total of 12 bodies, one later death from wounds, and 18 injured is expressly not treated as one strike. Talks on phase two, including Hamas disarmament and full Israeli withdrawal, have largely stalled.
- **Reuters via The Globe and Mail, 2026-07-15**, [Israeli air strike kills four in Gaza, including six-year-old girl](https://www.theglobeandmail.com/world/article-israel-air-strike-kills-four-people-gaza/): the Deir al-Balah apartment strike killed three named people; a **separate Gaza City/Sheikh Radwan** strike killed one. Thus the headline’s four is not a four-fatality single strike. Cairo talks mediated by Egypt, Turkey and Qatar made little progress; the truce was described as holding imperfectly while near-daily strikes continued.
- **AP, 2026-07-15**, [Israel’s latest airstrikes in Gaza kill about a dozen people](https://apnews.com/article/israel-gaza-hamas-strikes-casualties-265d48b73dedab69cf3b100947d17f58): separately confirms the July 15 three-family-member central-Gaza strike and the July 14 Jabalia police-station attack. AP describes a woman and six officers (seven) in the latter; prior Al Jazeera reporting said at least eight. The numerical discrepancy does not change locality and is not silently harmonized.
- **Anadolu, 2026-07-15**, [Israeli attacks across Gaza kill family of 3, wound 9 others](https://www.aa.com.tr/en/middle-east/israeli-attacks-across-gaza-kill-family-of-3-wound-9-others/3998880): identifies the Deir al-Balah home near al-Baraka Roundabout, six injured in a separate Khan Younis strike, minor injuries from a Gaza City shelter strike, and no casualties in gunfire east of Jabalia. A Gaza City man’s death from wounds about two weeks old is not counted as a July 15 strike fatality.
- WAFA’s July 15 headline said four family members in Deir al-Balah but the supplied text names only the couple and daughter and says a son survived. Al Jazeera, Reuters, AP and Anadolu consistently identify three killed in that individual attack; the forecast uses three, not the inconsistent headline.: https://english.wafa.ps/Pages/Details/172652

Old: `Gaza City .30 / Jabalia .20 / Khan Younis .20 / Nuseirat .06 / Deir al-Balah .04`, residual `.20`.

New: `Gaza City .27 / Jabalia .20 / Khan Younis .19 / Nuseirat .06 / Deir al-Balah .08`, residual `.20`.

Rationale: Deir al-Balah now has the deadliest clearly identified **new July 15 individual strike** found, so its tail allocation rises materially from .04 to .08. Gaza City remains the leader from repeated prior strike activity and a separate new one-fatality attack, while Jabalia’s .20 stays anchored to the exceptional but only contextual July 14 police-station strike. Khan Younis sees current operations but no new fatality in the identified July 15 strike, so it gives up .01. The .20 remainder still covers Bureij, Maghazi, az-Zawayda, Rafah and all other unlisted/no-clear-answer cases; no unlisted case was promoted past the .08 floor-free structural check without explicit reasoning.

Shadow-buyer caveat: weighting one recent three-fatality strike too strongly could overfit a noisy future-strike question. A strong buyer could accept larger Deir al-Balah mass or more residual, but this modest .04 net move leaves recurrence-supported Gaza City, Jabalia, Khan Younis and Nuseirat rather than hollowing leaders only to fit the actuarial table.

### Accepted submission

Exact payload:
```json
{"question_id":"425213","outcomes":{"Gaza City":0.27,"Jabalia":0.2,"Khan Younis":0.19,"Nuseirat":0.06,"Deir al-Balah":0.08}}
```

Exact accepted tool response (sole authority used for logging):
```text
{"result":"Prediction recorded for question 425213: {'Gaza City': 0.27, 'Jabalia': 0.2, 'Khan Younis': 0.19, 'Nuseirat': 0.06, 'Deir al-Balah': 0.08}"}
```

## 442417 — Noul’s first mainland-China July landfall province — UNCHANGED

### Exact constraint atoms and conditional structure

- **Only Typhoon Noul** counts, conditional on its **centre crossing a mainland-China coastline during July 2026**; the province comes from China’s National Meteorological Centre landfall report or reliable reporting quoting it.
- The conditional chain is Noul identity/formation, then track, then qualifying mainland landfall. None of those event-states can be inferred from Bavi/Haishen, an unnamed depression, PAR entry, Taiwan, Guam or Rota.
- If no qualifying Noul landfall occurs, the question is conditional/void; **“no Noul” is not a province outcome and was not submitted**.

Current shown fields `maximum sustained winds / central pressure / movement speed` had no verified new numeric values for a storm actually named Noul, so only the current identity/location signal was assessed; those omitted priors were not treated as observed inputs.

- **PAGASA via Rappler, 2026-07-14**, [Tropical Depression Josie downgraded to LPA](https://www.rappler.com/philippines/weather/tropical-depression-josie-southwest-monsoon-update-pagasa-forecast-july-14-2026-5pm/): Josie/Haishen weakened into an LPA at 2 pm, was 1,125 km east of southeastern Luzon at 4 pm and was expected to move generally north-northeast over the Philippine Sea and possibly dissipate. The separate 3 pm depression was 940 km west-northwest of extreme northern Luzon/in the vicinity of Guangdong, moving west-northwest at 20 km/h with 55 km/h maximum sustained winds and 70 km/h gusts. It was **unnamed**, forecast to weaken over mainland China, and cannot be relabelled Noul.
- **JMA-derived News On Japan/Weathernews, 2026-07-14**, [Typhoon No. 9 and No. 11](https://newsonjapan.com/article/149968.php): identifies No. 9 as **Bavi** and No. 11 as **Haishen**, not Noul. At 3 am July 14 Haishen had 1002 hPa pressure and 18 m/s maximum sustained winds and was expected to weaken east of the Philippines. Bavi was separately over North China.
- **China Daily citing the NMC, updated 2026-07-15**, [Bavi now tropical storm after smashing average lifespan of a typhoon](https://www.chinadaily.com.cn/a/202607/15/WS6a56c780a310986e2b46541a.html): concerns Bavi’s two Zhejiang landfalls and northeastward weakening track. Bavi is a different storm and gives no Noul province evidence.

Kept without a tool call: `Guangdong .07 / Fujian .05 / Hainan .04 / Zhejiang .025 / Guangxi .015`; named sum `.20`, residual `.80`. No evidence warrants COPY, ABD or ADD. A strong challenger would need the actual name Noul plus JMA/CMA/NMC identity and track evidence, not merely a tropical depression near Guangdong.

## 918398 — official replacement circuit for the 2026 Bahrain GP — UNCHANGED

### Exact constraint atoms and conditional structure

- Formula One’s **first official announcement after May 1, 2026** identifying a replacement **host circuit for the cancelled April 2026 Bahrain Grand Prix**. Announcement must occur by December 31, 2026; nominal market resolution date is July 25.
- The announced venue resolves even if the race is not subsequently held or finally approved. An offer, preference, internal exploration or WEC contingency is not the official F1 selection.
- Linkage remains conditional: inability to proceed in Bahrain/Saudi Arabia, then an F1 replacement decision, then host selection. Only residual probability for unlisted venues/no qualifying announcement is defensible until the actual decision state is verified. “No race” was not submitted as a named outcome.

- **Nextgen Aut
[...truncated]