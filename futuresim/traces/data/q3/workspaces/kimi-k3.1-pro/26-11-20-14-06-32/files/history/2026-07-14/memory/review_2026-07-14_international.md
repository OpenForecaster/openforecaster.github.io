# International war/official/trade review — 2026-07-14

Scope: active `425213`, `927657`, `126882`, `605397` only. All four exact `market.csv` rows were checked and showed `is_resolved=False`. Information cutoff: **2026-07-14**. No later-dated or undated later-event surface was used. `next_day` was not called.

## Accepted submission

### q425213 — Gaza locality of the deadliest individual Israeli strike reported July 17

Exact request payload:
```json
{"question_id":"425213","outcomes":{"Gaza City":0.3,"Jabalia":0.2,"Khan Younis":0.2,"Nuseirat":0.06,"Deir al-Balah":0.04}}
```

Exact tool response:
```text
{"result":"Prediction recorded for question 425213: {'Gaza City': 0.3, 'Jabalia': 0.2, 'Khan Younis': 0.2, 'Nuseirat': 0.06, 'Deir al-Balah': 0.04}"}
```

Old named distribution: `{"Gaza City":0.37,"Khan Younis":0.22,"Deir al-Balah":0.06,"Nuseirat":0.05,"Bureij":0.03}`, residual `0.27`.
New named distribution: `{"Gaza City":0.30,"Jabalia":0.20,"Khan Younis":0.20,"Nuseirat":0.06,"Deir al-Balah":0.04}`, residual `0.20`. Named outcomes sum to `0.80`; Bureij and other unlisted localities remain covered by residual.

