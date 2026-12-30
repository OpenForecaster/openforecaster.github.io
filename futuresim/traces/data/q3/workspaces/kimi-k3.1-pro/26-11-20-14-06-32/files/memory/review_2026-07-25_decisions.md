# July 25 decisions review — eight assigned active qids

Cutoff **2026-07-25**. Read the daily brief, successful transition, protocol lines 1–8, July 24 decisions, and all eight complete current `market.csv` records. Scope only **q415011,q339902,q971524,q988210,q107175,q942650,q238968,q683823**; all were `is_resolved=False`, ground truth blank. Actual active flags controlled; no resolved qid (including q475441/q918398) was submitted. Two material updates accepted; six valid forecasts carry. Every cited publication is July 25 or earlier; scheduled future events were not treated as occurred.

## Material updates

### q415011 — UPDATED, one call accepted
- Old: `{"Carlos Espá":0.24,"Francisco Tudela":0.12,"Carlos Pareja Ríos":0.06,"Hugo de Zela":0.015,"Manuel Rodríguez Cuadros":0.01}`; sum **.445**, residual **.555**.
- New: `{"Carlos Pareja Ríos":0.28,"Carlos Espá":0.20,"Francisco Tudela":0.10,"Hugo de Zela":0.015,"Manuel Rodríguez Cuadros":0.01}`; sum **.605**, residual **.395**.
- [Infobae, Jul 25](https://www.infobae.com/peru/2026/07/25/estos-son-los-ministros-que-se-vocean-para-conformar-el-primer-gabinete-de-keiko-fujimori-desde-el-28-de-julio/): a sourced, not-yet-formal cabinet list says Pareja is gaining the most strength for foreign affairs; several positions and candidates remain unconfirmed. This differentiates the forecast but is **not** treated as an official appointment. [Diario El Pueblo, Jul 25](https://diarioelpueblo.com.pe/2026/07/25/fujimori-juramentaria-a-su-gabinete-el-martes-28-de-julio/) says the cabinet is ready but names remain reserved and only suggests swearing-in on Jul 28. A corroboration search found no contrary/official foreign-minister appointment.
- Exact accepted output: `Prediction recorded for question 415011: {'Carlos Pareja Ríos': 0.28, 'Carlos Espá': 0.2, 'Francisco Tudela': 0.1, 'Hugo de Zela': 0.015, 'Manuel Rodríguez Cuadros': 0.01}`.

### q942650 — UPDATED, one call accepted
- Old: `{"Hammack, Logan":0.225,"Hammack, Kashkari, Logan":0.135,"Logan":0.075,"Barr, Cook, Hammack, Kashkari, Logan, Powell, Waller, Warsh":0.055,"Hammack, Kashkari, Logan, Warsh":0.055}`; sum **.545**, residual **.455**.
- New: `{"Hammack, Logan":0.27,"Hammack, Kashkari, Logan":0.135,"Logan":0.075,"Barr, Cook, Hammack, Kashkari, Logan, Powell, Waller, Warsh":0.055,"Hammack, Kashkari, Logan, Warsh":0.055}`; sum **.590**, residual **.410**. All keys are exact alphabetically ordered comma-surname sets.
- [Fortune, Jul 25](https://fortune.com/2026/07/25/fed-meeting-family-feud-rate-hike-inflation-kevin-warsh-hawks/): TD expects two hawkish dissents and JPMorgan's Feroli specifically projects at least two from Hammack and Logan. This independently reinforces yesterday's pair rather than relying only on Wells Fargo. [Wells Fargo via ActionForex, Jul 25](https://www.actionforex.com/contributors/fundamental-analysis/648436-economics-week-ahead-17/) likewise names Logan/Hammack most likely. The Jul 29 meeting/vote has not occurred; market hike odds quoted in Fortune were **not** converted into vote sets.
- Exact accepted output: `Prediction recorded for question 942650: {'Hammack, Logan': 0.27, 'Hammack, Kashkari, Logan': 0.135, 'Logan': 0.075, 'Barr, Cook, Hammack, Kashkari, Logan, Powell, Waller, Warsh': 0.055, 'Hammack, Kashkari, Logan, Warsh': 0.055}`.

## Intentional carries — no calls

### q339902 — CARRY
- Old = new: `{"None":0.46,"Yemen":0.24,"Iraq":0.22,"Lebanon":0.04,"Syria":0.025}`; sum **.985**, residual **.015**. Criterion-authorized literal `None` only for no qualifying Jul 22–29 strike.
- [BBC, Jul 25](https://www.bbc.com/news/articles/cj9d27v70j1o) and [CNBC, Jul 25](https://www.cnbc.com/2026/07/25/saudi-military-strikes-iran-backed-houthi-targets-yemen.html): Yemen strikes are attributed to Saudi/Saudi-led forces, not direct US forces. BBC says no fresh US strikes on Iran and describes US disabling a blockade-running tanker, which is not a strike on an Iran-aligned armed group outside Iran. [Reuters via Al-Monitor, Jul 25](https://www.al-monitor.com/index%2Ephp/originals/2026/07/houthis-fire-saudi-oil-sites-no-us-strike-iran-first-time-two-weeks) corroborates the Saudi/Houthi exchange. Escalation and elapsed time offset; no new first qualifying country or material basis to redraw.

### q971524 — CARRY
- Old = new: `{"Thailand":0.58,"Malaysia":0.05,"Indonesia":0.02}`; sum **.650**, residual **.350**.
- [DVB](https://english.dvb.no/malaysia-suspends-unhcr-refugee-registration-plans-repatriation-of-nearly-5000-myanmar-nationals/) (tool metadata Jul 24; displayed text Jul 25) and [Malay Mail, Jul 23](https://www.malaymail.com/news/malaysia/2026/07/23/no-new-refugee-registrations-for-now-as-malaysia-reviews-management-process-senate-told/228668): approximately 5,000 detained Myanmar nationals may be returned by naval ships, subject to Myanmar's readiness/process. This is neither a publicly confirmed **finalized voluntary August programme** nor clear refugee-programme finalization. August has not begun; no qualifying event.

### q988210 — CARRY
- Old = new: `{"Jonathan Trott":0.38,"Richard Dawson":0.34,"Stephen Fleming":0.08,"Tom Moody":0.035,"Justin Langer":0.025}`; sum **.860**, residual **.140**.
- [ESPNcricinfo, Jul 24](https://www.cricinfo.com/story/joe-root-and-marcus-trescothick-could-sub-in-as-england-test-captain-and-coach-1547386): no final decision; preliminary contacts include Trott, Dawson, Fleming and Moody; Trescothick is only interim. [iNews, Jul 24](https://inews.co.uk/sport/cricket/england-joe-root-captain-reappointed-4667673) calls Fleming/Dawson/Trott leading contenders, says Langer is not running, and reports Andy Flower's unsuccessful pursuit. No permanent appointment or clean new leader-order differentiator; the low Langer tail alone is not a material-update basis.

### q107175 — CARRY
- Old = new: `{"United Kingdom":0.07,"France":0.06,"United States":0.04,"India":0.015,"Saudi Arabia":0.015}`; sum **.200**, residual **.800**.
- [Anadolu, Jul 25](https://www.aa.com.tr/en/middle-east/yemen-gov-t-vows-cooperation-with-saudi-led-coalition-to-protect-waterways-deter-threats-amid-houthi-tension/4008886): Yemen vows cooperation with the existing Saudi-led coalition, not creation of a new one. [UN OSESGY, Jul 24](https://osesgy.unmissions.org/en/news/statement-attributable-to-the-spokesperson-for-the-secretary-general-on-the-renewed) calls for de-escalation. [HCNTimes, Jul 25](https://hcntimes.com/eu-naval-mission-escorts-commercial-vessels-safely-through-red-sea/) describes existing Aspides escorts. No NEW qualifying coalition announcement or new differentiator.

### q238968 — CARRY
- Old = new: `{"Rafael Grossi":0.35,"Rebeca Grynspan":0.30,"Carolyn Rodrigues-Birkett":0.11,"María Fernanda Espinosa":0.07,"Michelle Bachelet":0.05}`; sum **.880**, residual **.120**.
- [Guyana DPI, Jul 24](https://dpi.gov.gy/guyanas-rodrigues-birkett-leads-un-sg-town-hall-survey/): Rodrigues-Birkett led a town-hall audience survey, but the source explicitly says it does **not** influence official selection. [Politis, Jul 25](https://www.en.politis.com.cy/news/world/1021731/rodrigues-birkett-emerges-as-early-favourite-to-succeed-guterres) repeats that audience result. [AFP, Jul 23](https://www-pp.afp.com/en/six-candidates-lead-un-take-stage-televised-debate) keeps Grossi as most-mentioned front-runner and says the first closed UNSC poll is **due Jul 30**. No actual first straw poll/encouragement tally has occurred; do not substitute debate applause for UNSC votes.

### q683823 — CARRY
- Old = new: `{"Slovenia":0.03,"Romania":0.015,"Netherlands":0.01}`; sum **.055**, residual **.945**.
- [RTV Slovenija, Jul 24](https://www.rtvslo.si/gospodarstvo/med-vrocinskim-valom-se-je-nek-tesno-priblizal-omejitvam-segrevanja-save/788970): Krško ran at full power within limits, with cooling towers rather than a required reduction. [NEK, Jul 3](https://www.nek.si/novice/novice/nek-ob-junijskem-vrocinskem-valu-obratovala-na-polni-moci-ob-doslednem-upostevanju-okoljskih) is the operator's matching account. French temporary plant stoppages mentioned there are not a government announcement concerning France's sole operating plant. No qualifying complete sole-plant drought shutdown announcement.

## Actual search ledger — 9/10 cap, not quota

Every call used `to_date=2026-07-25`, `max_results=10`, and explicit bounded `from_date`. Total **9 calls, 9 filled, 0 empty, 50 chunks including duplicates, 0 search errors/capped searches**. Counter readings are shared and include other reviewers, not attribution to this cluster.

| # | From | Exact query | Chunks | Counter after |
|---:|---|---|---:|---:|
| 1 | 2026-07-20 | `Peru Keiko Fujimori foreign minister first cabinet official appointment designated canciller July 24 25 2026 Carlos Espá Tudela Pareja` | 3 | 1,029 |
| 2 | 2026-07-22 | `US forces direct strike Iran-aligned armed groups outside Iran Iraq Yemen Syria Lebanon July 24 25 2026 completed attack` | 10 | 1,028 |
| 3 | 2026-07-01 | `finalized voluntary repatriation plan programme August 2026 at least 1000 Myanmar refugees Thailand Malaysia Indonesia July 24 25 official` | 4 | 1,027 |
| 4 | 2026-07-22 | `ECB appoints permanent England men's Test head coach successor Brendon McCullum Jonathan Trott Richard Dawson July 24 25 2026` | 4 | 1,026 |
| 5 | 2026-07-15 | `new multinational maritime coalition announced Red Sea Bab al-Mandeb Gulf of Aden navigation protection July 24 25 2026 country` | 5 | 1,020 |
| 6 | 2026-07-23 | `July 29 2026 FOMC preview rate hike voters Logan Hammack Kashkari Warsh dissents July 24 25 banks economists` | 8 | 1,019 |
| 7 | 2026-07-22 | `first UN Security Council straw poll July 30 2026 secretary-general race Grossi Grynspan Rodrigues-Birkett encourage votes July 24 25` | 7 | 1,018 |
| 8 | 2026-07-01 | `government announces plans complete shutdown sole nuclear power plant drought river cooling shortage Slovenia Krško July 24 25 2026` | 4 | 1,016 |
| 9 | 2026-07-24 | `gabinete Keiko canciller Carlos Pareja Carlos Espá Francisco Tudela "25 de julio" 2026 designación Relaciones Exteriores` | 5 | 1,003 |

Official opening shared budget **1,043**; first observed **1,029**, last **1,003**. The opening-to-last drop includes shared reviewers; own actual calls **9**. One initial local CSV extraction used the wrong field name and returned zero rows; schema inspection identified `qid`, and the corrected extraction returned all eight complete rows. No local read affects the MCP cap.

## Reconciliation

**8 active assigned qids / 2 material accepted updates (q415011,q942650) / 6 intentional carries.** Exactly **2 submission calls, 2 accepted, 0 submission errors, 0 retries, 0 duplicates, 0 resolved submissions**. Both payloads have five canonical outcomes and sums <=1; only carried q339902 uses authorized `None`. No placeholders, cosmetic calls, `next_day`, agents, native web, shared-state/market/prediction writes, or post-cutoff evidence. Only this report was written.
