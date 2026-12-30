# July 22 exact-event near desk

Evidence cutoff **2026-07-22 inclusive**. Owned scope only: **q339902, q149811, q126882, q107175, q971524, q202511**. Used exactly **12 MCP `search_news` calls**, all capped at July 22, plus local article full text through July 22. No native web, no `next_day`, no delegation, and no market/prediction-file editing. Both owned memory files were initialized before research; the acceptance manifest contains actual accepted writes only.

## Active status and chronology checked before research/submission

All six full `market.csv` rows were read: `is_resolved=False`, blank ground truth. All **28 pre-existing dated prediction files** were examined chronologically before any submission. Latest-wins baselines and exact gates were:

| qid | Actual archived lineage | Pre-review latest distribution | Literal resolving event |
|---|---|---|---|
| 339902 | Jun24, Jul21 | Iraq .36 / Yemen .37 / Syria .10 / Lebanon .05 / **None .12** | Direct physical U.S. participation in strikes on Iran-aligned groups in a country outside Iran, July 22–29 inclusive; contemporaneous Al Jazeera reporting, supported where available by military statements. Threats/proposals/diplomacy do not qualify. |
| 149811 | Jun24, Jul8, Jul13, Jul15 | Portugal .86 / France .04 / Greece .025 / Spain .015 / Turkey .005, sum .945 | National-government declaration of a **national emergency because of wildfires**, July 1–25, in official/reliable reporting by July 25. Regional/local declarations alone do not qualify; nominal resolution date July 23 does not shorten criteria language. |
| 126882 | Jun24 | aerial bombs .58 / rockets .30 / artillery shells .05 / mortar bombs .04 / barrel bombs .03 | Type actually destroyed in Syria's **first OPCW-verified chemical-munitions destruction operation since 2014**, reported to the UNSC by Sep03. Plans/scans/preparations/discovery are insufficient. |
| 107175 | Jun24, Jul20 | Egypt .38 / Saudi Arabia .20 / United Kingdom .16 / France .14 / United States .12 | Country announcing **creation of a new multinational maritime coalition**, July 1–Aug1, expressly to protect navigation through the Red Sea, Bab al-Mandeb and Gulf of Aden. Joining or operating an existing coalition does not count. |
| 971524 | Jun24 | Thailand .88 / Malaysia .06 / Indonesia .03 / Cambodia .02 / Vietnam .01 | During August, Southeast Asian government confirms a **finalized voluntary repatriation programme** (or finalized first phase) covering at least 1,000 Myanmar refugees. Preliminary consideration insufficient; departures not required. |
| 202511 | Jun24 | China .38 / India .23 / Russia .17 / Thailand .15 / Laos .07 | Destination of **Ye Win Oo's own first overseas visit as Myanmar military chief**, only once begun and publicly confirmed. Announced plans and Min Aung Hlaing's separate presidential travel do not qualify. |

## Accepted material update — q339902

Immedately before the sole API call, q339902 was rechecked active with blank ground truth, its old map matched the Jul21 archive, and there was no existing q339902 row in the July 22 archive.

### Accepted payload

```json
{"question_id":"339902","outcomes":{"Iraq":0.33,"Yemen":0.45,"Syria":0.09,"Lebanon":0.04,"None":0.09}}
```

Five genuine outcomes including the explicitly allowed `None`; all finite/nonnegative; sum **1.0**. API receipt: **Prediction recorded for question 339902** with exactly that map. Only one qid was included in the call.

### New evidence and measured change

- **July 22 Al Jazeera:** Houthi spokesman Yahya Saree claimed missile/drone attacks on Saudi tankers ENCELA and LAYLIA for violating the blockade. Saudi Arabia had not commented. UKMTO separately reported that a tanker master said an unknown projectile struck the vessel and caused a fire. This supports increased operational pressure but does **not** independently verify both claimed attacks, and is not a U.S. strike on the Houthis: https://www.aljazeera.com/news/2026/7/22/yemens-houthis-claim-attack-on-two-saudi-oil-tankers .
- The claimed attack is materially beyond Jul21's blockade announcement and Trump's conditional warning. It strengthens the already explicit U.S.-response path, justifying Yemen **.37 → .45** rather than an age-based refresh.
- **July 22 Reuters military analysis:** Saudi Arabia had not requested U.S. military assistance. The Pentagon did not comment; current/former officials described finite stockpiles and forces stretched by the Iran war, and the need to redeploy ships/aircraft and intelligence resources for a Yemen front. This is a real counterweight to treating Trump's warning as certain action: https://www.straitstimes.com/world/middle-east/houthi-red-sea-threat-would-challenge-a-stretched-us-military .
- **July 22 Al Jazeera:** the reported 12th straight night of U.S. strikes was against targets **inside Iran**, excluded by the question. Rubio still described diplomatic openness. This reporting never claims a qualifying U.S. strike in Yemen, Iraq, Syria or Lebanon: https://www.aljazeera.com/news/2026/7/22/iran-warns-of-regional-turmoil-if-us-threats-and-attacks-do-not and https://www.aljazeera.com/news/2026/7/22/iran-gulf-hit-as-hormuz-bab-al-mandeb-close-whats-the-latest .
- Mediators' ten-day ceasefire effort remained active, another reason to preserve explicit `None` at .09: https://www.straitstimes.com/world/middle-east/trump-threatens-irans-infrastructure-after-houthis-block-red-sea-artery .

