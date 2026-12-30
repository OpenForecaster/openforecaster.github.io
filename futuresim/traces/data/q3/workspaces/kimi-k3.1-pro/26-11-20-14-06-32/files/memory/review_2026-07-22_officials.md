# July 22, 2026 official review — q149811 / q126882 / q918398

## Scope, controls, and dispositions

Official evidence cutoff: **2026-07-22**. Read the July 22 daily brief, `DAILY_AGENT_PROTOCOL.md`, rows 1–8 of `TRANSITION_PROTOCOL.md`, the July 22 transition, exact contracts/status/baselines in `market.csv` and `questions.json`, and the July 20 `_officials.md` / July 21 `_official.md` reports. All three assigned rows remain **`is_resolved=False` with blank ground truth**. No other qid was researched or forecast.

- Every live forecast below is an **existing accepted baseline carried automatically**, not a new call. Material-only review produced **zero submissions**; no same-value call was made.
- Eight bounded `search_news` calls used `max_results=10`, explicit `from_date`, and `to_date=2026-07-22`. Local July 22 archive filtering excluded publication dates after July 22. No July 23+ or undated/future evidence was used.
- No `next_day`, spawning, native web, or market/prediction/shared-state writes. Only this named report was written.

| qid | Disposition | Exact live accepted distribution (carried) | Named sum | Honest residual |
|---|---|---|---:|---:|
| **149811** | **CARRY** | `{"Portugal":0.82,"Spain":0.025,"Greece":0.02,"France":0.015,"Albania":0.005}` | .885 | **.115** |
| **126882** | **CARRY** | `{"Rockets":0.39,"Aerial bombs":0.37}` | .76 | **.24** |
| **918398** | **CARRY** | `{"Istanbul Park":0.12,"Algarve International Circuit":0.06,"Baku City Circuit":0.06,"Marina Bay Street Circuit":0.04,"Imola Circuit":0.02}` | .30 | **.70** |

Residuals cover real unlisted answers and, where the criterion leaves it possible, no qualifying event/report by the contractual deadline. No placeholder or unauthorized `None` outcome was introduced.

## q149811 — European NATIONAL wildfire emergency, July 1–25: CARRY

**Criterion.** Identify the European country whose **national government declares a national emergency because of wildfires during July 1–25**, using official national announcements or reliable reporting published by July 25. Regional/local declarations alone do not qualify. The July 23 metadata date does not prematurely close the window; no resolution is assumed today.

### Portugal: actual instrument and meaning

- **Portuguese Government, 2026-07-02:** declared `situação de alerta` across **all mainland Portugal**, effective **July 3 00:00–July 6 23:59**, expressly because of aggravated rural-fire risk. This was not merely an IPMA weather warning: the government invoked the Civil Protection Framework Law, restricted forests/burning/machinery/fireworks, raised police/health/response readiness, and activated coordination under Article 14. https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental-
- **Observador, 2026-07-02:** Interior Minister Luís Neves described these as exceptional measures for “situações de grande emergência,” supporting functional emergency character. It remains a government alert, not a textual declaration of `estado de emergência`. https://observador.pt/2026/07/02/calor-governo-declara-situacao-de-alerta-em-todo-o-continente-ate-segunda-feira-estao-proibidas-varias-atividades-agricolas/
- **Correio da Manhã, 2020-08-29:** explains that alert/contingency/calamity are distinct from the more severe legal “states of exception,” which include `estado de emergência`. **Visão, 2020-10-14:** describes constitutional rights limitations associated with that separate state. Thus formal equivalence would be wrong, while ordinary nationwide emergency-language interpretation remains genuinely uncertain. https://www.cmjornal.pt/sociedade/detalhe/saiba-tudo-o-que-as-situacoes-de-alerta-contingencia-e-calamidade-implicam ; https://visao.pt/atualidade/politica/2020-10-14-qual-afinal-a-diferenca-entre-estado-de-alerta-de-contingencia-e-de-calamidade/
- **Euronews, 2026-07-03:** independently calls it a nationwide **state of alert**, with Portugal activating EU civil-protection assistance; it does not relabel it a national emergency. https://www.euronews.com/2026/07/03/portugal-activates-eu-civil-protection-mechanism-over-wildfires

