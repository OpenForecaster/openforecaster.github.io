# July 27 decisions review — four assigned active qids

Cutoff **2026-07-27** (official transition, not runtime November). Read the daily/transition files and four complete current `market.csv` rows: only **107175,971524,238968,683823**. All were `is_resolved=False`, ground truth blank. One material update was accepted; three valid forecasts carry. No post-cutoff evidence or future result was treated as fact.

## q107175 — CARRY
- Old = new: `{"United Kingdom":0.07,"France":0.06,"United States":0.04,"India":0.015,"Saudi Arabia":0.015}`; sum **.200**, residual **.800**.
- Exact test: a country announcing creation of a **NEW** multinational coalition, July 1–August 1 inclusive, protecting navigation through the Red Sea, Bab al-Mandeb and Gulf of Aden; joining an existing coalition is insufficient. No explicit criterion-authorized `None`; none used and residual retained.
- Two July 27 searches, exact and broadened, returned no articles/new qualifying announcement. Prior eligible guardrails remain [Anadolu, Jul 25](https://www.aa.com.tr/en/middle-east/yemen-gov-t-vows-cooperation-with-saudi-led-coalition-to-protect-waterways-deter-threats-amid-houthi-tension/4008886) (cooperation with existing Saudi-led coalition) and [HCNTimes, Jul 25](https://hcntimes.com/eu-naval-mission-escorts-commercial-vessels-safely-through-red-sea/) (existing Aspides escorts), neither a new designated coalition.

## q971524 — CARRY
- Old = new: `{"Thailand":0.58,"Malaysia":0.05,"Indonesia":0.02}`; sum **.650**, residual **.350**.
- Exact test: during August, official public confirmation of a **finalized voluntary** programme/first phase covering at least 1,000 Myanmar refugees; preliminary consideration is insufficient and departures need not occur. No explicit criterion-authorized `None`; none used and residual retained.
- [BNI, Jul 24](https://www.bnionline.net/en/news/malaysia-suspends-unhcr-refugee-registration-plans-repatriation-nearly-5000-myanmar-nationals) says return of about 5,000 **detained** Myanmar nationals remains contingent on Myanmar readiness. [DVB, displayed Jul 25](https://english.dvb.no/malaysia-suspends-unhcr-refugee-registration-plans-repatriation-nearly-5000-myanmar-nationals/) likewise describes detention returns by naval vessels. These are not confirmed finalized voluntary August refugee programmes; no new finalization was found.

## q238968 — CARRY
- Old = new: `{"Rafael Grossi":0.35,"Rebeca Grynspan":0.30,"Carolyn Rodrigues-Birkett":0.11,"María Fernanda Espinosa":0.07,"Michelle Bachelet":0.05}`; sum **.880**, residual **.120**.
- Exact test: the most **actual “encourage” votes in the first UNSC straw poll**, irrespective of later polling/appointment. No explicit criterion-authorized `None`; none used and residual retained for unlisted candidates such as Macky Sall.
- [The Clinic, Jul 27](https://www.theclinic.cl/2026/07/27/podria-apoyar-desaconsejo-y-sin-opinion-por-que-bachelet-entro-en-una-semana-decisiva-para-su-candidatura-a-la-secretaria-general-de-la-onu/) still schedules the first closed poll for Thursday and reports only a letter that *could* exclude Olara Otunnu. [Geneva Solutions, Jul 26](https://genevasolutions.news/global-news/race-for-un-s-top-job-enters-final-murkiest-stretch) describes the process, without a tally. [AFP, Jul 23](https://www-pp.afp.com/en/six-candidates-lead-un-take-stage-televised-debate) calls Grossi the most-mentioned front-runner but says capitals remain undecided. No actual vote, scheduled-poll result, audience poll, or future outcome was assumed; no material ranking shift.

## q683823 — MATERIAL UPDATE, accepted
- Old: `{"Slovenia":0.03,"Romania":0.015,"Netherlands":0.01}`; sum **.055**, residual **.945**.
- New: `{"Romania":0.04,"Slovenia":0.03,"Netherlands":0.01}`; sum **.080**, residual **.920**. Romania increases by **.025**, funded entirely by residual; all keys are source-canonical country names.
- Exact test: between July 1 and August 2, a government announces a **COMPLETE shutdown of its sole operating nuclear power plant** because drought reduced river cooling water; output reduction alone does not qualify. No explicit criterion-authorized `None`; none used and residual retained.
- [Cotidianul, Jul 27](https://www.cotidianul.ro/comandamentul-energetic-convocat-de-urgenta-nuclearelectrica-opreste-reactorul-1-de-la-cernavoda-din-cauza-secetei/) quotes Romania’s Energy Ministry: Danube flow about 1,630 m³/s prompts controlled shutdown of **Unit 1 only**, beginning July 28. [Bursa, Jul 27](https://www.bursa.ro/comandamentul-energetic-a-fost-convocat-dupa-oprirea-reactorului-1-de-la-cernavoda-42407957) confirms the ministry’s emergency review. [in.gr, Jul 27](https://www.in.gr/2026/07/27/world/h-roumania-kleinei-pyriniko-antidrastira-gia-proliptikous-logous-kathos-exei-pesei-i-stathmi-tou-dounavi/) explicitly says Cernavodă has **two reactors**, Unit 2 could face further measures only if levels keep falling. Thus the current announcement does **NOT** resolve the question; it creates a material but still limited path to a complete shutdown before August 2, justifying .04 rather than treating the partial shutdown as qualifying.

## Actual own search ledger — 8/8 cap, 0 search errors
Every call was actual `mcp__forecast__search_news`, with `to_date=2026-07-27`, `max_results=10`, and the bounded from-date/query shown. Total **20 chunks**, including duplicates; empty **#1,#2,#5**. Counter responses are shared and include other reviewers, so gaps are not attributed to this review.

| # | Qid | From | Exact query | Chunks | Counter after |
|---:|---:|---|---|---:|---:|
| 1 | 107175 | 2026-07-20 | `new multinational maritime coalition Red Sea Bab al-Mandeb Gulf of Aden announced navigation` | 0 | 961 |
| 2 | 971524 | 2026-07-20 | `Myanmar refugees finalized voluntary repatriation programme August 1000 Thailand Malaysia Indonesia government` | 0 | 960 |
| 3 | 238968 | 2026-07-20 | `UN Security Council first straw poll July 30 secretary general encourage Grossi Grynspan candidates` | 7 | 959 |
| 4 | 683823 | 2026-07-20 | `Europe only nuclear power plant complete shutdown drought cooling water Slovenia Romania Netherlands government announcement` | 3 | 958 |
| 5 | 107175 | 2026-07-24 | `Red Sea naval coalition maritime security international partners new coalition launch announcement shipping Yemen Houthi` | 0 | 950 |
| 6 | 971524 | 2026-07-23 | `Myanmar refugees repatriation returns refugee programme August Thailand Malaysia naval ships voluntary plan official government` | 2 | 949 |
| 7 | 683823 | 2026-07-26 | `Romania Cernavoda Unit 1 Unit 2 complete nuclear power plant shutdown drought Danube energy ministry July 27` | 4 | 948 |
| 8 | 238968 | 2026-07-25 | `UN secretary general candidates Security Council July 30 straw poll support Grossi Grynspan Bachelet Rodrigues Birkett July 27` | 4 | 947 |

Actual-publication cross-check (metadata and any displayed page/URL date): **#3** AFP Jul 23, France24 Jul 23, PassBlue Jul 24, La Tercera Jul 24, Malay Mail metadata Jul 24/URL Jul 25, Geneva Solutions Jul 26, The Clinic Jul 27; **#4** all three Jul 27; **#6** BNI Jul 24, DVB metadata Jul 24/display Jul 25; **#7** all four Jul 27; **#8** Politis Jul 25, Geneva Solutions Jul 26, Türkiye Today metadata Jul 26/display Jul 27, The Clinic Jul 27. Every return was July 27 or earlier; **zero July 28+ articles/facts used**.

## Submission ledger / reconciliation
- **Accepted (1):** bare numeric qid `683823`, one call. Literal response: `Prediction recorded for question 683823: {'Romania': 0.04, 'Slovenia': 0.03, 'Netherlands': 0.01}`. Three canonical outcomes, sum **.080**, residual **.920**.
- **Rejected/errors/retries/duplicates (0):** no submission failures, blind retries, identical daily duplicates, renamed IDs, or resolved-row submissions. Carries **107175,971524;238968** required no calls; only q683823 changed.
- Four assigned active rows reviewed; one accepted material update. No native web, extra searches, agents, `next_day`, shared-state/market/prediction edits, parent/resolved-row handling, or writes other than this named report.
