# General research — July 19, 2026

Evidence is capped at **2026-07-19 inclusive**. The literal titles, backgrounds, resolution criteria and active fields were reread from `/agent/workspace/market.csv`; **all three questions have `is_resolved=False` and blank ground truth**. Inherited values were checked in `/agent/workspace/memory/submissions_2026-07-19.json`. July 18 general research and the prior q126 record were used only as baselines to recheck, not as current evidence. Fresh local-index and news searches covered July 18–19 plus earlier primary documents needed to identify exact office, statute, facility, type and stage. Search absence is not treated as proof that an event did not occur. No forecast was submitted, no day was advanced, and no other file was edited.

## Reviewed values and residual mass

| Question | Values retained for July 19 | Named sum | Real residual | Disposition |
|---|---|---:|---:|---|
| **q605397** | France **0.40**, China **0.18**, Brazil **0.045**, India **0.04**, Canada **0.03** | **0.695** | **0.305**: other actual first-target country or no qualifying Section 338 invocation by August 18 | **EXACT HOLD** |
| **q249565** | Kyrylo Budanov **0.24**, Andriy Hnatov **0.108**, Valerii Zaluzhnyi **0.048**, Andriy Biletsky **0.048**, Mykhailo Drapaty **0.036** | **0.480** | **0.520**: omitted real candidates or no qualifying permanent appointment | **EXACT HOLD** |
| **q126882** | Aerial bombs (Ltamenah/Khan Shaykhun type) **0.47**, surface-to-surface rockets (Ghouta type) **0.43** | **0.900** | **0.100**: another specific munition type, first-operation/type-reporting complications, or no qualifying type reported by September 3 | **EXACT HOLD** |

No residual is a generic outcome inserted into `outcomes`. The arrays in the JSON contain only real named countries, people and documented munition types, and are deliberately not normalized to one.

## q605397 — first actual Section 338 target

### Literal criterion

The title asks which country the Trump administration targets in its **first invocation of Section 338 tariff powers by August 18, 2026**. The background defines Section 338 of the Tariff Act of 1930 as authority for tariffs in response to **discriminatory treatment of American commerce**. The criterion resolves to the country targeted by the first such invocation **announced on or before August 18**; an announced measure counts before its effective date, using an official U.S. announcement or contemporaneous reporting confirming the invocation.

Consequently, Section 301, Section 122, Section 232 or IEEPA actions do not qualify. Neither do threats, proposed legislation, an administration's discretion to invoke Section 338, or a tariff action that never establishes Section 338. The CSV question remains active; the August 18 announcement window has not closed.

### July 19 checks and comparison with baseline