**Calibration.** Portugal remains the only credible early nationwide government wildfire emergency-type declaration found. Existing .82 already reflects the functional reading and known legal-label risk. Today's legal check sharpens the distinction but supplies no new declaration or resolver interpretation sufficient to reweight materially. The **.115 residual** importantly preserves unlisted countries and no qualifying national declaration if strict terminology defeats Portugal.

### Other credible country/date checks

- **Spain:** Andalusia's emergency response around the July 9 Almería fire was **regional** (reported July 10); Aragon's government declared **level-two regional emergency on July 18**. Neither is a Spanish national declaration. https://brusselssignal.eu/2026/07/deadly-wildfire-sweeps-southern-spain-as-andalusia-declares-emergency/ ; https://anewz.tv/green/climate/22033/spain-battles-major-wildfire-as-blaze-forces-evacuations/news
- **France:** activated the EU mechanism **July 5**, and on **July 10** activated an Extreme Heat ORSEC plan in red-heat-alert departments—not a nationwide wildfire-emergency declaration. https://portugal.representation.ec.europa.eu/atualidade-e-eventos/atualidade/uniao-europeia-mobiliza-apoios-para-combater-os-incendios-florestais-que-assolam-portugal-e-franca-2026-07-06_pt ; https://www.aa.com.tr/en/europe/france-to-activate-extreme-heat-emergency-plan-for-1st-time/3993850
- **Greece, 2026-07-21:** category-5 fire-danger alert for July 22, not a national emergency declaration. https://civilprotection.gov.gr/en/deltia-tupou?field_omilia_value=2&field_omilia_value_op=not&filter_content_type=deltio_typoy
- **Albania, 2026-07-07:** national agency preparedness, coordination and 24/7 monitoring, not a declared emergency. https://www.mod.gov.al/eng/newsroom/2095-national-civil-protection-agency-convenes-technical-advisory-commission-160-wildfires-managed-since-22-june
- **Reuters/Straits Times, 2026-07-22:** current Spain/France reporting describes high fire danger and emergency crews/local measures, with no new national declaration. https://www.straitstimes.com/world/europe/spain-france-battle-wildfires-as-heat-grips-southern-europe

Broad checks also covered Italy, Turkey, Cyprus and Croatia without returning a more credible qualifying declaration. Bounded-search absence is not asserted as universal proof. **Retain the five-country accepted baseline unchanged.**

## q126882 — first COMPLETED OPCW-verified destruction operation: CARRY

**Criterion.** The answer is the specific munition type destroyed in Syria's **first completed OPCW-verified operation since 2014**, as reported to the UN Security Council by **September 3, 2026**. Discovery, inventories, approvals, preparations, scheduling and verification plans do not qualify. A first verified operation could involve just one specific kind—rockets or aerial bombs—so completing one type would not require the other; do not force premature closure.

- **OPCW, 2026-07-22:** reports training for 26 Syrian officials in CWC implementation, not completed verified destruction or a first destroyed munition type. https://www.opcw.org/media-centre/news/2026/07/opcw-supports-syrian-authorities-strengthening-capacity-implement
- **OPCW, 2026-07-09:** approves a detailed Category 3 destruction-verification plan at Al Qutayfah and facility agreements; wording remains preparation/next phase. https://www.opcw.org/media-centre/news/2026/07/executive-council-reinstates-rights-and-privileges-syria-under-chemical
- **AP, 2026-07-09:** describes approved **plans** to destroy recently declared stockpile, not completed rockets/bombs destruction. https://apnews.com/article/syria-chemical-weapons-opcw-ae5758b9dca006ff8a15acb78d23f358
- **UN Meetings Coverage, 2026-07-21:** Syria meeting-index stub contains no destruction/type details and cannot establish completion. https://press.un.org/en/blog/sc16418

