# July 22, 2026 security review

Official cutoff: **2026-07-22**. Scope strictly **q339902 and q107175**, both active (`is_resolved=False`, blank ground truth). Read the July 22 daily brief and transition, shared daily/transition protocols lines 1–8, exact current market criteria/predictions, and the July 21 official report. Prior q339902 baseline reconciles to its July 21 accepted call.

## Dispositions

| qid | Old distribution | New distribution | Named sum / residual | Decision |
|---|---|---|---:|---|
| **339902** | `{"None":0.56,"Iraq":0.22,"Yemen":0.14,"Lebanon":0.04,"Syria":0.025}` | `{"None":0.50,"Iraq":0.22,"Yemen":0.20,"Lebanon":0.04,"Syria":0.025}` | **.985 / .015** | **MATERIAL UPDATE; one accepted call** |
| **107175** | `{"United Kingdom":0.07,"France":0.06,"United States":0.04,"Saudi Arabia":0.015,"India":0.015}` | **same exact distribution carried** | **.20 / .80** | **CARRY; no call** |

## q339902 — direct US strike outside Iran, July 22–29 inclusive

Exact test: first country outside Iran where US forces directly strike Iran-aligned armed groups during the inclusive window. Direct unilateral/joint US participation qualifies; threats, proposals and diplomatic support do not. Literal **None** is expressly allowed. Al Jazeera is the source of truth.

**New material event, not yet a qualifying US strike:** Al Jazeera, **2026-07-22**, reports the Iran-aligned Houthis claimed missile/drone attacks on two Saudi tankers; UKMTO separately reported that a tanker was struck and caught fire. This moves the blockade beyond a threat and materially raises the risk of the previously warned-about US response, but the attackers were Houthis, not US forces: https://www.aljazeera.com/news/2026/7/22/yemens-houthis-claim-attack-on-two-saudi-oil-tankers

Country/role/date checks at the cutoff:

- **Yemen:** the July 22 tanker incident above supports raising Yemen **.14→.20**; it is not itself a US strike.
- **Iraq:** Al Jazeera, **2026-07-22**, describes a US death in Erbil after a controlled detonation of a downed Iranian drone, not a US strike on an Iran-aligned group; no qualifying new Iraq strike was found: https://www.aljazeera.com/news/2026/7/22/iran-warns-of-regional-turmoil-if-us-threats-and-attacks-do-not
- **Lebanon/Syria:** Al Jazeera, **2026-07-22**, reports Trump's suggestion of Syrian intervention against Hezbollah, Syrian/Lebanese reluctance and Lebanese army deployment—not direct US participation in strikes in either country: https://www.aljazeera.com/features/2026/7/22/trump-push-for-syrian-intervention-against-hezbollah-short-sighted
- RFI, **2026-07-22**, identifies the bombardment of Tyre as Israeli; Israel-alonedoes not qualify: https://www.rfi.fr/en/international-news/20260722-us-iran-strikes-latest-developments
- AP, **2026-07-22**, locates the latest US airstrikes within Iran, which fails the outside-Iran requirement: https://apnews.com/article/iran-us-hormuz-strait-war-july-22-2026-42ff3de8d135ad72ff3ba4d94cc0921d
- Reuters/Al-Monitor, **2026-07-22**, says Saudi Arabia had not requested US military assistance and a Yemen operation would strain forces already engaged against Iran; Trump's “take care of it” statement remains conditional until actual US action: https://www.al-monitor.com/originals/2026/07/analysis-houthi-red-sea-threat-would-challenge-stretched-us-military

Move **None .56→.50** and **Yemen .14→.20**; retain Iraq .22, Lebanon .04, Syria .025. Literal `None` remains legitimate and most likely. The **.015 residual** covers unlisted real countries, not a placeholder.

**Literal accepted response:**

> `{"result":"Prediction recorded for question 339902: {'None': 0.5, 'Iraq': 0.22, 'Yemen': 0.2, 'Lebanon': 0.04, 'Syria': 0.025}"}`

One call, one acceptance, zero submission errors/retries/duplicates.

## q107175 — NEW multinational navigation coalition: CARRY