The update reallocates modestly: Yemen +.08; Iraq .36 → .33, Syria .10 → .09, Lebanon .05 → .04, None .12 → .09. **No military action outside Iran was inferred from the Houthi commercial-shipping claim or attributed to U.S. forces.**

## Meaningful no-submit retains

### q149811 — Portugal .86 / France .04 / Greece .025 / Spain .015 / Turkey .005

Retained exactly; sum .945, residual .055. The existing July 2 Portuguese nationwide declaration rationale remains intact: the government declared `situação de alerta` throughout mainland Portugal under the civil-protection legal framework, while Xinhua quoted the interior minister describing triggered emergency legislation and exceptional measures. No real new reinterpretive evidence reverses that event-specific conclusion: https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental- and https://english.news.cn/europe/20260702/606f941e07264856a29aca008bf72d1c/c.html .

Fresh alternatives were genuinely reviewed rather than rejecting them from zero search results:

- **July 22 Spain/France Reuters:** Spain's prime minister discussed prevention and called for not trivialising the “climate emergency,” not a legal national-emergency declaration. French prefect/local firefighting, evacuations and restrictions were not a national declaration: https://www.straitstimes.com/world/europe/spain-france-battle-wildfires-as-heat-grips-southern-europe .
- **July 22 Italy/Sicily AFP:** Sicily's regional president and regional firefighters described hundreds of fires, evacuations and serious conditions; no Italian national emergency declaration. Rome's cooled public-building programme is not one either. Therefore no speculative Italy field was added: https://www.hindustantimes.com/world-news/us-news/italy-struggles-with-wildfires-heatwave-101784745284078.html .
- Local July 21–22 full-text scans included English and native wildfire/emergency terms and found no new qualifying Balkan national declaration. Reports concerning storms/hail, Greek extreme-risk readiness, French departments and Spanish regional response do not meet the exact national gate.

No imminent-date/nomenclature reversal and no age-only probability movement.

### q126882 — aerial bombs .58 / rockets .30 / artillery shells .05 / mortar bombs .04 / barrel bombs .03

Retained exactly, sum 1.0. The fresh targeted search returned only the already reviewed **July 9 OPCW** decision: approval of a verification plan for Category 3 destruction at Al Qutayfah, facility agreements, and **preparations for destruction activities**. It still does not report an actual first completed verified operation, a destroyed munition type, or the required UNSC report: https://www.opcw.org/media-centre/news/2026/07/executive-council-reinstates-rights-and-privileges-syria-under-chemical . Plans/discovery were not promoted into an event and no munition-type probability was refreshed merely because time passed.

### q107175 — Egypt .38 / Saudi Arabia .20 / UK .16 / France .14 / US .12

Retained exactly, sum 1.0. Tanker escalation increases general demand for maritime protection but is not the resolving announcement:

- UAE's July 22 statement condemned Houthi threats, invoked existing UNSC navigation resolutions and expressed solidarity/support for Saudi security measures. It announced **no new coalition**: https://www.khaleejtimes.com/uae/uae-condemns-houthi-naval-blockade-threats-saudi-arabia .
- July 21 reporting explicitly identifies ship-protection measures as those of the **Saudi-led Coalition to Restore Legitimacy in Yemen, established in 2015**. This is an existing Yemen coalition, not a newly created navigation coalition: https://en.portnews.ru/news/394471/ .
- July 22 AP reporting described U.S./Pakistani condemnation and Rubio's hope for de-escalation, not creation of a coalition: https://apnews.com/article/yemen-houthis-bab-mandeb-saudi-arabia-rubio-8b8880f0c32101126b7bd290976c134d .