Rationale and current facts (not a claim about the unknowable July 17 strike):
- **Al Jazeera, 2026-07-14**, [“Israeli attack on north Gaza police station kills eight”](https://www.aljazeera.com/news/2026/7/14/israeli-attack-on-north-gaza-police-station-kills-eight): a single Israeli drone attack on a police station in al-Faluja, western **Jabalia camp**, killed at least eight, including six police personnel according to Gaza’s Interior Ministry. BBC and Reuters/Al-Monitor independently reported at least seven; the numerical discrepancy does not alter the locality. This is the largest clearly identified current individual strike found, not a daily aggregate. A separate Khan Younis airstrike killed one and injured three; other deaths included gunfire and must not be attributed to that strike.
- **Al Jazeera, 2026-07-12**, [“Israeli forces kill five Palestinians in latest attacks on Gaza”](https://www.aljazeera.com/news/2026/7/12/israeli-forces-kill-five-palestinians-in-latest-attacks-on-gaza): one drone strike on a blacksmith’s shop in Sabra, **Gaza City**, killed at least four and wounded one. A nine-year-old near **Bureij** died from gunfire, not a strike; other deaths were from earlier attacks/wounds. This supports Gaza City but not adding Bureij as a strike hotspot.
- **Al Jazeera, 2026-07-09**, [“Israeli attacks on Gaza kill six people despite ‘ceasefire’”](https://www.aljazeera.com/news/2026/7/9/israeli-attacks-on-gaza-kill-10-people-in-24-hours-despite-ceasefire): distinct strikes killed two in **Nuseirat**, two in Batn as-Sameen/**Khan Younis**, and one on a **Gaza City** street. The report’s daily totals are not single-strike tolls.
- **Al Jazeera Arabic, 2026-07-11**, [vehicle strike report](https://www.aljazeera.net/news/2026/7/11/4-%d8%b5%d9%88%d8%a7%d8%b1%d9%85%d8%aa%d8%aa%d8%a7%d9%84%d9%8a%d8%a9-%d8%b4%d9%87%d9%8a%d8%af-%d9%88%d9%85%d8%b5%d8%a7%d8%a8%d9%88%d9%86-%d9%81%d9%8a-%d9%82%d8%b5%d9%81): a vehicle attack west of **Nuseirat** killed one and injured two; a separate earlier **Khan Younis** tent-strike victim died of wounds. Anadolu, 2026-07-11, independently located the vehicle strike near al-Nuwairi Hill west of Nuseirat.
- **Al Jazeera, 2026-07-13**, [“Three Palestinians killed, 15 wounded in Israeli attacks across Gaza”](https://www.aljazeera.com/news/2026/7/13/three-palestinians-killed-15-wounded-in-israeli-attacks-across-gaza): a drone attack on a motorcycle in Tal al-Hawa, **Gaza City**, killed one and injured nine; another Gaza City police-post attack wounded four, one of whom later died. A tent in al-Mawasi/**Khan Younis**, a vehicle in az-Zawayda, and an apartment in Maghazi were attacked. Fire toward homes near Bureij and Jabalia produced no reported casualties. The headline’s three deaths cover multiple attacks.
- July 10–14 reporting also showed drone activity/injuries around Beit Lahiya and central/southern Gaza and continuing ceasefire violations. No retrospective July 17 information exists as of this cutoff; the update only reallocates among currently evidenced localities.

## Unchanged qids

### q927657 — July head of Syria’s National Security Bureau

**Unchanged:** `{"Anas Khattab":0.55,"Hussein al-Salama":0.18,"Abdul Qader al-Tahhan":0.12}`, residual `0.15`.

- No official Syrian-government/SANA appointment naming a July head of the National Security Bureau was found in either the English+Arabic search or the targeted Arabic `مكتب الأمن الوطني` / `هيئة الأمن الوطني` search. The latter returned no articles.
- The only article surfaced by the bilingual search was **Al Jazeera Arabic, 2026-07-14**, concerning a Syrian Defence Ministry university and Legislative Decree 147 of 2026. It is unrelated to a National Security Bureau appointment.
- No new exact appointee, spelling, office, or announcement date was established. General Intelligence, Interior, UN delegates, or acting roles cannot substitute under the criteria.

### q126882 — munition in the first completed OPCW-verified destruction operation since 2014

**Unchanged:** `{"Rockets":0.39,"Aerial bombs":0.37}`, residual `0.24`.

- **OPCW, 2026-07-09**, [official Executive Council release](https://www.opcw.org/media-centre/news/2026/07/executive-council-reinstates-rights-and-privileges-syria-under-chemical): the Council approved a detailed verification plan for destruction of Category 3 chemical weapons at **Al Qutayfah**, facility agreements for Al Qutayfah and **Homs**, and preparations for destruction. It calls this the framework for the “next phase”; it does not report a completed operation or a destroyed specific munition type.
- **AP, 2026-07-09** likewise says the Council approved **plans** to destroy recently declared stockpile at Al Qutayfah. Derivative July 9 reports repeat plans/preparations.
- No July 10–14 completion report identifying rockets or aerial bombs was found. Discovery of chemical remnants alone is not completion.

### q605397 — first country targeted by first invocation of Section 338

**Unchanged:** `{"Brazil":0.06,"Canada":0.045,"France":0.03,"India":0.025,"Vietnam":0.012}`, residual `0.828`.

- No official announcement or contemporaneous report confirmed an actual invocation of **Section 338 of the Tariff Act of 1930** or its first target country.
- **Thompson Coburn, dated 2026-07-06**, [“Emerging Tariff Framework Post-Section 122”](https://www.thompsoncoburn.com/insights/81-july-9-2026-emerging-tariff-framework-post-section-122/): discusses expected alternative authorities Section 301/232, existing Section 122, and country-specific **Section 301** matters involving Vietnam and Brazil, including a proposed 25% Brazil rate. These are not Section 338 invocations.
- **Nakachi Eckhardt & Jacobson, 2026-07-04**, similarly discusses Section 122 expiry, Section 301 duties, and Section 232 measures, not Section 338.

## Actual search ledger (7 calls; no tool errors)

1. q425213, `2026-07-13..2026-07-14`: `Gaza Israeli strike ceasefire attacks July 13 July 14 2026 Gaza City Khan Younis Deir al-Balah Nuseirat Bureij casualties` — 10 chunks; July 13–14 strikes/gunfire, including Jabalia’s eight-fatality individual attack.
2. q927657, `2026-07-01..2026-07-14`: `SANA Syria government July 2026 تعيين رئيس جهاز الأمن الوطني أنس خطاب حسين السلامة عبد القادر الطحان National Security Bureau appointment head` — 1 irrelevant chunk about the defence university.
3. q126882, `2026-07-09..2026-07-14`: `OPCW Syria Al Qutayfah Homs verified destruction completed operation rockets aerial bombs Category 3 July 2026 Security Council` — 4 chunks; July 9 plans/preparations only.
4. q605397, `2026-06-24..2026-07-14`: `Trump "Section 338" "Tariff Act of 1930" first invocation target country tariff announced July 2026 USTR` — 1 chunk about Sections 122/301/232, no Section 338 invocation.
5. q425213, `2026-07-08..2026-07-14`: `Al Jazeera Gaza individual Israeli strike killed July 10 July 11 July 12 2026 Khan Younis Gaza City Jabalia Deir al-Balah Nuseirat Bureij` — 10 chunks; strike-level geography and distinction from gunfire/daily totals.
6. q927657, `2026-06-24..2026-07-14`: `سانا سوريا مرسوم تعيين رئيس "مكتب الأمن الوطني" OR "هيئة الأمن الوطني" "أنس خطاب" "حسين السلامة" "عبد القادر الطحان" تموز يوليو 2026` — **no articles found** (empty result, not a tool error).
7. q605397, `2026-07-01..2026-07-14`: `Section 338 discriminatory treatment American commerce tariffs Trump USTR White House July 2026 invoke invoking considered replace Section 122 country` — 1 chunk; Section 301/232/122 only.

Forecast-submission errors: none. Only q425213 was submitted; the other three forecasts carry forward automatically. No shared read-only files were modified.
