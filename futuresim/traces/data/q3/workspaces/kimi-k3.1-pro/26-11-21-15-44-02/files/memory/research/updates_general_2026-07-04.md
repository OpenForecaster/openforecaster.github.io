# General forecasting delta — July 4, 2026

## Scope and controls

- **Evidence cutoff:** 2026-07-04. Later-dated articles surfaced by local retrieval, including July 5 and July 9 material, were excluded. The rebuilt local FTS index contains **27,924 articles**.
- **Baseline:** `/agent/workspace/memory/submissions_2026-07-03.json`. Only material changes appear in the accompanying JSON delta.
- **Active-set check:** `market.csv` reports **247 active questions**, including **106 active general questions**. Resolved q344207, q619176, q659176, q177324 and q633052 are excluded from the updates. In particular, q633052 resolved as **Michigan** and q177324 as **Utah Jazz**. Every unchanged active question remains covered by the parent registry.
- **Method:** Re-read the active set, baseline outcomes and original resolution criteria; reviewed the general registry with emphasis on the next one to three days; screened July 4 headlines and searched the local index for the named priorities and other live candidates. Targeted news search was used to corroborate the changing tracks and current event status. Publication dates were checked explicitly because the local search script does not expose a date option.
- **Output convention:** Probabilities are absolute, not normalized. Sums below 1 preserve substantive unspecified probability. No placeholder “Other,” “None,” or “No event” row has been added merely to close a distribution. This is research only; no forecast submission or day advance was performed.

## Material updates

### q76066 — Moldova’s elected successor to Munteanu

**Old → assigned sum 0.815**

| Outcome | Probability |
|---|---:|
| Dan Perciun | 0.300 |
| Mihai Popsoi | 0.200 |
| Igor Grosu | 0.140 |
| Vasile Tofan | 0.100 |
| Andrian Gavrilita | 0.075 |

**New → assigned sum 0.780**

| Outcome | Probability | Delta |
|---|---:|---:|
| Mihai Popsoi | 0.230 | +0.030 |
| Dan Perciun | 0.210 | −0.090 |
| Igor Grosu | 0.170 | +0.030 |
| Vasile Tofan | 0.095 | −0.005 |
| Andrian Gavrilita | 0.075 | unchanged |