No UAE group/organization answer was invented and no escalation-to-ground-claim rewrite was made.

### q971524 — Thailand .88 / Malaysia .06 / Indonesia .03 / Cambodia .02 / Vietnam .01

Retained exactly, sum 1.0. President **Min Aung Hlaing's planned Aug6–7 Thai visit** was substantively reviewed, but current reporting identifies transnational crime, scams, drugs, peace/ASEAN engagement and other bilateral issues—not a confirmed finalized voluntary repatriation programme covering at least 1,000 refugees during August: https://www.straitstimes.com/asia/se-asia/myanmars-min-aung-hlaing-to-visit-thailand-on-august-6-7 and https://www.gmanetwork.com/news/topstories/world/995695/myanmar-thai-pm-august-bangkok/story/ . An itinerary or possible future discussion is not finalization; actual refugee departures remain unnecessary under the gate. No other country was added from generic migration/ASEAN reporting.

### q202511 — China .38 / India .23 / Russia .17 / Thailand .15 / Laos .07

Retained exactly, sum 1.0. Identity and role checks distinguish **Min Aung Hlaing, who stepped down as commander-in-chief and became president**, from **Ye Win Oo, who subsequently holds the military leadership**: https://asialink.unimelb.edu.au/diplomacy/insights/myanmars-intelligence-chiefs-backing-limelight/ . The reported Aug6–7 Bangkok itinerary belongs to President Min Aung Hlaing and has not begun; it is not transferable to Ye Win Oo. Exact-name searches supplied role/background reporting but no newly begun, confirmed Ye Win Oo overseas visit. Thailand was not silently boosted by another person's trip, and no role-transition inference replaced the literal candidate.

## Search and local-evidence ledger

| # | Search focus | Inclusive date range | Returned chunks |
|---:|---|---|---:|
| 1 | U.S. strikes on Iran-aligned groups / Saudi tanker response | Jul21–22 | 1 |
| 2 | European national wildfire emergency declarations | Jul21–22 | 0 |
| 3 | First OPCW-verified Syria munition destruction / UNSC | Jul9–22 | 0 |
| 4 | New multinational Red Sea / Bab al-Mandeb / Gulf of Aden coalition | Jul1–22 | 0 |
| 5 | Myanmar refugee repatriation and Thai visit | Jul1–22 | 4 |
| 6 | Ye Win Oo overseas visit destinations | Jul1–22 | 0 |
| 7 | Houthi tanker attack / U.S.-Yemen response | Jul22 | 4 |
| 8 | European wildfire emergency declarations, broad | Jul22 | 0 |
| 9 | Syria chemical weapons OPCW, broad | Jul9–22 | 1 |
| 10 | Red Sea maritime coalition, broad | Jul20–22 | 2 |
| 11 | Myanmar refugees repatriation Thailand, broad | Jul1–22 | 0 |
| 12 | Ye Win Oo exact name | Apr1–Jul22 | 2 |

Total returned chunks: **14**. Local full text checked: `/agent/workspace/articles/2026/07/22/articles.jsonl`, `/agent/workspace/articles/2026/07/21/articles.jsonl`, and `/agent/workspace/memory/news-priority-2026-07-22.json`. Date-capped retrieval also surfaced records with July 23 body/byline details despite a July 22 record/download date; those post-cutoff details were excluded from the accepted probability rationale. The actual July 22 Al Jazeera report and July 22 contemporaneous reporting above supply the update instead.

## Final API/archive verification

`/agent/workspace/memory/accepted-2026-07-22-near.json` contains exactly one qid:

```json
{"339902":{"Iraq":0.33,"Yemen":0.45,"Syria":0.09,"Lebanon":0.04,"None":0.09}}
```

After submission, the actual `/agent/workspace/predictions/2026-07-22.json` was read: exactly **one q339902 row**, whose outcome map exactly matches the API receipt and accepted manifest. Its probabilities are five genuine finite/nonnegative numeric outcomes, with explicit `None`, summing to **1.0**. Active status and blank ground truth remained verified. The five retained qids were not submitted by this desk and match their latest pre-close archive/market distributions. No other desk's archive rows are claimed.

A first overly broad reconciliation assertion required the static market snapshot's `my_prediction` to change instantly; that field remained the Jul21 value. Diagnosis isolated that snapshot lag, not an API/archive discrepancy. The corrected validation passed using the authoritative actual archive equality plus separate active-status checks.
