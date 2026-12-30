# July 21, 2026 official/security review

Scope: **q149811, q126882, q918398, q107175, q339902 only**. Official simulated cutoff **2026-07-21**. Read the July 21 daily brief, daily/search/transition protocols, July 21 transition, July 20 `_officials.md` and `_rotation.md`, exact `market.csv` rows, June 28 q107175 review, and immutable accepted exports. All five rows remain `is_resolved=False` with blank `ground_truth`; no completed event is inferred from nonoccurrence searches.

## Forecast dispositions

| qid | Latest accepted baseline | July 21 disposition | Named sum / residual |
|---|---|---|---|
| **149811** | `{"Portugal":0.82,"Spain":0.025,"Greece":0.02,"France":0.015,"Albania":0.005}` | **CARRY; no call** | **.885 / .115** |
| **126882** | `{"Rockets":0.39,"Aerial bombs":0.37}` | **CARRY; no call** | **.76 / .24** |
| **918398** | `{"Istanbul Park":0.12,"Algarve International Circuit":0.06,"Baku City Circuit":0.06,"Marina Bay Street Circuit":0.04,"Imola Circuit":0.02}` | **CARRY; no call** | **.30 / .70** |
| **107175** | `{"United Kingdom":0.07,"France":0.06,"United States":0.04,"Saudi Arabia":0.015,"India":0.015}` | **CARRY; no call** | **.20 / .80** |
| **339902** | `{"None":0.63,"Iraq":0.23,"Yemen":0.06,"Lebanon":0.04,"Syria":0.025}` | **MATERIAL UPDATE accepted** (below) | old **.985 / .015** |

Carried distributions are existing accepted forecasts, not new submissions. Residuals cover unlisted real outcomes and, where applicable, no qualifying occurrence; no placeholder outcome was added.

## q149811 — first NATIONAL European wildfire emergency: CARRY

Criterion: first national-government declaration because of wildfires during July 1–25; regional/local declarations alone fail. Portugal's earlier nationwide **alert** remains the source of terminology uncertainty, not a newly declared or certain event.

- Greek Climate Crisis/Civil Protection Ministry, **2026-07-21**, lists a category-5 fire-danger **alert** for July 22 and earlier risk/readiness releases, not a national emergency declaration: https://civilprotection.gov.gr/en/deltia-tupou?field_omilia_value=2&field_omilia_value_op=not&filter_content_type=deltio_typoy
- Xinhua, **2026-07-21**, reports two firefighter deaths near Bordeaux and Gironde's departmental red forest-fire alert, but no French national emergency: https://english.news.cn/europe/20260721/ca5d969cbc30443b8ca9a7b90540be0e/c.html
- France in English, **2026-07-20**, describes Var/Landes departmental measures only: https://franceinenglish.com/p/france-battles-growing-forest-fires-as-new-aerial-firefighting-solutions-emerge
- Prior official Portuguese Government, **2026-07-02**, declared `situação de alerta`, not textually `estado de emergência`; local July 21 screening found no later qualifying national declaration: https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental-

No new evidence resolves the Portuguese ordinary-language alert/emergency issue or establishes an earlier/new national declaration. Carry; this active question is **not** treated as resolved.

## q126882 — first COMPLETED OPCW-verified munition destruction: CARRY

Criterion: munition type in Syria's first completed verified operation, reported to UNSC by September 3. Discovery, approval, preparations and schedules do not qualify.

- OPCW, **2026-07-09**, approved a Category 3 destruction-verification plan and referred to preparations/next steps, not destroyed rockets or bombs: https://www.opcw.org/media-centre/news/2026/07/executive-council-reinstates-rights-and-privileges-syria-under-chemical
- AP, **2026-07-09**, reports approved plans to destroy recently declared stockpile, not a completed first operation/type: https://apnews.com/article/syria-chemical-weapons-opcw-ae5758b9dca006ff8a15acb78d23f358
- UN Meetings Coverage, **2026-07-21**, returned only a Syria meeting-index stub with no destruction details; it cannot establish completion or a munition type: https://press.un.org/en/blog/sc16418

Two bounded fresh checks found no completion report. Carry the close Rockets/Aerial bombs baseline and .24 residual; neither operation nor outcome is asserted complete.

## q918398 — first official F1 replacement venue after May 1: CARRY

- GPblog, **2026-07-21**, says Bahrain restoration has been abandoned but explicitly states **no replacement has yet been officially confirmed**. Portimão remains the strongest contingency and a second Baku race merely another possibility: https://www.gpblog.com/en/analysis/why-formula-1-abandoned-bahrain-as-millions-hang-on-qatar-and-abu-dhabi-decision
- This is consistent with GPblog, **2026-07-20**, which also described Portimão/Baku contingencies and no decision: https://www.gpblog.com/en/exclusive-news/formula-1-cancels-additional-grand-prix-due-to-ongoing-war

Cancellation is not venue selection; negotiations/candidate strength are insufficient. No material relative-candidate change beyond July 20, so carry all five circuits and .70 residual.

## q107175 — country announcing a NEW multinational navigation coalition: CARRY

- Al Jazeera, **2026-07-20**, calls this a new phase between the Houthis and the Saudi-led coalition that has backed Yemen's government **since 2015**, not creation of a new coalition: https://www.aljazeera.com/news/2026/7/20/yemens-houthis-declare-naval-blockade-of-saudi-arabia-what-to-know
- Bloomberg/Hindustan Times, **2026-07-21**, says the existing coalition began operational measures for its commercial vessels; Saudi Arabia separately pledged necessary measures. Neither is announcement of a new qualifying coalition: https://www.hindustantimes.com/world-news/saudiled-coalition-in-yemen-vows-to-protect-ships-from-houthis-amid-maritime-blockade-threats-101784615157900.html
- Saudi Gazette, **2026-07-20**, likewise reports the existing Joint Forces Command implementing protection measures: https://saudigazette.com.sa/article/663128/saudi-arabia/coalition-vows-firm-response-to-houthi-threats