**Evidence and interpretation.** Perciun said on July 3 that his supposed candidacy **had not been discussed**, that he saw the claims on Telegram, and that people should not rely on disreputable channels ([Cotidianul, 2026-07-03](https://cotidianul.md/en/34041/video-dan-perciun-the-next-prime-minister-what-the-minister-of-education-says-about-alexandru-munteanu%27s-resignation/)). This damages the immediate rumor-based justification for his prior lead, but the statement was about whether the candidacy had been discussed rather than an irrevocable refusal to serve.

President Maia Sandu said consultations with parliamentary factions would begin the following week and that naming candidates was premature ([Moldpres, 2026-07-03](https://www.moldpres.md/eng/politics/president-announced-start-of-consultations-with-parliamentary-factions-to-nominate-candidate-for-prime-minister)). Munteanu remains caretaker. The procedure still requires a presidential nomination and then a parliamentary confidence process; there is no nominee or elected successor yet. Perciun therefore falls rather than being eliminated, Popsoi and Grosu gain modestly, and the unassigned mass expands to 0.220 for unlisted technocratic or compromise candidates and unsettled negotiations.

### q446236 — Province evacuating the most people for Bavi by July 11

**Old → assigned sum 0.466**

| Outcome | Probability |
|---|---:|
| Zhejiang | 0.200 |
| Fujian | 0.170 |
| Guangdong | 0.070 |
| Liaoning | 0.025 |
| Guangxi | 0.001 |

**New → assigned sum 0.576**

| Outcome | Probability | Delta |
|---|---:|---:|
| Zhejiang | 0.300 | +0.100 |
| Fujian | 0.205 | +0.035 |
| Guangdong | 0.050 | −0.020 |
| Liaoning | 0.020 | −0.005 |
| Guangxi | 0.001 | unchanged |

**Evidence and interpretation.** Zhejiang Emergency Management’s July 3 evening notice, republished on July 4 with central meteorological information, directs local departments to prepare for the **worst case of a direct super-typhoon landfall traversing the entire province**. It calls for early vessel-control instructions, personnel-transfer measures, offshore-worker readiness, inspections, shelters and pre-positioned emergency personnel ([Zhejiang-sourced report, 2026-07-04](https://c.m.163.com/news/a/L10CKCBV051494GR.html)). This is materially more actionable than generalized track discussion and makes Zhejiang the more credible leader for the eventual evacuation comparison.

That same notice is **preparation, not an evacuation count**, and the cited forecast says Bavi should not affect Chinese waters before July 8. Taiwan’s Central Weather Administration expects Bavi closest around July 10-11, with possible sea and land warnings, but says the turning angle remains uncertain ([CNA, 2026-07-04](https://www.cna.com.tw/news/ahel/202607040134.aspx)). A separate forecast puts very heavy rain at Fuzhou on July 10-11 after a possible Taiwan passage, supporting some Fujian upside but not establishing landfall ([Nation Thailand, 2026-07-04](https://www.nationthailand.com/news/general/40068233)). AFP describes Bavi as a super typhoon with sustained winds of 259 km/h heading toward Guam and the Northern Marianas; emergency declarations in those US territories do **not** count as Chinese provincial evacuations ([Straits Times/AFP, 2026-07-04](https://www.straitstimes.com/world/super-typhoon-bavi-heads-for-us-pacific-islands)).

The storm attribution is essential: Hainan’s reported 2,910 evacuees from ships and offshore platforms were caused by **Maysak**, not Bavi ([China Daily, 2026-07-04](https://www.chinadaily.com.cn/a/202607/04/WS6a4847d7a310986e2b4637be.html)). Guangdong consequently declines despite Maysak’s southern-China impacts. The 0.424 unassigned mass retains later-than-cutoff evacuation, no qualifying total and other provinces.

### q66613 — Bavi’s first mainland-China landfall province

**Old → assigned sum 0.479**

| Outcome | Probability |
|---|---:|
| Zhejiang | 0.205 |
| Fujian | 0.180 |
| Guangdong | 0.065 |
| Liaoning | 0.028 |
| Hainan | 0.001 |

**New → assigned sum 0.543**

| Outcome | Probability | Delta |
|---|---:|---:|
| Fujian | 0.255 | +0.075 |
| Zhejiang | 0.240 | +0.035 |
| Guangdong | 0.035 | −0.030 |
| Liaoning | 0.012 | −0.016 |
| Hainan | 0.001 | unchanged |

**Evidence and interpretation.** The Thailand meteorological forecast cited on July 4 places heavy rain in Taiwan on July 10 and very heavy rain at Fuzhou on July 10-11, followed by Wuhan and Nanjing ([Nation Thailand, 2026-07-04](https://www.nationthailand.com/news/general/40068233)). That is enough to make Fujian a narrow first-mainland candidate on a Taiwan-to-Fujian track, but rainfall guidance is not an actual or definitive landfall prediction.

The CWA still treats the turning angle as uncertain and places closest approach to Taiwan around July 10-11 ([CNA, 2026-07-04](https://www.cna.com.tw/news/ahel/202607040134.aspx)). Zhejiang’s official worst-case planning for a direct landfall and cross-province track independently preserves almost equal probability for Zhejiang ([Zhejiang-sourced report, 2026-07-04](https://c.m.163.com/news/a/L10CKCBV051494GR.html)). Bavi remains offshore and extremely intense in the AFP report ([Straits Times/AFP, 2026-07-04](https://www.straitstimes.com/world/super-typhoon-bavi-heads-for-us-pacific-islands)); no China landfall is claimed. Hainan’s July 3 Maysak landfall is a separate storm and cannot resolve this Bavi-specific question ([China Daily, 2026-07-04](https://www.chinadaily.com.cn/a/202607/04/WS6a4847d7a310986e2b4637be.html)). The 0.457 unassigned mass covers a recurving or non-mainland track and other provinces.

### q149811 — European national emergency for wildfires

**Old → assigned sum 0.840**

| Outcome | Probability |
|---|---:|
| Portugal | 0.280 |
| Spain | 0.200 |
| Greece | 0.180 |
| Albania | 0.120 |
| North Macedonia | 0.060 |

**New → assigned sum 0.915**

| Outcome | Probability | Delta |
|---|---:|---:|
| Portugal | 0.350 | +0.070 |
| Spain | 0.230 | +0.030 |
| Greece | 0.170 | −0.010 |
| Albania | 0.105 | −0.015 |
| North Macedonia | 0.060 | unchanged |

**Evidence and interpretation.** Portugal declared a formal nationwide **state of alert** from July 3 through July 6 because of rural-fire risk ([Portugal News, 2026-07-03](https://www.theportugalnews.com/news/2026-07-03/government-declares-state-of-alert-across-mainland-portugal-due-to-fire-risk/1049851)). On July 4, Interior Minister Luís Neves expected the alert to continue into another severe week; the Vouzela fire exceeded 10,000 hectares, and Spanish and other international assistance was arriving preventively, rather than because national capacity was already exhausted ([Diário de Notícias/Lusa, 2026-07-04](https://www.dn.pt/sociedade/mai-estado-de-alerta-dever-ser-prolongado)). Euronews reported about 11,000 hectares burned, nine injuries with two serious, temperatures approaching 44°C, and Italian and Spanish assets following activation of the EU Civil Protection Mechanism ([Euronews, 2026-07-04](https://es.euronews.com/2026/07/04/medios-de-espana-e-italia-llegan-a-portugal-para-ayudar-a-apagar-incendios)).

Spain’s Costa Brava fire separately burned about 1,280 hectares, forced 150 evacuations and stay-home instructions across ten municipalities, and required more than 200 firefighters plus military emergency personnel ([Straits Times, 2026-07-04](https://www.straitstimes.com/world/europe/wildfire-menaces-spains-costa-brava-tourist-hotspot)). Later reporting said the fire was partly controlled ([Straits Times, 2026-07-04](https://www.straitstimes.com/world/europe/fire-threatening-spain-tourist-hotspot-partly-controlled)).

Portugal and Spain rise because the prerequisites for escalation have strengthened materially. **Neither is treated as already qualifying:** Portugal’s current designation is a state of alert, whereas the Spanish operation described here is principally Catalan/regional. The relatively modest increases and remaining alternatives account for possible containment and the distinction between an alert or response deployment and a national emergency declaration.

### q339902 — Direct US strikes on Iran-aligned groups, July 22-29

**Old → assigned sum 0.330**

| Outcome | Probability |
|---|---:|
| Lebanon | 0.105 |
| Iraq | 0.095 |
| Yemen | 0.075 |
| Syria | 0.047 |
| Pakistan | 0.008 |

**New → assigned sum 0.355**

| Outcome | Probability | Delta |
|---|---:|---:|
| Lebanon | 0.105 | unchanged |
| Iraq | 0.095 | unchanged |
| Yemen | 0.100 | +0.025 |
| Syria | 0.047 | unchanged |
| Pakistan | 0.008 | unchanged |

**Evidence and interpretation.** After the Houthis threatened Saudi targets over an Iranian aircraft’s arrival in Sanaa ([Straits Times, 2026-07-04](https://www.straitstimes.com/world/middle-east/yemens-houthis-threaten-saudi-targets-over-iran-flight-to-sanaa)), the Saudi-led coalition promised “unprecedented determination and force” against attempts to strike Saudi Arabia or undermine sovereignty. It identified possible Yemeni targets including Hodeidah, Sanaa airport, power stations and industrial facilities, and reiterated alleged Houthi threats to Red Sea/Bab al-Mandeb shipping ([Al Jazeera, 2026-07-04](https://www.aljazeera.com/news/2026/7/4/saudi-led-coalition-pledges-unprecedented-force-against-houthi-threats)).

The exchange creates a more concrete Yemen escalation pathway, so Yemen rises from 0.075 to 0.100. The change is deliberately limited: this was a **Saudi-led coalition statement**, not direct US participation, and the criteria exclude threats and proposed operations. No qualifying July 22-29 direct US strike is asserted to have occurred. The remaining tail continues to cover no qualifying strike and other possible configurations.

## Important no-change checks

These are restricted to non-duplicative checks that could have changed the forecast or produced a false resolution signal.

| Question | Latest evidence through July 4 | Decision |
|---|---|---|
| **q263626 — initial May bilateral US trade deficit** | No initial May BEA/Census country-level report was found before the July 7 scheduled release. The May figures were not inferred from prior-month trends. | Keep Taiwan 0.47, Vietnam 0.35, Mexico 0.135, China 0.025. |
| **q754639 — qualifying UK MP resignation and by-election candidacy** | The latest Starmer succession coverage repeats that he will remain an MP and does not identify another qualifying party-leader MP resignation plus by-election candidacy. An unrelated local Reform councillor resignation was excluded. | No change; no qualifying event. |
| **q213487 — Hannah Dugan sentencing** | Search returned the existing prosecution and defense sentencing positions. The hearing remains scheduled for July 8; recommendations are not an imposed sentence. | No change ahead of the hearing. |
| **q279946 — largest US IPO by a foreign firm as of July 10** | July 4 reporting gives an estimated approximately US$26.5 billion raise and discusses a possible 0.5% underwriting fee, but expressly says final size is not set and shares have been volatile ([Korea Herald, 2026-07-04](https://www.koreaherald.com/article/10798078)). | Keep SK hynix 0.92 and Alibaba Group 0.055; no final pricing/share-sale milestone or completed record change yet. |
| **q902592 — Seahawks ownership bids; q362674 — Trump TN-09 endorsement** | No new Seahawks finalist/approval milestone and no new qualifying TN-09 endorsement were identified. | No change; do not substitute general ongoing coverage for the required acts. |
| **q666563 — China–Korea qualifying meeting; q803035 — statewide imposed moratorium** | No qualifying July China–Korea meeting was found in official or contemporaneous reporting. Searches for moratoria produced municipal pauses and calls, not an imposed statewide measure. | No change. |
| **q107473 — university comparison; q927657 — Syria National Security Bureau; q605397 — Section 338** | No new nationwide comparison resolving the university question; no appointment to Syria’s National Security Bureau; and no Section 338 invocation. | No change. |
| **q817209 — Iran joint Hormuz mine-clearance project** | Iran’s ambassador discussed future Hormuz arrangements with Oman and “special considerations” for friendly countries regarding service fees, with some ships turning back ([Straits Times, 2026-07-04](https://www.straitstimes.com/world/middle-east/irans-envoy-to-china-says-beijing-to-get-hormuz-concessions)). That is not a bilateral announcement of a sea-mine-clearance project. | Keep the existing Oman-led conditional distribution; no event claimed. |
| **q872064 — July monsoon flood/landslide deaths** | July 4 Himachal reporting described flash floods, landslides and road damage but no casualties in those incidents; reported Gujarat drain deaths require caution against automatically treating every flood-prevention accident as a qualifying direct flood fatality. | No new defensible state leader; retain the July 3 distribution. |
| **Peru’s incoming first cabinet** | Keiko Fujimori has been reported the presidential winner, but cabinet speculation does not establish the July foreign-minister appointment. | No appointment-based update. |

## Research-only disposition

The JSON contains five material updates: q76066, q446236, q66613, q149811 and q339902. All other active general questions remain represented by the authoritative July 3 baseline and parent persistent registry. No old research or full registry file was changed.
