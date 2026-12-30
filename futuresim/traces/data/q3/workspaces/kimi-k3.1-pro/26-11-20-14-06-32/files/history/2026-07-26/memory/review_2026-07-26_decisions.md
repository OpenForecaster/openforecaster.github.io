# July 26 decisions review — six assigned active qids

Evidence cutoff **2026-07-26**, controlled by the literal July25→26 transition, not runtime November. Read July25 daily brief, July25 decisions, transition, and the six complete current `market.csv` rows. Scope only **339902,107175,942650,238968,683823,971524**. Every row was `is_resolved=False` with blank ground truth; no resolved qid was submitted. One material update was accepted and five valid forecasts carry automatically. No post-cutoff or undated future evidence was used.

## q339902 — MATERIAL UPDATE, accepted
- Old: `{"None":0.46,"Yemen":0.24,"Iraq":0.22,"Lebanon":0.04,"Syria":0.025}`; sum **.985**, residual **.015**.
- New: `{"None":0.60,"Yemen":0.18,"Iraq":0.16,"Lebanon":0.03,"Syria":0.015}`; sum **.985**, residual **.015**. Criterion-authorized literal `None` means no direct US strike on Iran-aligned armed groups outside Iran during July22–29 inclusive.
- [Al Jazeera, Jul 26](https://www.aljazeera.com/news/2026/7/26/new-front-in-us-iran-war-escalates-as-houthis-fire-at-saudi-oil-facilities): fresh hostilities involve Houthi attacks on Saudi oil facilities; late-Friday strikes on Hodeidah are attributed to Saudi Arabia. [Reuters via Al-Monitor, Jul 26](https://www.al-monitor.com/originals/2026/07/iran-war-spreads-red-sea-and-caspian-gulf-quiet-us-forgoes-strikes): a Defense source described US operations as “on a hold”; Yemen-government aircraft struck Marib/al-Jawf and the Saudi-led alliance bombed Hodeidah. Neither reports qualifying direct US participation. This weekend pause plus another elapsed day materially raises no-event probability, but leaves meaningful re-escalation risk through July29.

## q107175 — CARRY
- Old = new: `{"United Kingdom":0.07,"France":0.06,"United States":0.04,"India":0.015,"Saudi Arabia":0.015}`; sum **.200**, residual **.800**.
- [Anadolu, Jul 25](https://www.aa.com.tr/en/middle-east/yemen-gov-t-vows-cooperation-with-saudi-led-coalition-to-protect-waterways-deter-threats-amid-houthi-tension/4008886) describes cooperation with the **existing** Saudi-led coalition. [HCNTimes, Jul 25](https://hcntimes.com/eu-naval-mission-escorts-commercial-vessels-safely-through-red-sea/) describes existing EUNAVFOR ASPIDES escorts, launched 29 months earlier. Neither is announcement of creation of a NEW multinational coalition protecting navigation through all required waters. Two bounded searches, including a broader reformulation, found no qualifying July26 announcement; interest/cooperation is not completion.

## q942650 — CARRY
- Old = new: `{"Hammack, Logan":0.27,"Hammack, Kashkari, Logan":0.135,"Logan":0.075,"Barr, Cook, Hammack, Kashkari, Logan, Powell, Waller, Warsh":0.055,"Hammack, Kashkari, Logan, Warsh":0.055}`; sum **.590**, residual **.410**. All are exact alphabetically ordered full-surname sets for voters favoring an increase.
- [Citi preview via Yahoo Finance/Investing.com, Jul 26](https://finance.yahoo.com/economy/policy/articles/fomc-preview-fed-likely-hold-173617583.html) expects a hold and multiple hike dissents, specifically naming Hammack and Logan as likely. This independently corroborates [Fortune, Jul 25](https://fortune.com/2026/07/25/fed-meeting-family-feud-rate-hike-inflation-kevin-warsh-hawks/) (TD two dissents; JPMorgan Hammack/Logan) but adds insufficient differentiation for another probability change. The July29 vote has not occurred; market hike odds and vague hawkish-core commentary are not vote sets.

## q238968 — CARRY
- Old = new: `{"Rafael Grossi":0.35,"Rebeca Grynspan":0.30,"Carolyn Rodrigues-Birkett":0.11,"María Fernanda Espinosa":0.07,"Michelle Bachelet":0.05}`; sum **.880**, residual **.120**.
- [Geneva Solutions, Jul 26](https://genevasolutions.news/global-news/race-for-un-s-top-job-enters-final-murkiest-stretch) says closed UNSC straw polling begins this week and explains encourage/discourage/no-opinion ballots; it provides no actual tally. [Reuters via Straits Times, Jul 26](https://www.straitstimes.com/world/ugandan-diplomat-otunnu-joins-race-to-become-next-un-head) reports Olara Otunnu's nomination and that diplomats see no obvious frontrunner. The new entrant and other unlisted candidates remain covered by residual. The first actual poll is still scheduled July30; no audience/debate poll, scheduled meeting, or front-runner label was substituted for the highest formal encouragement tally.

## q683823 — CARRY
- Old = new: `{"Slovenia":0.03,"Romania":0.015,"Netherlands":0.01}`; sum **.055**, residual **.945**.
- [RTV Slovenija, Jul 24](https://www.rtvslo.si/gospodarstvo/med-vrocinskim-valom-se-je-nek-tesno-priblizal-omejitvam-segrevanja-save/788970) reported Krško at full power within cooling limits, using cooling towers. [NEK, Jul 3](https://www.nek.si/novice/novice/nek-ob-junijskem-vrocinskem-valu-obratovala-na-polni-moci-ob-doslednem-upostevanju-okoljskih) gives the operator's matching account. Both current-day searches (one exact, one deliberately broadened) returned no articles. There is no government announcement of a COMPLETE sole-operating-plant shutdown caused by drought-related river-cooling shortage; reductions or non-sole plants would not qualify.

## q971524 — CARRY
- Old = new: `{"Thailand":0.58,"Malaysia":0.05,"Indonesia":0.02}`; sum **.650**, residual **.350**.
- [Astro Awani, Jul 23](https://international.astroawani.com/global-news/malaysia-asks-unhcr-temporarily-cease-registration-refugees) explicitly calls the proposed return of about 5,000 detained Myanmar nationals deportation by naval vessels, subject to Myanmar agreement. [Malay Mail/Bernama, Jul 23](https://www.malaymail.com/news/malaysia/2026/07/23/no-new-refugee-registrations-for-now-as-malaysia-reviews-management-process-senate-told/228668) says returns depend on Myanmar readiness/resolution procedures. [BNI, Jul 24](https://www.bnionline.net/en/news/malaysia-suspends-unhcr-refugee-registration-plans-repatriation-nearly-5000-myanmar-nationals) confirms that contingency. This is not a finalized voluntary August refugee-repatriation programme/first phase covering >=1,000; no qualifying official finalization was found July26.

## Actual own search ledger — 9/9 cap, 0 tool errors
All calls used `to_date=2026-07-26`, `max_results=10`, and the explicit bounded `from_date` shown. Five returned results, four were empty; total **25 chunks**. Calls #7–9 were preplanned within the remaining cap to broaden an empty/narrow evidence check, not blind submission retries.

| # | From | Exact query | Chunks | Shared counter after |
|---:|---|---|---:|---:|
| 1 | 2026-07-25 | `US forces direct completed strike Iran-aligned armed groups outside Iran Yemen Iraq Syria Lebanon July 25 26 2026 Al Jazeera CENTCOM Houthi` | 8 | 997 |
| 2 | 2026-07-25 | `NEW multinational maritime coalition announced creation Red Sea Bab al-Mandeb Gulf of Aden protect navigation July 25 26 2026 country not existing escorts Aspides` | 2 | 994 |
| 3 | 2026-07-25 | `July 29 2026 FOMC preview rate increase hike voters surnames Logan Hammack Kashkari Warsh dissents banks economists July 26` | 6 | 991 |
| 4 | 2026-07-25 | `first UN Security Council straw poll July 30 2026 secretary-general candidates highest encourage votes Grossi Grynspan Rodrigues-Birkett Espinosa Bachelet July 26` | 3 | 989 |
| 5 | 2026-07-25 | `European government announces complete shutdown only sole operating nuclear power plant drought reduced river cooling water July 25 26 2026 Slovenia Krško Romania Cernavoda Netherlands Borssele` | 0 | 987 |
| 6 | 2026-07-25 | `finalized voluntary August 2026 Myanmar refugee repatriation programme first phase at least 1000 refugees government Thailand Malaysia Indonesia July 25 26 official` | 0 | 986 |
| 7 | 2026-07-20 | `Myanmar refugees repatriation August 2026 Thailand Malaysia Indonesia returns refugee programme naval ships 1000 voluntary finalize government` | 6 | 981 |
| 8 | 2026-07-15 | `nuclear plant drought shutdown heatwave river cooling water shortage Europe government's only nuclear plant Krsko Cernavoda Borssele complete closure` | 0 | 979 |
| 9 | 2026-07-24 | `Red Sea naval coalition maritime security international partners Houthi Bab al-Mandeb Gulf Aden new coalition launch announcement` | 0 | 977 |

Opening shared counter **999**, last observed **977**. Counter responses are shared and include other reviewers, so the 22-reader drop is not attributed to this review; actual own calls were exactly **9**. Empty calls were #5,#6,#8,#9. No native web or additional MCP searches.

## Submission ledger / reconciliation
- **Accepted (1):** bare numeric qid `339902`, one call. Literal response: `Prediction recorded for question 339902: {'None': 0.6, 'Yemen': 0.18, 'Iraq': 0.16, 'Lebanon': 0.03, 'Syria': 0.015}`. Five genuine canonical names, sum **.985**.
- **Rejected/errors/retries (0):** no rejected submissions, duplicates, renamed IDs, cosmetic carries, or resolved-row calls. Carries required no calls: q107175,q942650,q238968,q683823,q971524.
- **Totals:** six active assigned rows reviewed; one material accepted update; five carries. No `next_day`, agents, native web, shared-state/market/prediction edits, or file writes other than this named report.