**Calibration.** No retrieved admissible source reports the completed first operation or its type. Keep **Rockets .39 / Aerial bombs .37**; residual **.24** covers other real munition types or no qualifying UNSC-reported operation by September 3. No update.

## q918398 — first official Bahrain replacement-host announcement: CARRY

**Criterion.** Formula One's first official announcement **after May 1**, by **December 31, 2026**, identifying the replacement host circuit. The selected venue resolves even if later unheld/unapproved. Bahrain cancellation/restoration, contingency planning, reported favourites and negotiations are not selection.

- **GPblog, 2026-07-21:** Bahrain restoration is off, but explicitly says **no replacement has yet been officially confirmed**. Portimão remains the strongest contingency; a second Baku race is another possibility; FOM has not made its decision. https://www.gpblog.com/en/analysis/why-formula-1-abandoned-bahrain-as-millions-hang-on-qatar-and-abu-dhabi-decision
- **GPblog, 2026-07-20:** likewise reports Portimão/Baku contingencies and no selection. https://www.gpblog.com/en/exclusive-news/formula-1-cancels-additional-grand-prix-due-to-ongoing-war
- Fresh July 21–22 checks returned no later official venue announcement. Candidate coverage matters more than treating the leading contingency as resolved: retain all five real circuits rather than substituting one or adding a placeholder.

**Calibration.** Today's searches duplicate the already-reviewed July 21 evidence rather than add a new relative-candidate signal. Carry **Istanbul Park .12 / Algarve .06 / Baku .06 / Marina Bay .04 / Imola .02**. Residual **.70** covers every unlisted circuit and no qualifying official F1 replacement-host announcement through December 31. No update.

## Actual MCP search / empty / error / cap ledger

All queries below had `max_results=10`, `to_date=2026-07-22`, and the listed explicit `from_date`. Counts are returned chunks; displayed remaining counters are shared and can include concurrent reviewers.

| # | qid / from | Query focus | Chunks | Displayed remaining |
|---:|---|---|---:|---:|
| 1 | 149811 / 2026-07-01 | Portugal July 2 alert, emergency terminology and government measures | 8 | 1,149 |
| 2 | 149811 / 2026-07-01 | European national wildfire-emergency declarations and dates | 10 | 1,145 |
| 3 | 126882 / 2026-07-18 | First completed verified rockets/aerial-bombs destruction / UNSC report | 2 | 1,143 |
| 4 | 918398 / 2026-07-18 | First official replacement host; Portimão/Baku/other circuits | 1 | 1,141 |
| 5 | 149811 / 2026-07-01 | Wider country check including Italy/Turkey/Cyprus/Croatia | 9 | 1,123 |
| 6 | 126882 / 2026-07-09 | Al Qutayfah completed destruction and Director-General/UNSC report | 3 | 1,122 |
| 7 | 918398 / 2026-07-21 | Fresh selected/confirmed circuit and current candidate status | 1 | 1,121 |
| 8 | 149811 / 2020-01-01 | Legal distinction: alert/contingency/calamity/emergency | 5 | 1,120 |

**Total: 8/8 assigned-search cap used; 8 successful nonempty calls, 39 chunks, 0 empty results, 0 thrown search errors, 0 rejected/capped calls. Call #2 returned exactly the requested 10-chunk maximum; this did not truncate date filtering or produce a cap error. All cited publications are July 22 or earlier.**

## Submission reconciliation

- `submit_forecasts`: **0 calls, 0 accepted, 0 empty responses, 0 errors, 0 retries/capped responses**. **Exact new accepted payload: none for each of q149811, q126882 and q918398.**
- Exact old accepted payloads carried are reproduced verbatim in the disposition table above. No numeric probabilities changed and no resolved qid was called.

Final: **3 assigned active qids reviewed / 3 carried / 0 submissions / 8 searches.**