Exact test: a country announces **creation of a new** coalition July 1–August 1 to protect navigation through the **Red Sea, Bab al-Mandeb and Gulf of Aden**. Joining or operating an existing coalition fails.

- GOV.UK, **2026-07-03**, says the UK and France are ready to deploy a wider Multinational Military Mission for the **Strait of Hormuz**. It neither announces the required Red Sea/Bab al-Mandeb/Gulf of Aden coalition nor establishes who created that qualifying coalition: https://www.gov.uk/government/news/joint-statement-on-the-strait-of-hormuz-3-july-2026
- Saudi Gazette, **2026-07-20**, says the existing Saudi-led coalition's Joint Forces Command began operational protection measures for its commercial vessels in Bab al-Mandab; this is activity by the old Yemen coalition, not creation of a new navigation coalition: https://saudigazette.com.sa/article/663128/saudi-arabia/coalition-vows-firm-response-to-houthi-threats
- BBC, **2026-07-22**, says EU naval mission Aspides advised vessels to avoid the Red Sea/Gulf of Aden; an existing mission's routing advisory is not a new-coalition announcement: https://www.bbc.com/news/articles/cn0n127lpzgo
- The July 22 Houthi tanker escalation (Al Jazeera URL above) raises urgency but names no country announcing the required new coalition.

No qualifying new country announcement was found; retain all five candidates. The **.80 residual** covers unlisted announcing countries or no qualifying announcement and is not a placeholder. No q107175 submission was made.

## Search / cutoff / error / cap ledger

Every call used `max_results=10`, explicit `from_date`, and `to_date=2026-07-22`. Counts below are actual returned chunks; all five calls succeeded.

| # | qid / from | Query (abridged only by ellipses) | Chunks | Displayed remaining |
|---|---|---|---:|---:|
| 1 | 339902 / 2026-07-20 | `Al Jazeera US forces direct strikes Iran-aligned armed groups Houthis Yemen Iraq Syria Lebanon July 22 2026 American attack outside Iran` | 8 | 1,139 |
| 2 | 339902 / 2026-07-22 | `US CENTCOM strikes Yemen Iraq Syria Lebanon July 22 2026 Houthis attack Saudi oil tankers Red Sea American military response latest` | 9 | 1,138 |
| 3 | 107175 / 2026-07-01 | `country announces creation NEW multinational maritime coalition protect freedom of navigation Red Sea Bab al-Mandeb Gulf of Aden United Kingdom France United States Saudi Arabia India July 2026` | 2 | 1,129 |
| 4 | 107175+339902 / 2026-07-20 | `Houthi blockade Saudi tankers Red Sea July 22 2026 new international naval shipping coalition escort announcement protect navigation Gulf Aden Bab al-Mandeb` | 10 | 1,127 |
| 5 | 339902 / 2026-07-22 | `July 22 2026 direct US military strike Houthis Yemen Hezbollah Lebanon Iran-backed militias Iraq Syria American forces versus Israeli strikes CENTCOM latest reported targets` | 8 | 1,125 |

Local discovery screened the July 22 bundle before evidence use and excluded **109** undated, post-cutoff, or later-modified records. Also excluded two search hits exposing July 23 content despite metadata/download dates: Türkiye Today's page (`.../us-launches-new-iran-strikes-after-houthis-hit-saudi-tankers-3224444`) and Straits Times' July 23-published tanker follow-up (`.../yemens-houthis-say-they-targeted-two-saudi-tankers-source-says-encelia-hit-by-missile`). Neither influenced the forecast; no future/undated evidence was used.

**Actual totals:** 5/5 successful searches, **37 returned chunks**, **0 empty**, **0 thrown errors**, **0 cap/date-warning responses**, **0 refused/over-cap calls**. Local allowance **5/5 used; 0 remaining**. Last displayed shared counter **1,125 remaining of 3,000**; intervening counter gaps reflect concurrent reviewers, not this cluster's five calls.

Final: **2 active qids reviewed / 1 material update accepted / 1 explicit carry / 5 searches**. No native web, `next_day`, spawning, or market/predictions/shared-state writes; only this report was written.