The dedicated July 1–21 new-coalition search returned zero chunks. Existing-coalition activity/joining does not qualify; carry ranking and .80 residual.

## q339902 — direct US strike outside Iran, July 22–29: UPDATE

New evidence raises Yemen risk but **does not report a qualifying strike**. The exact no-event key `None` is explicitly allowed by the criterion; current US attacks inside Iran do not qualify.

- Al Jazeera, **2026-07-20**: Iran-aligned Houthis declared an immediately effective Saudi maritime embargo, had fired ballistic missiles at Abha, and threatened further escalation; implementation and any return to international-shipping attacks remained unclear: https://www.aljazeera.com/news/2026/7/20/yemens-houthis-declare-naval-blockade-of-saudi-arabia-what-to-know
- Al Jazeera, **2026-07-21**: Saudi/Houthi ceasefire deterioration opens a potential new front in the US-Iran war, while actual embargo implementation remains uncertain: https://www.aljazeera.com/news/2026/7/21/saudi-condemns-houthi-blockade-how-will-the-rest-of-the-world-be-impacted
- The Hill, **2026-07-21**: Trump said “so far, it hasn't happened”; if Houthis actually impose the blockade, the US will “take care” of it, citing prior US strikes. This is new conditional strike-risk evidence, not an event: https://thehill.com/homenews/administration/5980851-trump-red-sea-houthi-blockade/
- AP, **2026-07-21**, locates the latest US airstrikes in the Islamic Republic itself: https://apnews.com/article/iran-us-hormuz-strait-war-july-21-2026-1664f6a4dad005a99771b2ad15213585
- Ynet, **2026-07-21**, reports Iran itself attacked Iraqi Kurdistan while the Islamic Resistance in Iraq denied recent attacks on US bases, modestly tempering Iraq relative to Yemen: https://www.ynetnews.com/article/rkzqau3vmg

Changed `None .63→.56`, `Iraq .23→.22`, `Yemen .06→.14`; retained `Lebanon .04`, `Syria .025`. Literal one-call accepted response:

> `{"result":"Prediction recorded for question 339902: {'None': 0.56, 'Iraq': 0.22, 'Yemen': 0.14, 'Lebanon': 0.04, 'Syria': 0.025}"}`

New exact distribution: `{"None":0.56,"Iraq":0.22,"Yemen":0.14,"Lebanon":0.04,"Syria":0.025}`; named sum **.985**, residual **.015** for other real countries. One submission, one acceptance, zero submission errors/retries; four other qids had no call.

## Actual search / error / cap / remaining ledger

All eight calls used `max_results=10`, explicit `from_date` and `to_date=2026-07-21`. Every cited source publication is July 21 or earlier. Local July 21 article discovery was free and filtered out undated/post-cutoff/modified-after-cutoff records; no future/anomalous page was used. Displayed global remaining counters may reflect concurrent reviewers and are not ordered attribution.

| # | qid / from | Exact query (abbreviated only by ellipsis) | Chunks | Result / displayed remaining |
|---|---|---|---:|---|
| 1 | 149811 / 2026-07-17 | `Europe wildfires national emergency declaration Portugal Spain Greece France Albania national government July 20 21 2026` | 4 | Jul 20–21 alerts/local response; **1,185** |
| 2 | 126882 / 2026-07-09 | `Syria OPCW completed verified destruction first chemical munitions rockets aerial bombs UN Security Council July 20 21 2026` | 3 | UN stub plus Jul 9 plans; **1,181** |
| 3 | 918398 / 2026-07-18 | `Formula One official announcement Bahrain Grand Prix replacement venue circuit Portimao Baku Istanbul July 20 21 2026` | 1 | Jul 21 no replacement confirmed; **1,178** |
| 4 | 107175 / 2026-07-01 | `country announces creation NEW multinational maritime coalition protect navigation Red Sea Bab al-Mandeb Gulf of Aden July 2026` | 0 | Empty; **1,177** |
| 5 | 339902 / 2026-07-15 | `US forces direct strikes Iran-aligned armed groups Iraq Yemen Syria Lebanon July 22 July 29 planned imminent July 21 2026` | 10 | US strikes inside Iran; Houthi/Hezbollah/Iraq context; **1,176** |
| 6 | 126882 / 2026-07-20 | `Syria OPCW UN Security Council July 21 2026 Director-General report completed verified destruction rockets aerial bombs Al Qutayfah` | 1 | UN meeting stub only; **1,173** |
| 7 | 107175+339902 / 2026-07-20 | `Saudi-led coalition Yemen steps protect Red Sea shipping new multinational coalition US response Houthi blockade July 20 21 2026` | 10 | Existing coalition operations, Trump warning; **1,172** |
| 8 | 339902 / 2026-07-20 | `Al Jazeera Houthis Saudi maritime blockade Trump response US strike Yemen Red Sea July 20 21 2026` | 10 | Al Jazeera Jul 20–21 context and corroboration; **1,171** |

Total: **8/8 cap used, 39 chunks, 1 empty result, 0 thrown search errors, 0 displayed date-cap warnings**. Last displayed shared counter: **1,171 remaining of 3,000**. Eight calls are actual usage, not an assumption that another cap was consumed. No native web, `next_day`, spawning, or market/predictions/shared-state edits; only this report was written.

Final: **5 active qids reviewed / 4 carried / 1 material update accepted / 8 searches**.