- The freshest country-specific story is **Canada**, but it is nonqualifying. [AFP via The Korea Herald, July 19](https://www.koreaherald.com/article/10812678) reports that Trump **threatened on Friday** to add wildfire-pollution costs to the tariffs Canada pays. [The Canadian Press, July 17](https://www.thecanadianpressnews.ca/business/trump-threatens-increased-tariffs-on-canada-over-wildfire-smoke-in-u-s-cities/article_52e78d88-c441-5a2c-931f-e9c7fd937851.html) supplies the necessary timing and legal qualifications: the threat was posted July 17, Trump said he would call Carney, **no concrete tariff/rate or authority was identified**, and the existing 10% measure was a temporary **Section 122** action. This is not a first announced Section 338 invocation. Repeated July 18–19 reports about the same Friday threat were not double-counted as new actions. The wildfire rationale also does not independently establish discriminatory treatment of U.S. commerce. Canada's 0.03 therefore does not increase merely because it generated a tariff headline after the July 18 review.
- The latest completed Brazil measure remains expressly outside the statute. [USTR, July 15](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/july/ustr-section-301-action-brazils-unreasonable-acts-policies-and-practices) says Greer took final action under **Section 301 of the Trade Act of 1974**, imposing 25% on certain Brazilian goods. Its use of words such as “unreasonable” and “discriminatory” does not transform it into Section 338.
- [AP via PBS, July 17](https://www.pbs.org/newshour/politics/trump-administration-races-to-rebuild-tariff-wall-knocked-down-by-supreme-court) distinguishes invalidated **IEEPA** tariffs, the temporary **Section 122** measure and **Section 301** alternatives. [InsideTrade](https://insidetrade.com/daily-news/greer-section-338-tariffs-option-some-countries-no-panacea) reports Greer keeping Section 338 available for discrete circumstances while calling it no “panacea.” This supports a live future possibility, not a completed invocation.
- France remains the leading named scenario on the previously reviewed [France 24, June 26](https://www.france24.com/en/europe/20260626-trump-threatens-100-tariffs-on-europe-if-countries-impose-tax-on-us-digital-services) digital-services-tax dispute. Trump threatened 100% tariffs, but the legal mechanism was unclear. The threat is evidence of France's exposure, not proof of the required statutory exercise.

**Comparison with July 18:** the July 18 general record was also an exact hold at **0.695 named / 0.305 residual**. Exact-statute, official-source, general-tariff and country searches through July 19 found no first invocation or first-target announcement and no sufficiently discriminating new country signal. The fresh Canada threat is documented above rather than misclassified as action. All values stay exactly **0.40 / 0.18 / 0.045 / 0.04 / 0.03**, with real other-country and no-event mass intact.

## q249565 — permanent formal successor to Syrskyi

### Literal criterion

The president of Ukraine must **formally appoint a successor to Oleksandr Syrskii as the country's top military commander**. The source of truth is an official Ukrainian presidency announcement or reliable contemporaneous reporting. Temporary or acting appointments do not count unless confirmed as permanent.

Thus, interviews, front-line consultations, corps meetings, candidates proposed by someone other than the president, parliamentary petitions and protests do not resolve the question. Appointments to acting defense minister or acting SBU leadership concern different offices and cannot substitute for the top-commander appointment.

### July 19 checks and comparison with baseline

- [Ukrainska Pravda, July 19 at 16:41](https://www.pravda.com.ua/eng/news/2026/07/19/8044825/) reports Zelensky's meetings with **Mykhailo Drapatyi, Volodymyr Horbatiuk and Oleh Apostol**. In Zelensky's own description, these were front-line briefings and a broader conversation about the war, strategy and inducing Russia toward a just peace. He announced further **“key conversations” for July 20**. He did not announce Syrskyi's dismissal or a successor. July 20 is after the current evidence cutoff, so no outcome is inferred from that future agenda item.
- [Euromaidan Press, July 19](https://euromaidanpress.com/2026/07/19/zelenskyy-meets-commanders/) provides fuller context: the agenda included front conditions, air defense, drone-production contracts, supplies and operations; Zelensky publicly framed the discussions as operational and strategic consultations. The report expressly says **neither Zelensky nor the Presidential Office had publicly confirmed that Syrskyi's position was under review**. Drapatyi's participation is a genuine live-candidate clue, but he was one of three senior officers and no selection was announced.
- The caution is not based only on silence. [Ukrainska Pravda, July 18 at 22:00](https://www.pravda.com.ua/eng/news/2026/07/18/8044743/) quotes two defense sources saying the preceding corps calls did **not** discuss Syrskyi, possible successors, politics or appointments and appeared aimed at easing social tension. This limits the inference that every meeting with a general is a successful top-commander audition.
- There is credible succession-process reporting: [Financial Times reporting via Ukrainska Pravda, July 18](https://www.pravda.com.ua/eng/news/2026/07/18/8044715/) said Zelensky might replace Syrskyi if a successor could preserve command and front-line stability, and planned to interview potential candidates. That material drove the July 18 baseline increase from 0.40 to the current **0.48 named envelope**. It named no appointee or candidate whom Zelensky selected, and should not be counted again today.
- The earlier [LIGA General Staff-source report, July 17](https://news.liga.net/en/politics/news/fedorov-proposed-replacing-syrsky-with-biletsky-or-drapaty-a-source-in-the-general-staff) attributed **Biletsky and Drapatyi** proposals to Fedorov. It did not report a presidential choice. It remains candidate background rather than a fresh appointment or independent July 19 selection signal.

**Comparison with July 18:** the process remains active and Drapatyi is plausibly relevant, but the July 19 report does not establish that his briefing was an interview, much less that he won a permanent appointment. Raising Drapaty by treating a generic three-general meeting as a selection signal would convert an ambiguity into price movement. Exact values are therefore retained: **Budanov 0.24, Hnatov 0.108, Zaluzhnyi 0.048, Biletsky 0.048, Drapaty 0.036**. Their sum remains **0.48**. The **0.52 residual** is real and substantial: it covers Horbatiuk, Apostol, Oleksandr Pavliuk, Serhiy Shaptala and other genuine omitted people, together with no qualifying formal permanent appointment. It is not forced onto the five displayed names.

## q126882 — first verified destroyed munition type in Syria

### Literal criterion

The answer is the **specific type of munition i
[...truncated]