# Assigned research review — July 19, 2026

**Evidence/publication cutoff: 2026-07-19, inclusive.** This review covers only **q149811, q442417 and q872064**. The literal criteria and `is_resolved: False` status of all three were re-read from `/agent/workspace/market.csv`; inherited July 19 submissions and the July 18 research baseline were also checked. No forecast was submitted or advanced. Weights below are absolute named-outcome weights, not a forced conditional normalization.

## q149811 — European national wildfire emergency

### Literal test and exact hold

A country qualifies only if its **national government declares a national emergency because of wildfires during July 1–25**, supported by an official national announcement or reliable news published by July 25. Declarations by a region or municipality, alerts/readiness, climate-emergency language, and national firefighting resources do not themselves satisfy that test.

| Country | Probability |
|---|---:|
| North Macedonia | 0.620 |
| Portugal | 0.070 |
| Greece | 0.050 |
| Spain | 0.050 |
| France | 0.030 |
| **Named sum** | **0.820** |

**Real residual: 0.180**, covering strict no-event/date/legal-wording interpretations, other European countries and later declarations through July 25.

**Exact current outcomes are retained.** The central North Macedonia evidence has not changed: [MIA, June 30](https://new.mia.mk/story/%D0%B0%D0%BD%D0%B3%D0%B5%D0%BB%D0%BE%D0%B2-%D0%B2%D0%BE%D1%81%D0%BF%D0%BE%D1%81%D1%82%D0%B0%D0%B2%D0%B5%D0%BD%D0%B0-%D0%B4%D0%B5%D0%BB%D1%83%D0%BC%D0%BD%D0%B0-%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%B0-%D0%BD%D0%B0-%D0%BF%D0%BE%D0%B6%D0%B0%D1%80%D0%B8%D1%82%D0%B5-%D0%BA%D0%B0%D1%98-%D0%B2%D0%B5%D0%BB%D0%B5%D1%81-%D0%B8-%D0%B4%D0%BE%D1%98%D1%80%D0%B0%D0%BD) reported a declared **krizna sostojba** (crisis situation) effective the next day, while [Press24/CMC, July 2](https://press24.mk/akciski-plan-za-spravuvanje-so-pozharite-usvoen-na-prviot-glaven-shtab-vo-cuk/) identified the national government's wildfire-risk decision. This remains a strong substantive match with two unresolved issues: the announcement was June 30 although its operative start was July 1, and its legal title is crisis situation rather than an explicit English “national emergency.” No new official clarification of the precise act date or classification was found. [MakPress/CMC, July 19](https://makpress.mk/2026/07/19/czuk-nema-aktivni-pozhari/) merely reports nine fires extinguished; it is not a new declaration.

July 19 checks elsewhere confirmed escalation without supplying the target legal act:

- In Spain, [EFE/Infobae](https://www.infobae.com/espana/agencias/2026/07/19/sanchez-alerta-de-que-negar-la-emergencia-climatica-solo-nos-hace-mas-vulnerables/) quotes Prime Minister Sánchez saying denial of the **climate emergency** increases vulnerability and that he is closely monitoring the Guadalajara fire. This is not a national emergency declaration. [RTVE](https://www.rtve.es/noticias/20260719/incendios-forestales-guadalajara-zaragoza/17161750.shtml) says Guadalajara remained at **operational level two**, with Castilla-La Mancha—not the national government—leading recovery planning. The earlier Aragon level-two declaration was likewise regional.
- In France, [Anadolu, July 19](https://www.aa.com.tr/en/europe/wildfires-force-evacuations-in-southern-france/4003063) reports a Var departmental operations centre and **municipal emergency plans**, again not a national declaration.
- In Greece, [Proto Thema/Civil Protection, July 19](https://www.protothema.gr/greece/article/1853067/upsilos-kindunos-purkagias-simera-stin-attiki-kai-se-polles-periohes-tis-horas/) describes category-three fire risk and heightened readiness. The [earlier Thessaloniki designation](https://www.tovima.com/society/emergency-declared-after-thessaloniki-wildfire-damage/) was municipal. Portugal's own [July 2 announcement](https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental-) remains expressly a **situação de alerta**, not a documented national emergency.

More severe fires could precede a later qualifying act, but severity or searches returning no further declaration are not proof either way and do not warrant churning these coarse absolute weights today.

## q442417 — Typhoon Noul's mainland-China landfall province

### Literal test and exact hold

The cyclone must be **Typhoon Noul itself**, and its centre must cross mainland China's coastline during July. The location must come from China's NMC or reliable reporting quoting that official landfall report. Wind/rain effects, an old tropical depression, a different named storm, or a speculative track do not select a province.

| Province | Probability |
|---|---:|
| Guangdong | 0.170 |
| Fujian | 0.140 |
| Hainan | 0.110 |
| Zhejiang | 0.055 |
| Guangxi | 0.040 |
| **Named sum** | **0.515** |

**Real residual: 0.485**, including other mainland coastal provinces and no actual qualifying July Noul landfall or NMC report. It does not claim a later Noul is impossible.

**Exact current outcomes are retained.** [CTWANT, July 17](https://www.ctwant.com/article/489666/) established that TD12 weakened to an ordinary low and did not become Noul. The [NMC global bulletin dated July 18](http://www.nmc.cn/publish/typhoon/totalcyclone.htm) concerned Elida, not an observed Noul or Chinese landfall.

The July 19 PAGASA-supported reporting adds watchability, not resolution evidence:

- The [morning Inquirer/PNA forecast](https://newsinfo.inquirer.net/2266086/isolated-rains-over-parts-of-luzon-fair-weather-to-prevail) says PAGASA was not monitoring a low-pressure area within or outside PAR.
- The [later ABS-CBN/PAGASA outlook](https://www.abs-cbn.com/news/weather-traffic/2026/7/19/potential-tropical-cyclone-may-enhance-habagat-heading-to-the-weekend-2239) says a low **may form** before midweek. A storm entering PAR would get the local name **Kiyapo**, not thereby an official international Noul designation. Its low-confidence model paths include an approach toward Luzon/Babuyan-Batanes and a farther-east offshore path with no expected landfall.

No actually formed system has been shown to receive the Noul name and then cross China's coast. The new low-confidence formation scenarios accordingly do not justify redistributing the five province weights. Conversely, TD12's failure and the current lack of an NMC report cannot prove that a separate later July Noul will never form; the large residual remains necessary.

## q872064 — Indian state with the highest cumulative flood/landslide toll

### Literal test and revision

The answer is the **Indian state** with the highest reported cumulative death toll from **monsoon floods and landslides since July 1**, according to official data cited in news, **as of August 5**. The literal substantive August 5 window controls despite the shorter July 22 metadata date. Rain-related causes such as lightning, ordinary building collapses or snakebite cannot automatically be counted; warnings cannot be converted into deaths.

| State | Probability |
|---|---:|
| Maharashtra | 0.310 |
| **Nagaland** | **0.280** |
| Kerala | 0.140 |
| Himachal Pradesh | 0.090 |
| Arunachal Pradesh | 0.050 |
| **Named sum** | **0.870** |

**Real residual: 0.130**, including Assam (removed only by the five-name display cap), Karnataka and other states, future deaths through August 5, and classification/window and jurisdiction-interpretation uncertainty. No omitted candidate is assigned zero merely because it lacks a row.

### New facts and why Maharashtra stays narrowly ahead

- **Maharashtra:** A [late July 18 Times of India report](https://timesofindia.indiatimes.com/city/mumbai/body-of-man-swept-away-in-floodwaters-in-maharashtra-found-after-12-days/articleshow/132484205.cms), not in the inherited baseline's source set, raises Vasai–Virar's flood-linked toll from ten to **11**. Police recovered Makbool Shaikh's body 12 days after a swollen drain swept him away on July 6, and the article explicitly attributes the recent toll to floods/drowning. It is still a twin-city series, not a comprehensive clean statewide cumulative, and cannot be added to broad building/wall-collapse totals. Its direct flood specificity keeps Maharashtra narrowly first despite the new Nagaland event.
- **Nagaland:** [Akashvani, July 19](https://newsonair.gov.in/flash-floods-and-landslides-hit-several-districts-in-nagaland/) quotes an NSDMA official for **nine Mon deaths** from flash floods/landslides. [The Hindu](https://www.thehindu.com/news/national/nagaland/nagaland-landslide-death-toll/article71241782.ece) and other major contemporaneous reports instead give **eight confirmed deaths** through the Mon deputy commissioner. These are versions of the same evolving count, not independent/additive totals. Four or five recovered bodies and people still buried/missing must not be added again to eight or nine. A [separate Chümoukedima river drowning](https://www.easternmirrornagaland.com/dhansiri-river-claims-another-life-sdrf-recovers-body) is genuinely reported, but crossing a strong river current is not clean enough standalone monsoon-flood classification to turn nine mechanically into ten. The new eligible state nevertheless warrants 0.280 and displaces Assam from the five rows.
- **Kerala:** The inherited [Kerala government/PTI account](https://theprint.in/india/disbursed-ex-gratia-to-kin-of-those-killed-in-recent-wayanad-landslide-govt-to-kerala-hc/2989085/) still supports **eight Wayanad landslide deaths**, retaining classification uncertainty from the construction/excavation context. No later death increment was found; its reduction reflects new competition, not a downgrade of that official fact.
- **Himachal Pradesh:** The inherited [17-death headline](https://www.thedailyjagran.com/india/himachal-monsoon-fury-many-dead-over-120-roads-closed-power-cut-after-heavy-rains-cause-landslides-hp-weather-news-shimla-kullu-mandi-10320145) mixes rain-related causes including snakebite and falls. July 19 searches added alerts and road-blockage reporting, not a verified cumulative flood/landslide increment; weight is reduced with relative ranking, not by forecasting deaths.
- **Arunachal Pradesh:** The July 19 [Sentinel item](https://www.sentinelassam.com/north-east-india-news/arunachal-news/fresh-floods-and-landslides-hit-two-arunachal-districts-as-monsoon-toll-remains-seven) repeats the Saturday seven-death bulletin. It is no increment. [The Hindu's earlier chronology](https://www.thehindu.com/news/national/arunachal-pradesh/floods-landslides-affect-several-arunachal-districts/article71196609.ece) places the first four deaths in June, so seven is not a July-only total. Its ongoing event remains live, but its coarse weight falls as Nagaland moves ahead.
- **Assam:** [ASDMA/PTI, July 19](https://theprint.in/india/assam-flood-one-dead-over-57000-hit-army-iaf-asked-to-be-ready-for-rescue-operations/2990759/) confirms one new Sivasagar flood death and raises this year's total to **five**. With the previously established June 30 first death, this is roughly four in-window deaths, not a July-only five. It remains a genuine residual candidate and must not be confused with zero probability or supplemented by overlapping Lakhimpur reports/missing persons.

**Jurisdiction is material:** [Indian Express, July 19](https://indianexpress.com/article/india/jammu-and-kashmir-flash-floods-poonch-rajouri-landslides-death-toll-chenab-river-alert-10793940/) reports **18** Jammu and Kashmir deaths. But it also reports the chief minister abandoning a protest demanding **restoration of statehood**; Jammu and Kashmir is a union territory, not a literal Indian state. It is therefore not inserted as a displayed state outcome. A loosened resolver interpretation is possible but is not assumed, which is one reason not to saturate the displayed names or ignore residual uncertainty. Uttarakhand's two reported July 19 lightning deaths are not flood/landslide casualties either.

The revision follows actual recovery/death reports and legal/cause/window distinctions, not rainfall forecasts. The August 5 endpoint leaves substantial overtaking risk across all named and omitted states.

## Validation arithmetic

- q149811: 0.620 + 0.070 + 0.050 + 0.050 + 0.030 = **0.820**; residual **0.180**.
- q442417: 0.170 + 0.140 + 0.110 + 0.055 + 0.040 = **0.515**; residual **0.485**.
- q872064: 0.310 + 0.280 + 0.140 + 0.090 + 0.050 = **0.870**; residual **0.130**.
- JSON contains exactly three records, 1–5 positive finite real outcomes each, aligned nonempty source URL/date arrays, and no source publication date after July 19.
